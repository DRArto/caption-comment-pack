import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from caption_pack import build
class T(unittest.TestCase):
    def test_vote_everywhere(self):
        p=build("Test topic","ai","HUMAN","AI"); self.assertIn("HUMAN or AI",p["caption"]); self.assertIn("HUMAN",p["pinned_comment"])
    def test_hashtags(self): self.assertEqual(len(build("x","history")["hashtags"]),5)
    def test_same_vote_rejected(self):
        with self.assertRaises(ValueError): build("x","ai","AI","ai")
    def test_empty_topic_rejected(self):
        with self.assertRaises(ValueError): build("  ","ai")
    def test_youtube_trims_tags(self):
        p=build("x","history",platform="youtube")
        self.assertEqual(len(p["hashtags"]),3); self.assertEqual(p["char_limit"],5000); self.assertTrue(p["within_limit"])
    def test_multiword_vote_rejected(self):
        with self.assertRaises(ValueError): build("x","ai","MY SIDE","AI")
    def test_day_prefix(self):
        p=build("Stone Troll","gaming",series="Altgard",day=2)
        self.assertTrue(p["caption"].startswith("Day 2 | Altgard | Stone Troll"))
    def test_bad_day_rejected(self):
        for bad in (0,-1,1.5,"3"):
            with self.assertRaises(ValueError): build("x","ai",day=bad)
    def test_unknown_platform_rejected(self):
        with self.assertRaises(ValueError): build("x","ai",platform="myspace")
    def test_hindi_pack(self):
        p=build("काग़ज़ का पुल","ai","हाँ","नहीं",language="hindi")
        self.assertEqual(p["language"],"hindi"); self.assertIn("हाँ या नहीं",p["caption"])
        self.assertIn("फ़ैसला करो",p["pinned_comment"]); self.assertIn("कमेंट करें",p["alt_text"])
    def test_unknown_language_rejected(self):
        with self.assertRaises(ValueError): build("x","ai",language="hinglish")
if __name__=="__main__": unittest.main()
