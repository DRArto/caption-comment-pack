# Caption Comment Pack

Generate a full posting pack for a Reel/Short: caption, comment vote, pinned comment, hashtags and alt text.

Views without comments is the most common beginner problem. This tool builds the debate into the post itself: a clear A-vs-B question viewers can answer in one word.

## How to use (step by step)

No install and no dependencies — you only need Python 3.9+.

1. Clone the repo and enter it:
   ```bash
   git clone https://github.com/DRArto/caption-comment-pack.git
   cd caption-comment-pack
   ```
2. Check Python is available: `python3 --version` (3.9 or newer).
3. Pick your topic and the two one-word vote options viewers will comment:
   ```bash
   python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI
   ```
4. Copy each block from the output into your post:
   ```text
   CAPTION:
   Chanakya vs Machiavelli
   Watch till the end — the twist changes the answer.
   Comment CHANAKYA or MACHIAVELLI. One word. Defend your side.
   ...
   PINNED COMMENT:
   Settle this: CHANAKYA or MACHIAVELLI? Best argument gets pinned next.
   ALT TEXT: ...
   Check: 237/2200 caption characters (within the instagram limit), 5 hashtags
   ```
5. Post the video, paste the caption, then post the pinned comment yourself and pin it. Say the vote on screen in the last 2 seconds too — caption-only votes get ignored.

### Options
- `--niche history|mythology|ai|creator|gaming` — hashtag set.
- `--vote-a WORD` / `--vote-b WORD` — the two one-word options.
- `--platform instagram|youtube|tiktok` — trims hashtags and checks the caption limit.
- `--series NAME --day N` — daily series prefix, e.g. `Day 2 |`.
- `--language english|hindi` — Hindi uses Devanagari caption, pinned comment and alt text; vote words may be Devanagari.
- `--json` — pack as JSON for pipelines.
- `python3 caption_pack.py --help` — full help. Tests: `python3 -m unittest discover -s tests -v`.

## Quick start
```bash
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI
python3 caption_pack.py "Why AI prompts sound robotic" --niche ai --vote-a HUMAN --vote-b AI
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI --json
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI --platform youtube
python3 caption_pack.py "Stone Troll" --niche gaming --series Altgard --day 2
python3 caption_pack.py "काग़ज़ का पुल" --niche ai --vote-a हाँ --vote-b नहीं --language hindi
```

`--json` prints caption, pinned comment, hashtags and alt text as JSON, so the pack can feed a posting pipeline or scheduler. `--platform instagram|youtube|tiktok` trims hashtags to what each platform actually surfaces (YouTube shows the first 3) and checks the caption against its character limit. Vote options must be one word each — identical, multi-word or empty inputs are rejected instead of producing a broken pack.

## What it does
- Hook-first caption (the first line works alone in the feed).
- One-word comment vote + a pinned comment that starts the argument.
- Hashtag sets by niche: history, mythology, ai, creator, gaming.
- Alt text for accessibility, and a length/hashtag sanity check.

## Who this helps
Creators who finish the video and then stare at an empty caption box.

`--day N` prefixes the caption with `Day N |` for daily series (combine with `--series`).

MIT licensed.
