#!/usr/bin/env python3
"""Generate Labib-channel-style Bangla voiceover, beat by beat.

Usage:
  generate_voice.py script.txt --out voice.mp3 [--voice VOICE_ID]
                    [--base-speed 112] [--lufs -16] [--keep-chunks DIR]

Renders each emotional beat separately with Muse TTS (/opt/hatch/bin/tts,
language bn), joins with measured silence gaps, trims head/tail, and
loudness-masters. Never one flat pass — see ../SKILL.md.
Default voice is the provisional #1 from references/voice-bible.md until
Labib locks his pick by ear.
"""
import argparse, os, subprocess, sys, tempfile, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prepare_script import plan, BEAT_SPEED

# Tone x category matrix, locked by Labib 2026-12-25.
# See references/voice-matrix.md for the selection ritual: the agent must
# ask tone first, then category, and only then generate.
VOICE_MATRIX = {
    ("male-youth", 1): "avocado_v2:qvd_02767",
    ("male-youth", 2): "avocado_v2:vd2_r82_rep5k_0718_v068_28k_g5k",
    ("male-middle", 1): "avocado_v2:vd3_vd2_r8_rep1k_0369_v068_28k_g5k",
    ("male-middle", 2): "avocado_v2:vd2_r8_rep1k_0681_v068_28k_g5k",
    ("male-elderly", 1): "avocado_v2:TruthTeller",
    ("male-elderly", 2): "avocado_v2:qvd_02331",
    ("female-youth", 1): "avocado_v2:vdc_16748",
    ("female-youth", 2): "avocado_v2:vd2_r8_rep500_0128_v068_28k_g5k",
    ("female-middle", 1): "avocado_v2:vd3_vd2_r8_rep5k_2803_v068_28k_g5k",
    ("female-middle", 2): "avocado_v2:vdc_6534",
    ("female-elderly", 1): "avocado_v2:myrtle",
    ("female-elderly", 2): "avocado_v2:vd3_qvd_03269",
}
CATEGORY_SPEED = {"male-youth": 4, "female-youth": 4, "male-middle": 0,
                  "female-middle": 0, "male-elderly": -8, "female-elderly": -8}
DEFAULT_VOICE = VOICE_MATRIX[("male-middle", 1)]
TTS = "/opt/hatch/bin/tts"

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} failed: {r.stderr[-800:] or r.stdout[-800:]}")
    return r

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tone", type=int, choices=[1, 2], default=1,
                    help="1 = deep calm, 2 = deepest heavy (Labib's locked tones)")
    ap.add_argument("--category", default="male-middle",
                    choices=sorted(CATEGORY_SPEED),
                    help="voice age/gender category")
    ap.add_argument("--voice", default=None,
                    help="explicit voice ID override (skips the matrix)")
    ap.add_argument("--base-speed", type=int, default=118,
                    help="fact-beat speed anchor; other beats offset from it")
    ap.add_argument("--lufs", type=float, default=-16.0)
    ap.add_argument("--keep-chunks", default=None)
    a = ap.parse_args()

    text = open(a.script, encoding="utf-8").read()
    chunks = plan(text)
    voice = a.voice or VOICE_MATRIX[(a.category, a.tone)]
    # beat speeds anchored at base 110; Tone 2 heavier = slower, youth
    # quicker, elderly slower (references/voice-matrix.md)
    offset = (a.base_speed - 110) + CATEGORY_SPEED[a.category] + (-4 if a.tone == 2 else 0)
    work = a.keep_chunks or tempfile.mkdtemp(prefix="labib-voice-")
    os.makedirs(work, exist_ok=True)
    print(f"tone {a.tone} + {a.category}: {len(text.split())} words, "
          f"{len(chunks)} chunks -> {work}", file=sys.stderr)

    parts = []
    for i, c in enumerate(chunks):
        speed = max(80, min(140, c["speed"] + offset))
        mp3 = os.path.join(work, f"chunk_{i:03d}_{c['beat']}.mp3")
        run([TTS, "speak", "--voice", voice, "--language", "bn",
             "--speed", str(speed), "--output", mp3, "--text-stdin"],
            input=c["text"])
        wav = mp3.replace(".mp3", ".wav")
        # trim each chunk's own head/tail silence so joins have exactly
        # the directed gap, not gap + render padding
        trim = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,"
                "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse")
        run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", trim,
             "-ac", "1", "-ar", "48000", wav])
        parts.append(wav)
        print(f"  {i+1}/{len(chunks)} [{c['beat']} speed {speed}] {c['text'][:60]}…",
              file=sys.stderr)
        if i < len(chunks) - 1 and c["gap_after"] > 0:
            gap = os.path.join(work, f"gap_{i:03d}.wav")
            run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi",
                 "-i", "anullsrc=r=48000:cl=mono", "-t", str(c["gap_after"]), gap])
            parts.append(gap)

    listfile = os.path.join(work, "concat.txt")
    with open(listfile, "w") as f:
        for p in parts:
            f.write(f"file '{os.path.abspath(p)}'\n")
    joined = os.path.join(work, "joined.wav")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", listfile, "-c", "copy", joined])

    # trim head/tail silence, then loudness master
    filt = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.15,"
            "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.3,"
            f"areverse,loudnorm=I={a.lufs}:TP=-1.5:LRA=11")
    if a.out.endswith(".wav"):
        run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-af", filt,
             "-ac", "1", "-ar", "48000", a.out])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-i", joined, "-af", filt,
             "-ac", "1", "-ar", "48000", "-codec:a", "libmp3lame", "-b:a", "192k", a.out])

    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", a.out]).stdout.strip())
    words = len(text.split())
    print(f"done: {a.out}  {dur:.1f}s  {words} words  {words/(dur/60):.0f} wpm "
          f"(channel target 135-150)", file=sys.stderr)
    if not a.keep_chunks:
        shutil.rmtree(work, ignore_errors=True)

if __name__ == "__main__":
    main()
