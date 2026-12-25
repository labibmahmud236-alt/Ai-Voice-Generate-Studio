---
name: labib-voice-studio
description: Generate Bangla voiceover for Labib Mahmud's YouTube/Facebook long videos in the tone, pace, pauses and emotion pattern measured from his channel's long videos. Use whenever Labib gives a script and says "ভয়েস বানাও", asks for narration/voiceover in his channel voice, or sends a new voice reference to add to this studio.
version: 1.1.0
updated: 2026-12-25
---

# Labib Voice Studio — লাবিবের চ্যানেলের ভয়েস

Goal: a script Labib hands over comes back as a finished Bangla voiceover that
*sounds like his channel* — same narrator character, same energy curve, same
pauses — not a flat one-pass TTS read. His explicit complaint (2026-12-25):
plain generation does not hold human emotion and does not change tone where the
script changes tone. This skill exists to fix exactly that.

Read before every generation:
- `references/voice-matrix.md` — Labib's locked tones + 6 voice categories
  + the mandatory two-step selection ritual
- `references/voice-bible.md` — measured voice character + numbers
- `references/emotion-map.md` — beat-by-beat tone/speed/pause table
- `references/pronunciation.md` — English terms, numbers, names in Bangla speech
- `references/channel-analysis-2026-12-25.md` — the evidence (14 long videos)

## The voice in one paragraph

Warm, deep Bangladeshi male documentary narrator, roughly 30s. Confident
storyteller, never a newsreader drone and never shouting. Median pitch
≈130–145 Hz with a *wide* expressive range (low ≈100 Hz on serious lines,
peaks ≈195–220 Hz on hooks and questions). Fast, energetic explainer pace:
≈135–150 Bangla words/minute overall, short sentences (median 10 words),
a real pause after almost every sentence. Emotion comes from contrast:
suspense hook → warm greeting → clear fact delivery → slower serious warning →
curious question → firm chapter summary → warm, direct closing advice.

This is a **style match, not an exact clone**. A different TTS engine will not
have the identical timbre of the voice on the channel. Never promise Labib an
identical voice; promise (and deliver) the same character, pace, pauses and
emotion curve, in the closest voice he has approved by ear.

## Non-negotiable rules

0. **Selection before generation (Labib's system, 2026-12-25).** When a
   user gives a script and asks for voice, do NOT start generating.
   Step 1: send both tone samples — Tone 1 গভীর শান্ত, Tone 2 সবচেয়ে
   গভীর ভারী (the two tones Labib locked; Sample 3 is not offered) — and
   let the user pick. Step 2: only then ask the voice category —
   ছেলে/মেয়ে × যুবক-যুবতী (18–24) / মধ্যবয়সী (25–40) / বৃদ্ধ-বৃদ্ধা
   (55+), six options, never assumed from name/profile. Step 3: only
   after both picks, generate from the tone × category matrix in
   `references/voice-matrix.md`. Shortcuts only when the user
   pre-specifies both, or says "আগেরটাই" (reuse recorded pick); if they
   specify one, ask only the other. Labib's "আমার চ্যানেলের ভয়েসে" =
   ছেলে মধ্যবয়সী, tone still asked unless named.
1. **Never render a long script in one flat pass.** Split into emotional
   beats (hook / intro / fact / question / warning / number reveal / summary /
   advice / closing), render beat by beat at beat-specific speed, and join
   with measured silence gaps. This is the core fix for the flatness complaint.
2. **Labib's words stay Labib's words.** If he gives an exact script, do not
   rewrite it. Delivery markup, chunking, pronunciation spelling and pause
   punctuation may change; meaning and wording may not — unless he asks for a
   rewrite. If a line is un-sayable (too long, tangled numbers), flag it and
   propose the smallest fix instead of silently changing it.
3. **One voice identity per video.** Same approved voice for every beat.
   Emotion changes through speed, punctuation, pauses and phrasing — never by
   swapping voices mid-video.
4. **Pace target:** 135–150 words/min finished (including pauses). If the
   render lands under ~130, it will feel slow next to the channel; re-render
   faster rather than time-stretching (stretching dulls the voice).
5. **Pauses are part of the voice.** Sentence 0.35–0.55s, after a question
   0.6–0.8s, before a number reveal ~0.5s, chapter/summary break 0.8–1.1s.
   No gap longer than ~1.2s inside narration.
6. **Numbers are spoken, then explained.** Digits become Bangla words; big
   numbers get the channel's signature move: value + "মানে" + local-scale
   equivalent or comparison. See `references/pronunciation.md`.
7. **QA before delivery** (checklist below). A render with a misread name,
   swallowed number or clipped peak is not finished.
8. **Do not upload channel audio or full transcripts to the public GitHub
   repo.** Analysis summaries and metrics only. Reference audio Labib sends
   stays in the private workspace.

## Workflow: script → voice

### 1. Beat-map the script
Tag every paragraph/sentence group with one beat. Default channel structure
(measured across all 14 long videos — keep it when the script follows it):

| Order | Beat | What it sounds like |
|---|---|---|
| 1 | Hook (cold open, 30–50s) | Dramatic scene or shocking number, short punchy sentences, "ভাবুন তো…", rhetorical questions, promise: "আজ … ধাপে ধাপে / পানির মতো পরিষ্কার করে বলব" |
| 2 | Greeting + intro | Warm, smiling, slightly slower: "আসসালামু আলাইকুম, হাই আমি লাবিব মাহমুদ। প্রতিদিন এআই নিয়ে কাজ করি…" (fixed intro, only if the script has it) |
| 3 | Chapter facts | Clear, confident, steady energy; one idea per sentence |
| 4 | Question / turn | Curious, pitch rises: "প্রশ্ন হলো…?", "সত্যিই কি… নাকি…?", "কিন্তু আসল সত্যটা কী?" |
| 5 | Warning / risk | Slower, lower, serious: "তবে সাবধান…", "এখানেই বিপদটা" |
| 6 | Number reveal | Pause before, land the number, explain with "মানে…" |
| 7 | Chapter summary | Firm, conclusive: "এই অংশের মূল কথা…" (signature line, ~4× per video) |
| 8 | Opinion + advice | Personal, direct: "আমার মত হলো…", then numbered "এক… দুই… তিন…" করণীয় |
| 9 | Closing | Audience question for comments + one-line মূল বার্তা, warm finish |

Use `scripts/prepare_script.py` to get a first-pass beat map + chunk plan,
then correct it by reading the script yourself. The script is a helper, not
the director — you are.

### 2. Prepare the spoken text
- Chunk size: 1–3 sentences, ≤ ~320 characters per render chunk. A chunk
  never crosses a beat boundary.
- Punctuation is direction: `।` full stop = settle + pause; `,` = short lift;
  `—` = dramatic hold; `...` = suspense (sparingly, hook only); `?` = real
  rising question; `!` at most once or twice per video (the channel voice
  earns excitement with pitch, not exclamation).
- Split any sentence over ~18 words at a natural breath point with a comma,
  without changing words.
- Apply `references/pronunciation.md`: English product/company names in
  Bangla spelling (ওপেনএআই, চ্যাটজিপিটি, ক্লড, জেমিনি), digits → Bangla
  number words, dates spoken fully.
- Keep a delivery copy of the script (beat tags + spoken text) beside the
  audio so Labib can see/check what was said.

### 3. Render beat by beat
In Muse, synthesis is `/opt/hatch/bin/tts speak --language bn` (see the
spoken-audio skill). The voice comes from the tone × category matrix in
`references/voice-matrix.md` (Labib locked Tone 1 + Tone 2 on 2026-12-25;
ছেলে মধ্যবয়সী Tone 1/2 are the exact samples he approved).

Speed per beat (tts `--speed`, base 100; calibrate so finished pace lands
135–150 wpm — beat-dense sample measured 128–135 wpm at base 118; long-form chunks land closer to 141):

| Beat | Speed | Gap after |
|---|---|---|
| Hook | 118–122 | 0.6s |
| Greeting/intro | 114–118 | 0.7s |
| Fact | 120–124 | 0.4s |
| Question | 116–120 | 0.7s |
| Warning | 109–113 | 0.6s |
| Number reveal | 112–116 | 0.5s |
| Summary | 114–118 | 0.9s |
| Advice (এক/দুই/তিন) | 116–120 | 0.5s each |
| Closing | 112–116 | — |

`scripts/generate_voice.py` does chunking, per-beat speed, silence joins and
loudness in one run:

```sh
python3 scripts/generate_voice.py script.txt --out voice.mp3 --tone 2 --category female-middle
python3 scripts/generate_voice.py script.txt --out voice.mp3 --tone 1 --category male-middle
```

Outside Muse (ElevenLabs / Gemini TTS / other), export the same beat map as
a director's script instead: paste the voice prompt from
`references/voice-bible.md` §Director prompt, plus per-beat audio tags from
`references/emotion-map.md` §Tag export. Offer this file whenever Labib wants
to generate elsewhere.

### 4. Assemble + master
- Join chunks with the silence gaps above (script does this).
- Loudness: voiceover master ≈ **-16 LUFS, true peak ≤ -1.5 dBTP** (leaves
  headroom for music in the video edit; final YouTube mix ≈ -14 LUFS).
  The channel's published mixes peak hot (decoded peaks above 0 dBFS) —
  do not copy that; it is mix clipping, not voice character.
- Deliver WAV (master) + MP3 (small, easy download) when the script is long;
  MP3 alone is fine for short pieces. Always a fresh filename.

### 5. QA checklist (every render)
- [ ] Transcribe/listen-check: every name, number, date said correctly?
- [ ] Finished pace 135–150 wpm? Duration sane for the word count?
- [ ] Hook has energy, warning actually slows down, questions rise?
- [ ] No chunk-boundary clicks, no doubled/missing words at joins?
- [ ] Pauses present but none > ~1.2s; no long dead air at start/end
      (trim to ≤0.3s head, ≤0.5s tail)?
- [ ] Peak ≤ -1.5 dBTP, no clipping; loudness consistent across beats
      (no beat suddenly quieter/louder)?
- [ ] Delivery script file saved next to the audio?

If a beat fails, re-render only that beat and re-join. Never deliver a
known-bad render hoping Labib won't notice — he notices tone first.

### 6. Deliver
Audio attached in chat + one line: duration, pace, which voice (by
description/name, not internal ID), and anything he should check. If he
asked for voice only, do not silently start the video; the video studio
workflow (samples of both styles first) is separate.

## Adding a new voice reference (Labib will send more)

1. Save the file in the private workspace with date + his label. Never push
   the audio itself to the public repo.
2. Analyze with `scripts/analyze_voice.py <file>` (pitch, range, pauses,
   pace if transcript known) and note: character, emotion curve, where it
   differs from the current bible.
3. Append a dated entry to `references/voice-bible.md` §Reference log and
   update the targets only where the new evidence actually moves them.
   Never overwrite the old profile silently — version it.
4. If the new reference implies a different TTS voice choice, render the
   standard sample line (voice-bible §Sample line) in old vs new candidate
   and let Labib pick by ear. His pick locks; record it in the bible,
   in memory, and bump the version in CHANGELOG.
5. Push to GitHub when he asks (he asked for the initial push 2026-12-25;
   later pushes on his word, same as the video studio repo).

## Versioning
- v1.1.0 (2026-12-25): Labib locked Tone 1 (গভীর শান্ত) + Tone 2 (সবচেয়ে
  গভীর ভারী); added the mandatory two-step selection ritual (tone first,
  then ছেলে/মেয়ে × যুবক/মধ্যবয়সী/বৃদ্ধ category) and the 2×6 voice matrix
  with measured candidate voices for every cell.
- v1.0.0 (2026-12-25): built from all 14 long videos on
  youtube.com/@labibmahmud-s (186 minutes, 2026-11-29 → 2026-12-23) plus the
  clean generated voiceovers Labib had sent. Candidate TTS voices measured;
  final voice pending Labib's ear pick.
