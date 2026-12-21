#!/usr/bin/env python3
import argparse
TAGS={"history":["#History","#HistoryFacts","#AncientHistory","#DidYouKnow","#LearnOnInstagram"],
"mythology":["#Mahabharata","#Mythology","#IndianHistory","#EpicStories","#DidYouKnow"],
"ai":["#AI","#ArtificialIntelligence","#PromptEngineering","#AITools","#ContentCreator"],
"creator":["#ContentCreator","#ReelsTips","#VideoEditing","#CreatorEconomy","#Shorts"],
"gaming":["#Gaming","#BossFight","#MinecraftStyle","#Shorts","#VoxelArt"]}
def build(topic,niche="history",vote_a="YES",vote_b="NO",series=""):
    tags=TAGS.get(niche,TAGS["creator"]); title=(series+" | " if series else "")+topic
    caption=f"{title}\n\nWatch till the end — the twist changes the answer.\n\nComment {vote_a} or {vote_b}. One word. Defend your side.\n\nFollow for the next episode.\n\n"+" ".join(tags)
    pinned=f"Settle this: {vote_a} or {vote_b}? Best argument gets pinned next."
    alt=f"Short vertical video about {topic}. On-screen text asks viewers to comment {vote_a} or {vote_b}."
    return {"caption":caption,"pinned_comment":pinned,"hashtags":tags,"alt_text":alt}
def main():
    p=argparse.ArgumentParser(); p.add_argument("topic"); p.add_argument("--niche",default="history",choices=list(TAGS)); p.add_argument("--vote-a",default="YES"); p.add_argument("--vote-b",default="NO"); p.add_argument("--series",default="")
    a=p.parse_args(); pack=build(a.topic,a.niche,a.vote_a.upper(),a.vote_b.upper(),a.series)
    print("CAPTION:\n"+pack["caption"]+"\n\nPINNED COMMENT:\n"+pack["pinned_comment"]+"\n\nALT TEXT:\n"+pack["alt_text"])
    print(f"\nCheck: {len(pack['caption'])} caption characters, {len(pack['hashtags'])} hashtags")
if __name__=="__main__": main()
