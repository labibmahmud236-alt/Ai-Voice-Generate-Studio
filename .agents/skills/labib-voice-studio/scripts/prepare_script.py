#!/usr/bin/env python3
"""Beat-map a Bangla script for Labib Voice Studio.

Usage: prepare_script.py script.txt [--json]
Splits into sentences, tags each with an emotional beat, groups into
render chunks (<=320 chars, never crossing a beat). First-pass helper:
the agent directing the render should correct the map by reading.
"""
import re, sys, json

BEAT_SPEED = {  # tts --speed at base 112; see references/emotion-map.md
    "hook": 112, "promise": 110, "intro": 108, "fact": 114,
    "question": 110, "warning": 103, "sad": 101, "number": 106,
    "summary": 108, "opinion": 110, "advice": 110, "closing": 106,
}
BEAT_GAP = {  # silence after chunk, seconds
    "hook": 0.6, "promise": 0.6, "intro": 0.7, "fact": 0.4,
    "question": 0.7, "warning": 0.6, "sad": 0.8, "number": 0.5,
    "summary": 0.9, "opinion": 0.5, "advice": 0.5, "closing": 0.4,
}

def split_sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[।!?])\s+", text)
    return [p.strip() for p in parts if p.strip()]

def classify(sentence, idx, intro_idx):
    s = sentence
    if intro_idx is not None and idx < intro_idx:
        if "বলব" in s or "বুঝিয়ে দেব" in s or "পরিষ্কার করে" in s:
            return "promise"
        if "?" in s:
            return "question"
        return "hook"
    if "আসসালামু আলাইকুম" in s or "আমি লাবিব মাহমুদ" in s or "প্রতিদিন এআই নিয়ে কাজ করি" in s:
        return "intro"
    if "এই অংশের মূল কথা" in s or "মূল বার্তা" in s or "মূল কথা একটাই" in s:
        return "summary"
    if "কমেন্টে" in s or "আপনার মত" in s or "আপনাদের কাছে আমার প্রশ্ন" in s:
        return "closing"
    if "করণীয়" in s or re.match(r"^(এক|দুই|তিন|চার)[,।]", s):
        return "advice"
    if "আমার মত" in s or "আমার নিজের মত" in s:
        return "opinion"
    if any(k in s for k in ["সাবধান", "বিপদ", "ঝুঁকি", "সতর্ক", "ম্যালওয়্যার", "পাসওয়ার্ড চুরি", "ভয় পাবেন না"]):
        return "warning"
    if any(k in s for k in ["মারা গে", "মৃত্যু", "জিম্মি", "লাশ", "কান্না"]):
        return "sad"
    if "?" in s or "প্রশ্ন হলো" in s:
        return "question"
    if re.search(r"[0-9০-৯]", s) and any(k in s for k in ["বিলিয়ন", "ট্রিলিয়ন", "কোটি", "শতাংশ", "ডলার", "লাখ"]):
        return "number"
    return "fact"

def plan(text):
    sentences = split_sentences(text)
    intro_idx = next((i for i, s in enumerate(sentences)
                      if "আসসালামু আলাইকুম" in s or "আমি লাবিব মাহমুদ" in s), None)
    tagged = [(classify(s, i, intro_idx), s) for i, s in enumerate(sentences)]
    chunks = []
    for beat, s in tagged:
        if chunks and chunks[-1]["beat"] == beat and len(chunks[-1]["text"]) + 1 + len(s) <= 320:
            chunks[-1]["text"] += " " + s
        else:
            chunks.append({"beat": beat, "text": s,
                           "speed": BEAT_SPEED[beat], "gap_after": BEAT_GAP[beat]})
    return chunks

if __name__ == "__main__":
    text = open(sys.argv[1], encoding="utf-8").read()
    chunks = plan(text)
    if "--json" in sys.argv:
        print(json.dumps(chunks, ensure_ascii=False, indent=2))
    else:
        words = len(text.split())
        print(f"{words} words, {len(chunks)} chunks, "
              f"est. {words/141:.1f} min at channel pace (141 wpm)\n")
        for i, c in enumerate(chunks, 1):
            print(f"{i:02d}. [{c['beat']} · speed {c['speed']} · gap {c['gap_after']}s] {c['text']}")
