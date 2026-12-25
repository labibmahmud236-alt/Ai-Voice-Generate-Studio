# Changelog

## v1.1.0 — 2026-12-25
- Labib locked BOTH Tone 1 (গভীর শান্ত কণ্ঠ) and Tone 2 (সবচেয়ে গভীর
  ভারী কণ্ঠ); Sample 3 dropped.
- Mandatory two-step selection ritual: script → tone samples → pick tone →
  pick voice category (ছেলে/মেয়ে × যুবক 18–24 / মধ্যবয়সী 25–40 /
  বৃদ্ধ 55+) → only then generate. Pre-specifying both skips the questions.
- 2×6 voice matrix: measured candidate voice for every tone × category
  cell; generate_voice.py takes --tone and --category.

## v1.0.0 — 2026-12-25
- Studio created from analysis of all 14 long videos on
  youtube.com/@labibmahmud-s (186 min, 2026-11-29 → 2026-12-23) plus clean
  generated voiceovers Labib had sent.
- Voice bible: pace ≈141 wpm, pitch median ≈130–145 Hz, expressive range
  ≥10 semitones, sentence pauses 0.35–0.55s, fixed beat structure
  (hook → intro → chapters → এই অংশের মূল কথা → ৩ করণীয় → closing).
- Emotion map, pronunciation guide, beat-map + generation + analysis scripts.
- 7 Muse TTS candidate voices measured on the standard Bangla sample;
  top 3 sent to Labib for his ear pick (provisional #1: deep calm narrator).
