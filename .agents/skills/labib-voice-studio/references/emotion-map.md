# Emotion Map — কোথায় কোন টোন

The channel voice is not "emotional" everywhere; it is emotional *in the
right places*. Flat generation fails because it averages all of this into
one tone. Direct each beat separately.

| Beat | Emotion | Pitch | Pace (tts speed) | Pause after | Text cues that trigger it |
|---|---|---|---|---|---|
| Hook | Suspense, wonder | High, wide swings, peaks ≥200 Hz | 118–122 | 0.6s | ভাবুন তো, একটা সংখ্যা শুনুন, scene-setting first lines |
| Hook question | Curiosity, disbelief | Rise high, hold | 116–120 | 0.7s | সত্যিই কি…? নাকি…? এটা কি সিনেমার গল্প? |
| Promise | Confident, reassuring | Mid, firm | 116–120 | 0.6s | আজ … ধাপে ধাপে / পানির মতো পরিষ্কার করে বলব |
| Greeting + intro | Warm, smiling | Mid-low ≈130, narrow | 114–118 | 0.7s | আসসালামু আলাইকুম, হাই আমি লাবিব মাহমুদ |
| Fact / explanation | Clear, confident | Mid, steady with lifts on key words | 120–124 | 0.4s | dates, events, how-it-works |
| Contrast | Tension | Lift on একদিকে, drop on অন্যদিকে | 118–122 | 0.5s | একদিকে… অন্যদিকে…, সুখবর… খারাপ খবর… |
| Question / turn | Curious, inviting | Rising end | 116–120 | 0.7s | প্রশ্ন হলো…? কিন্তু আসল সত্যটা কী? |
| Warning / risk | Serious, grave | Low ≈100–115, narrow | 108–114 | 0.6s | তবে সাবধান, বিপদ, ঝুঁকি, ম্যালওয়্যার, পাসওয়ার্ড |
| Sad / human cost | Soft, heavy | Low, slow, gentle | 98–104 | 0.8s | deaths, families, জিম্মি, সংকট — never sensational |
| Number reveal | Weight, amazement | Pause, land low-firm, explain mid | 112–116 | 0.5s | big money, counts, percentages + মানে… |
| Chapter summary | Firm, conclusive | Mid-low, decisive fall at end | 114–118 | 0.9s | এই অংশের মূল কথা… |
| Opinion | Personal, honest | Mid, conversational | 116–120 | 0.5s | আমার মত হলো…, আমার নিজের মত… |
| Advice list | Caring, direct | Mid, stress এক/দুই/তিন | 116–120 | 0.5s each | তিনটা করণীয়, এক… দুই… তিন… |
| Audience question | Open, inviting | Rise, smile | 114–118 | 0.7s | আপনার মত কী? কমেন্টে জানান |
| Closing line | Warm, resolved | Mid-low, gentle fall | 112–116 | end | মূল বার্তা এক লাইনে…, শেষ কথা |

## Rules of contrast

- **Never two high-energy beats back to back without a settle.** After the
  hook's peak, the intro deliberately calms down. After a warning, the
  summary firms up. The curve is the emotion.
- **Questions must actually rise.** If a render reads "প্রশ্ন হলো…?" flat,
  re-render that chunk alone; do not accept it.
- **Warnings slow down.** Speed drop of ~8–10 points vs facts is audible
  and is exactly what the channel does. Same for human-cost lines — slower
  and softer, never dramatic-music voice.
- **Excitement ≠ volume.** Peaks come from pitch, not loudness. Keep chunk
  loudness matched; a beat that jumps in volume sounds pasted.
- **One idea, one breath.** Sentences over ~18 words get a comma-breath;
  lists get a pause per item.

## Tag export (ElevenLabs v3-style / director scripts)

When exporting a script for an engine that reads audio tags, map beats to
tags and keep the spoken text identical:

| Beat | Tag |
|---|---|
| Hook | `[suspenseful]` / `[curious]` |
| Hook question | `[in disbelief]` |
| Greeting/intro | `[warm]` `[smiling]` |
| Fact | `[confident]` `[clear]` |
| Question/turn | `[curious]` |
| Warning | `[serious]` `[slower]` |
| Sad/human cost | `[somber]` `[soft]` |
| Number reveal | `[emphatic]` |
| Summary | `[firm]` |
| Opinion/advice | `[sincere]` `[direct]` |
| Closing | `[warm]` |

For Muse's own TTS, **strip all tags** — it would read them aloud. There,
emotion is carried by beat chunking + speed + punctuation + pauses only.
