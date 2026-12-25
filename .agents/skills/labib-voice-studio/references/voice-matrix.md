# Voice Matrix — টোন × কণ্ঠ (Labib's selection system, 2026-12-25)

Labib heard three tone samples and locked **two tones**. He then designed
the selection system every user of this skill goes through. Follow it
exactly: **no generation before both selections are made.**

## The two tones (locked by Labib)

| Tone | Name (Bangla) | Character | Delivery |
|---|---|---|---|
| **Tone 1** | গভীর শান্ত কণ্ঠ | Deep, calm, smooth narrator | Base speed, normal gaps, wide but controlled pitch |
| **Tone 2** | সবচেয়ে গভীর ভারী কণ্ঠ | Deepest, heaviest, weightiest narrator | Deeper voice variant, speed −4 vs Tone 1, gaps +0.1s, extra gravity in warning/summary |

Sample 3 (smooth seasoned) was **not** picked — do not offer it.
Tone is the delivery character; the voice category below is the timbre
(age/gender). For ছেলে-মধ্যবয়সী the two tones are the exact sample voices
Labib heard. For other categories, each tone has its own matched voice
variant in the matrix, so Tone 2 always sounds deeper/heavier than Tone 1
within that category.

## The six voice categories

Age bands: যুবক/যুবতী 18–24 · মধ্যবয়সী 25–40 · বৃদ্ধ/বৃদ্ধা 55+.
Speed offset vs base: youth +4, middle 0, elderly −8 (elderly also gets
slightly longer gaps). Measured F0 from the standard Bangla sample,
2026-12-25.

| Category | Tone 1 voice (agent ID) | F0 | Tone 2 voice (agent ID) | F0 |
|---|---|---|---|---|
| ছেলে · যুবক (male-youth) | Easy Raft, smooth calm `avocado_v2:qvd_02767` | 156 | Exuberant Bongo, rich energetic `avocado_v2:vd2_r82_rep5k_0718_v068_28k_g5k` | 130 |
| ছেলে · মধ্যবয়সী (male-middle) | Settled Lamppost, Indian calm `avocado_v2:vd3_vd2_r8_rep1k_0369_v068_28k_g5k` | 146 | Cautious Harbor, Indian deep resonant `avocado_v2:vd2_r8_rep1k_0681_v068_28k_g5k` | 123 |
| ছেলে · বৃদ্ধ (male-elderly) | Wise Lighthouse, calm wise `avocado_v2:TruthTeller` | 147 | Seasoned Walnut, deep professional `avocado_v2:qvd_02331` | 119 |
| মেয়ে · যুবতী (female-youth) | Breezy Skateboard, youthful `avocado_v2:vdc_16748` | 220 | Joyful Ribbon, Indian high joyful `avocado_v2:vd2_r8_rep500_0128_v068_28k_g5k` | 252 |
| মেয়ে · মধ্যবয়সী (female-middle) | Gentle Raincloud, Indian low calm `avocado_v2:vd3_vd2_r8_rep5k_2803_v068_28k_g5k` | 197 | Measured Clock, deep warm `avocado_v2:vdc_6534` | 186 |
| মেয়ে · বৃদ্ধা (female-elderly) | Homespun Basket, thin kindly `avocado_v2:myrtle` | 207 | Dignified Harp, deep resonant `avocado_v2:vd3_qvd_03269` | 189 |

Never refer to voice IDs when talking to the user — use the Bangla category
and tone names. Age impression is approximate (TTS voices carry no exact
age); if a user says a category sounds too young/old, swap that cell,
re-measure, and log the change here + CHANGELOG.

## Selection ritual (mandatory, in this order)

When a user gives a script and asks for voice generation:

**Step 1 — Tone first.** Do not start generating. Send both tone samples
(the standard sample line in `voice-bible.md`, ছেলে-মধ্যবয়সী, Tone 1 and
Tone 2 — render fresh if no saved sample is at hand) and ask which tone:
"Tone 1 — গভীর শান্ত" or "Tone 2 — সবচেয়ে গভীর ভারী". Use tappable
options in Muse. Wait for the pick.

**Step 2 — Voice category.** Only after the tone is picked, ask for the
voice: ছেলে/মেয়ে × যুবক-যুবতী/মধ্যবয়সী/বৃদ্ধ-বৃদ্ধা — six options:
ছেলে যুবক · ছেলে মধ্যবয়সী · ছেলে বৃদ্ধ · মেয়ে যুবতী · মেয়ে মধ্যবয়সী ·
মেয়ে বৃদ্ধা. Never assume the user's gender or age from their name or
profile. If they are unsure, offer short samples of the categories.
Wait for the pick.

**Step 3 — Generate.** Only now render, with the matrix cell for
(tone × category), beat-by-beat per SKILL.md. Confirm the combination in
one line as you start: e.g. "Tone 2 (গভীর ভারী) + মেয়ে মধ্যবয়সী কণ্ঠে
বানাচ্ছি।"

### Shortcuts (only these)
- User pre-specifies **both** tone and category in the request
  ("Tone 2, মেয়ে মধ্যবয়সী কণ্ঠে বানাও") → generate directly, no questions.
- User specifies **one** → ask only the other step.
- User says "আগেরটাই / same as last time" → reuse their recorded pick.
- Labib says "আমার চ্যানেলের ভয়েসে" → category is ছেলে মধ্যবয়সী; still ask
  Tone 1 or 2 unless he named one (he kept both tones deliberately).
- A selection is per video/script, not forever, unless the user says to
  always use it — then record it in memory and stop asking.
