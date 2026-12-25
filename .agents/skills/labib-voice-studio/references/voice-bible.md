# Voice Bible — লাবিবের চ্যানেলের কণ্ঠ

Measured 2026-12-25 from **all 14 long videos** (≥11 min, 186 minutes total)
on https://youtube.com/@labibmahmud-s, plus the clean AI voiceover files
Labib had sent for video edits (62s and 289s, no music bed). Shorts and the
4-minute video were excluded on Labib's instruction: long videos only.
Full evidence: `channel-analysis-2026-12-25.md`.

## Character

- **Who:** warm, deep Bangladeshi male narrator, ~30s. A knowledgeable friend
  explaining, not an anchor reading. Documentary/explainer energy in the
  family of Bangla explained-style channels, with Labib's own signature
  structure (hook → fixed intro → chapters → "এই অংশের মূল কথা" → ৩ করণীয়).
- **Timbre:** dark/warm, resonant chest voice, clear diction, slight smile in
  greeting/closing. Not gravelly, not nasal, not whispery, never shouting.
- **Attitude curve:** suspense and wonder in the hook → warmth in the intro →
  confident clarity in facts → genuine curiosity in questions → gravity in
  warnings → firmness in summaries → caring directness in advice.
- **Bangla:** standard spoken Bangla, Dhaka-neutral, with English tech terms
  pronounced the Bangla way (এআই, ওপেনএআই, ক্লড). Audience addressed as
  "আপনি/আপনারা", occasionally pulled in with "ভাবুন তো", "শুনুন".

## Measured numbers (targets for generation)

| Measure | Channel long videos | Clean voiceovers | Generation target |
|---|---|---|---|
| Pace | median **140.8 wpm** (127–154.5) | — | **135–150 wpm** finished |
| Sentence length | median **10 words** | — | 8–14 words |
| Pitch median (F0) | **≈145 Hz** (per-video 129–158) | 120–127 Hz | **130–145 Hz** |
| Pitch low (p10) | ≈100 Hz | ≈97 Hz | ≈95–110 Hz on serious lines |
| Pitch peak (p90) | ≈209 Hz | 172–182 Hz | **≥195 Hz** in hook/questions |
| Pitch range p10–p90 | ≈12.7 semitones | ≈10–10.8 | **≥10 semitones** — flat = wrong |
| Pause (≥0.25s) median | ≈0.4s, ~13/min | 0.53–0.85s, ~13/min | sentence 0.35–0.55s |
| Voiced ratio | ≈85% (music fills gaps) | 79–80% | ≈78–84% clean |
| Spectral centroid | ≈744 Hz (mix) | 862–906 Hz | warm/dark, not bright |

Segment check (4 videos, hook/intro/middle/outro): hook pitch median 138 Hz
with peaks ≈205; intro settles to ≈131; middle facts ≈132 with the widest
range; outro ≈136. The hook and the questions carry the pitch; the intro is
the calmest, warmest part. Reproduce that shape, not just the average.

## Signature delivery moves (use when the script invites them)

- **"ভাবুন তো…"** opens a scene; slight pause after, then the picture.
- **Rhetorical pair:** "সত্যিই কি …? নাকি …?" — first question rises high,
  second lands lower and slower.
- **"প্রশ্ন হলো…"** before the real question; beat of silence after.
- **Number + মানে:** "সাড়ে তিন ট্রিলিয়ন ডলার। মানে, তিন লাখ পঞ্চাশ হাজার
  কোটি ডলার।" Number lands, pause, explanation slower.
- **Contrast frame:** "একদিকে … অন্যদিকে …" / "সুখবর হলো … খারাপ খবর হলো …"
- **"এই অংশের মূল কথা…"** chapter summary, firm and a touch slower
  (53 occurrences across 14 videos ≈ 4 per video).
- **"আমার মত হলো…"** opinion, personal and direct, before advice.
- **Numbered advice:** "এক, … দুই, … তিন, …" each item its own breath,
  number word slightly stressed.
- **Closing question** to the audience + **one-line মূল বার্তা**.
- Fixed intro (when script includes it): "আসসালামু আলাইকুম, হাই আমি লাবিব
  মাহমুদ। প্রতিদিন এআই নিয়ে কাজ করি, এআই দিয়ে বিভিন্ন জিনিস বানাই এবং
  বিভিন্ন তথ্য সম্পর্কে আপনাদেরকে জানানোর চেষ্টা করি।" Warm, unhurried —
  the one place pace deliberately relaxes.

## TTS voice candidates in Muse (measured 2026-12-25)

Same 68-word Bangla sample (hook + question + intro + warning + summary),
language `bn`, speed 105. Channel targets: F0 median 130–145, range
≥10 semitones, pace ≈141 wpm at final speed.

| Candidate | Voice ID (agent use) | F0 med | p10–p90 | Range | Centroid | Verdict |
|---|---|---|---|---|---|---|
| Settled Lamppost — Indian, mid, calm | `avocado_v2:vd3_vd2_r8_rep1k_0369_v068_28k_g5k` | 145 | 108–219 | 12.2 st | 972 | **Tone 1 locked by Labib** (গভীর শান্ত) |
| Cautious Harbor — Indian, deep, resonant | `avocado_v2:vd2_r8_rep1k_0681_v068_28k_g5k` | 131 | 86–218 | 16.0 st | 887 | **Tone 2 locked by Labib** (সবচেয়ে গভীর ভারী) |
| Astonished Bell — Indian, smooth, seasoned | `avocado_v2:vd2_r82_rep5k_0740_v068_28k_g5k` | 142 | 114–197 | 9.4 st | 938 | #3 — smooth, slightly narrower range |
| Solemn Pillar — American, resonant, warm | `avocado_v2:vdc_5723` | 126 | 107–175 | 8.6 st | 712 | warm but flatter |
| Helio — American, gentle, friendly | `avocado_v2:MAI_03` | 113 | 90–171 | 11.0 st | 1035 | too light/bright |
| Impassioned Rudder — Indian, deep, resolute | `avocado_v2:vd2_r8_rep5k_3220_v068_28k_g5k` | 110 | 88–158 | 10.0 st | 887 | too low, peaks missing |
| Confident Trumpet — American, passionate storyteller | `avocado_v2:casper` | 191 | 134–283 | 13.0 st | 997 | far too high |

At speed 105 all candidates ran ≈128–133 wpm on the sample. Beat-by-beat
renders at base speed 118 measured 128–135 wpm on this beat-dense sample
(many directed pauses); long-form chunks with several sentences land closer
to the channel's ≈141 wpm. Final sample F0 medians: #1 146 Hz, #2 123 Hz,
#3 146 Hz, ranges 10.4–15.2 semitones. **Labib's pick (2026-12-25): keep
BOTH #1 and #2 as Tone 1 (গভীর শান্ত) and Tone 2 (সবচেয়ে গভীর ভারী)**;
#3 dropped. He added the two-step selection system (tone first, then
ছেলে/মেয়ে × যুবক/মধ্যবয়সী/বৃদ্ধ category) — full matrix and ritual in
`voice-matrix.md`. Never refer to voice IDs when talking to Labib; use the
description/name.

### Sample line (for comparing any future candidate)
> ভাবুন তো, একটা যন্ত্র নিজে নিজে সিদ্ধান্ত নিচ্ছে, আর মানুষ শুধু তাকিয়ে
> দেখছে। প্রশ্ন হলো, এটা কি সত্যিই ভবিষ্যৎ, নাকি আমরা একটু বেশি ভয় পাচ্ছি?
> আজ পুরো বিষয়টা ধাপে ধাপে, পানির মতো পরিষ্কার করে বলব। আসসালামু আলাইকুম,
> হাই আমি লাবিব মাহমুদ। তবে সাবধান, শিরোনাম দেখেই বিশ্বাস করবেন না। প্রমাণ
> কোথায়, সেটাই আগে দেখতে হবে। এই অংশের মূল কথা একটাই, প্রযুক্তি শক্তিশালী,
> কিন্তু সিদ্ধান্তটা এখনো মানুষের হাতেই থাকা উচিত।

## Director prompt (for ElevenLabs / Gemini TTS / other engines)

Paste with the script when generating outside Muse:

> Deep, warm Bangladeshi male narrator in his 30s, documentary explainer.
> Confident storyteller energy, clear standard Bangla diction, English tech
> terms pronounced in Bangla style. Fast but clear pace, about 140 words per
> minute, short sentences with a real pause after each. Wide expressive pitch:
> suspenseful and rising in the hook and in questions, warm and relaxed in the
> greeting, steady and clear for facts, slower and graver for warnings, firm
> for chapter summaries, caring and direct for advice. Never monotone, never
> shouting, never a newsreader drone. Land big numbers with a pause before
> them, then explain them simply.

## Reference log

- **2026-12-25 — Channel corpus v1.** 14 long videos, 2026-11-29 →
  2026-12-23, 186 min. One consistent narrator character across all 14;
  no voice change between videos. Plus 2 clean generated voiceovers Labib
  sent (2026-12-25), same character, slightly lower pitch without the mix.
  Targets above set from this corpus.
- **2026-12-25 — Tones locked + selection system.** Labib picked Sample 1
  (গভীর শান্ত) and Sample 2 (সবচেয়ে গভীর ভারী) to keep both, and designed
  the ritual: script → tone samples → user picks tone → user picks voice
  category (ছেলে/মেয়ে × যুবক 18–24 / মধ্যবয়সী 25–40 / বৃদ্ধ 55+) → only
  then generate. 12-cell matrix voices measured and set in
  `voice-matrix.md`. More references he plans to send will be appended here.
