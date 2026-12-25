#!/usr/bin/env python3
"""Acoustic voice analysis: loudness, pauses, F0 (autocorrelation), spectral centroid.
Usage: analyze_voice.py file1 [file2 ...]  -> JSON to stdout
Decodes via ffmpeg to 16kHz mono float32. F0 sampled every 100ms on voiced frames.
"""
import subprocess, sys, json, os
import numpy as np

SR = 16000

def decode(path):
    p = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR),
         "-f", "f32le", "-"],
        capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr.decode()[:500])
    return np.frombuffer(p.stdout, dtype=np.float32).copy()

def f0_autocorr(frame, sr=SR, fmin=60, fmax=400):
    # frame ~40ms
    frame = frame - frame.mean()
    if np.sqrt(np.mean(frame**2)) < 0.01:
        return None
    corr = np.correlate(frame, frame, mode="full")[len(frame)-1:]
    if corr[0] <= 0:
        return None
    corr = corr / corr[0]
    lo, hi = int(sr/fmax), int(sr/fmin)
    if hi >= len(corr):
        hi = len(corr)-1
    seg = corr[lo:hi]
    if len(seg) == 0:
        return None
    peak = int(np.argmax(seg)) + lo
    if corr[peak] < 0.45:  # not confidently periodic
        return None
    # parabolic interpolation
    if 0 < peak < len(corr)-1:
        a, b, c = corr[peak-1], corr[peak], corr[peak+1]
        denom = (a - 2*b + c)
        shift = 0.5*(a-c)/denom if denom != 0 else 0.0
    else:
        shift = 0.0
    return sr/(peak+shift)

def analyze(path):
    x = decode(path)
    dur = len(x)/SR
    # RMS in 50ms hops, 50ms windows
    hop = int(0.05*SR)
    n = len(x)//hop
    frames = x[:n*hop].reshape(n, hop)
    rms = np.sqrt(np.mean(frames**2, axis=1) + 1e-12)
    db = 20*np.log10(rms + 1e-9)
    # voice activity: threshold relative to median of top half
    ref = np.percentile(db, 90)
    thresh = ref - 28  # dB below loud speech
    voiced = db > thresh
    # pause runs (>=0.25s of unvoiced) inside speech span
    idx = np.where(voiced)[0]
    pauses = []
    if len(idx):
        start, end = idx[0], idx[-1]
        run = 0
        for i in range(start, end+1):
            if not voiced[i]:
                run += 1
            else:
                if run*hop/SR >= 0.25:
                    pauses.append(run*hop/SR)
                run = 0
    pauses = np.array(pauses) if pauses else np.array([0.0])
    # F0 + centroid sampled every 100ms, only loud frames
    f0s, cents = [], []
    win = int(0.04*SR)
    step = int(0.10*SR)
    loud_thresh = np.percentile(rms, 60)
    for s in range(0, len(x)-win, step):
        fr = x[s:s+win]
        if np.sqrt(np.mean(fr**2)) < loud_thresh:
            continue
        f = f0_autocorr(fr)
        if f and 60 <= f <= 400:
            f0s.append(f)
            spec = np.abs(np.fft.rfft(fr*np.hanning(win)))
            freqs = np.fft.rfftfreq(win, 1/SR)
            if spec.sum() > 0:
                cents.append(float((freqs*spec).sum()/spec.sum()))
    f0s = np.array(f0s) if f0s else np.array([0.0])
    cents = np.array(cents) if cents else np.array([0.0])
    # loudness dynamics on voiced frames
    vdb = db[voiced] if voiced.any() else db
    # F0 movement: median abs change between consecutive samples (semitones)
    if len(f0s) > 2:
        st = np.abs(12*np.log2(f0s[1:]/f0s[:-1]))
        st = st[st < 12]
    else:
        st = np.array([0.0])
    def q(a, ps=(10,25,50,75,90)):
        return {f"p{p}": round(float(np.percentile(a,p)),2) for p in ps}
    return {
        "file": os.path.basename(path),
        "duration_s": round(float(dur),1),
        "voiced_ratio": round(float(voiced.mean()),3),
        "rms_db_voiced": q(vdb),
        "peak_dbfs": round(float(20*np.log10(np.max(np.abs(x))+1e-9)),2),
        "pause_count_ge_0.25s": int(len(pauses)) if pauses[0]>0 else 0,
        "pause_s": q(pauses),
        "pauses_per_min": round(float(len(pauses)/(dur/60)),1) if pauses[0]>0 else 0,
        "f0_hz": q(f0s),
        "f0_samples": int(len(f0s)),
        "f0_range_semitones_p10_p90": round(float(12*np.log2(np.percentile(f0s,90)/max(np.percentile(f0s,10),1))),2),
        "f0_step_semitones_median": round(float(np.median(st)),2),
        "spectral_centroid_hz": q(cents),
    }

if __name__ == "__main__":
    out = []
    for p in sys.argv[1:]:
        try:
            out.append(analyze(p))
            print(f"done {p}", file=sys.stderr)
        except Exception as e:
            out.append({"file": p, "error": str(e)})
    print(json.dumps(out, ensure_ascii=False, indent=2))
