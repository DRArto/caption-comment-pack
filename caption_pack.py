#!/usr/bin/env python3
import argparse,json,re
TAGS={"history":["#History","#HistoryFacts","#AncientHistory","#DidYouKnow","#LearnOnInstagram"],
"mythology":["#Mahabharata","#Mythology","#IndianHistory","#EpicStories","#DidYouKnow"],
"ai":["#AI","#ArtificialIntelligence","#PromptEngineering","#AITools","#ContentCreator"],
"creator":["#ContentCreator","#ReelsTips","#VideoEditing","#CreatorEconomy","#Shorts"],
"gaming":["#Gaming","#BossFight","#MinecraftStyle","#Shorts","#VoxelArt"]}
# char_limit: caption/description cap; max_tags: hashtags worth keeping
# (YouTube only surfaces the first 3 above the title).
PLATFORMS={"instagram":{"char_limit":2200,"max_tags":5},
"youtube":{"char_limit":5000,"max_tags":3},
"tiktok":{"char_limit":2200,"max_tags":5}}
def _vote(word):
    word=word.strip().upper()
    if not re.fullmatch(r"[A-Z0-9\u0900-\u097F]+",word):
        raise ValueError(f"vote option {word!r} must be one word (letters/digits only)")
    return word
def build(topic,niche="history",vote_a="YES",vote_b="NO",series="",platform="instagram",day=None,language="english"):
    if not topic.strip(): raise ValueError("topic must not be empty")
    if platform not in PLATFORMS: raise ValueError(f"unknown platform {platform!r}")
    if language not in ("english","hindi"): raise ValueError(f"unknown language {language!r}")
    if day is not None and (not isinstance(day,int) or isinstance(day,bool) or day<1): raise ValueError("day must be a positive whole number")
    vote_a,vote_b=_vote(vote_a),_vote(vote_b)
    if vote_a==vote_b: raise ValueError("vote options must differ")
    spec=PLATFORMS[platform]
    tags=TAGS.get(niche,TAGS["creator"])[:spec["max_tags"]]
    prefix=("Day %d | "%day if day else "")+(series.strip()+" | " if series.strip() else "")
    title=prefix+topic.strip()
    if language=="hindi":
        caption=f"{title}\n\nअंत तक देखो — ट्विस्ट जवाब बदल देता है।\n\nकमेंट में {vote_a} या {vote_b} लिखो। सिर्फ़ एक शब्द। अपनी तरफ़दारी करो।\n\nअगले एपिसोड के लिए फ़ॉलो करो।\n\n"+" ".join(tags)
        pinned=f"फ़ैसला करो: {vote_a} या {vote_b}? सबसे अच्छा तर्क अगले वीडियो में पिन होगा।"
        alt=f"{topic.strip()} पर छोटा वर्टिकल वीडियो। स्क्रीन पर लिखा है कि दर्शक {vote_a} या {vote_b} कमेंट करें।"
    else:
        caption=f"{title}\n\nWatch till the end — the twist changes the answer.\n\nComment {vote_a} or {vote_b}. One word. Defend your side.\n\nFollow for the next episode.\n\n"+" ".join(tags)
        pinned=f"Settle this: {vote_a} or {vote_b}? Best argument gets pinned next."
        alt=f"Short vertical video about {topic.strip()}. On-screen text asks viewers to comment {vote_a} or {vote_b}."
    return {"caption":caption,"pinned_comment":pinned,"hashtags":tags,"alt_text":alt,
            "platform":platform,"language":language,"char_limit":spec["char_limit"],
            "within_limit":len(caption)<=spec["char_limit"]}
def main():
    p=argparse.ArgumentParser(); p.add_argument("topic"); p.add_argument("--niche",default="history",choices=list(TAGS)); p.add_argument("--vote-a",default="YES"); p.add_argument("--vote-b",default="NO"); p.add_argument("--series",default=""); p.add_argument("--platform",default="instagram",choices=list(PLATFORMS),help="trim hashtags and check the caption limit for this platform"); p.add_argument("--day",type=int,default=None,help="series day number, e.g. --day 3 prefixes the caption with Day 3 |")
    p.add_argument("--language",default="english",choices=["english","hindi"],help="caption language; hindi uses Devanagari templates and vote words"); p.add_argument("--json",action="store_true",help="print the pack as JSON for pipelines")
    a=p.parse_args()
    try: pack=build(a.topic,a.niche,a.vote_a,a.vote_b,a.series,a.platform,a.day,a.language)
    except ValueError as e: p.error(str(e))
    if a.json: print(json.dumps(pack,indent=2)); return
    print("CAPTION:\n"+pack["caption"]+"\n\nPINNED COMMENT:\n"+pack["pinned_comment"]+"\n\nALT TEXT:\n"+pack["alt_text"])
    fits="within" if pack["within_limit"] else "OVER"
    print(f"\nCheck: {len(pack['caption'])}/{pack['char_limit']} caption characters ({fits} the {pack['platform']} limit), {len(pack['hashtags'])} hashtags")
if __name__=="__main__": main()
