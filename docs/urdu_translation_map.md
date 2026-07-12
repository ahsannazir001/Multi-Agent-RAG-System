# Urdu Translation Map

## Purpose

The app keeps the original syllabus and PDF-derived values in English so backend matching, quiz generation, and cache keys continue to work. Urdu mode translates only the displayed text through `backend/i18n.py`.

To avoid scattered hard-coded fixes, topic and focus translations are now stored in:

`backend/data_ur/topic_translation_map.json`

## What Is Covered

The map currently covers:

- Focus areas shown in the study-plan form.
- Core A1/B1 topics from `backend/data/A1_Syllabus.txt`.
- PDF focus labels derived from filenames, such as `B1 Computer`, `crpc`, `ppc`, and `Lower Course`.
- Generated topic suffixes used when the requested study days exceed the number of base topics:
  - `Key concepts and definitions`
  - `Procedure and practical steps`
  - `Important points and exam notes`
  - `Case examples and application`
  - `Common mistakes and tips`
  - `Comparison and difference`
  - `Rights, duties and responsibilities`
  - `Revision and practice focus`
  - `Legal provisions and scope`
  - `Study strategy and summary`
- Common generated phrases such as `purpose of`, `procedure of`, and `exam importance of`.

## How It Works

`backend/i18n.py` loads the JSON map and combines it with the existing Urdu replacements. The combined list is sorted by English phrase length before replacement. This prevents short words like `Syllabus` from partially translating longer phrases like `B1 Computer Syllabus`.

## Current Limitation

This is still a translation-map approach. It is good for quick fixes and topic labels, but it is not the same as a full Urdu content source.

For final thesis quality, the recommended next step is a separate Urdu data source, for example:

```text
backend/data_ur/
  topic_translation_map.json
  topics.json
  A1_Syllabus_ur.txt
  Lower_Course_ur.txt
  crpc_ur.txt
  ppc_ur.txt
```

In that final design:

- English mode uses the existing English syllabus/PDF data.
- Urdu mode uses Urdu topic titles, theory, MCQs, tricks, and explanations directly.
- `i18n.py` remains useful for UI labels and fallback cleanup only.

## Update Rule

When a new English topic appears in Urdu mode:

1. Add the exact English phrase to `topic_translation_map.json`.
2. Run a quick render check in Urdu mode.
3. Keep hidden form values in English, because backend matching depends on them.
