# Caption Comment Pack

Generate a full posting pack for a Reel/Short: caption, comment vote, pinned comment, hashtags and alt text.

Views without comments is the most common beginner problem. This tool builds the debate into the post itself: a clear A-vs-B question viewers can answer in one word.

## Quick start
```bash
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI
python3 caption_pack.py "Why AI prompts sound robotic" --niche ai --vote-a HUMAN --vote-b AI
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI --json
python3 caption_pack.py "Chanakya vs Machiavelli" --niche history --vote-a CHANAKYA --vote-b MACHIAVELLI --platform youtube
python3 caption_pack.py "Stone Troll" --niche gaming --series Altgard --day 2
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

Roadmap: Hindi captions. MIT licensed.
