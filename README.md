# Ai Voice Generate Studio — লাবিব মাহমুদ

Bangla voiceover studio for Labib Mahmud's YouTube/Facebook long videos
([youtube.com/@labibmahmud-s](https://youtube.com/@labibmahmud-s)).

Built 2026-12-25 by analyzing the voice of **all 14 long videos** on the
channel (186 minutes): narrator character, pitch and expressive range, pace
(≈141 words/min), pauses, and the beat-by-beat emotion curve — suspense hook
→ warm intro → clear facts → curious questions → serious warnings → firm
chapter summaries → direct advice. The skill turns any script Labib provides
into a voiceover in that same character, rendered beat by beat (never one
flat pass), with measured silence gaps and loudness mastering.

## Layout

- `.agents/skills/labib-voice-studio/SKILL.md` — the skill: rules + workflow
- `.agents/skills/labib-voice-studio/references/voice-matrix.md` — locked
  tones, 6 voice categories, selection ritual
- `.agents/skills/labib-voice-studio/references/voice-bible.md` — measured
  voice character, targets, candidate voices, director prompt
- `.agents/skills/labib-voice-studio/references/emotion-map.md` — tone,
  pitch, speed and pause per beat (+ audio-tag export for other engines)
- `.agents/skills/labib-voice-studio/references/pronunciation.md` — English
  terms, numbers, names as spoken Bangla
- `.agents/skills/labib-voice-studio/references/channel-analysis-2026-12-25.md`
  — evidence: per-video measurements for the 14 long videos
- `.agents/skills/labib-voice-studio/scripts/prepare_script.py` — beat-map a
  script into render chunks
- `.agents/skills/labib-voice-studio/scripts/generate_voice.py` — generate
  the voiceover (Muse TTS, Bangla), beat by beat
- `.agents/skills/labib-voice-studio/scripts/analyze_voice.py` — measure any
  new voice reference (pitch, range, pauses) before adding it

## Selection system (Labib's design)

Generation never starts immediately. Two steps first:

1. **Tone** — Tone 1 গভীর শান্ত কণ্ঠ / Tone 2 সবচেয়ে গভীর ভারী কণ্ঠ
   (both locked by Labib from samples, 2026-12-25). User hears both
   samples and picks one.
2. **Voice category** — ছেলে/মেয়ে × যুবক-যুবতী (18–24) / মধ্যবয়সী
   (25–40) / বৃদ্ধ-বৃদ্ধা (55+). Six categories, each with a matched
   voice for both tones (12-cell matrix in
   `.agents/skills/labib-voice-studio/references/voice-matrix.md`).

Only after both picks does generation start. If the user pre-specifies
both ("Tone 2, মেয়ে মধ্যবয়সী কণ্ঠে বানাও"), it goes straight to work.

## Use

Give Muse a script and say **"ভয়েস বানাও"** — it will ask tone, then
category, then generate. Or directly:

```sh
python3 .agents/skills/labib-voice-studio/scripts/prepare_script.py script.txt
python3 .agents/skills/labib-voice-studio/scripts/generate_voice.py script.txt --out voice.mp3 --tone 2 --category female-middle
```

New voice references Labib sends get analyzed, appended to the voice bible's
reference log (versioned, never overwritten), and — if they imply a new TTS
voice — compared on the standard sample line for his ear pick.

Note: this is a style/character match, not an exact voice clone. Channel
audio and full transcripts are not stored in this public repo; analysis
summaries and metrics only.
