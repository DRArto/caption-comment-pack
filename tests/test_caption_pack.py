import unittest,sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]))
from caption_pack import build
class T(unittest.TestCase):
    def test_vote_everywhere(self):
        p=build("Test topic","ai","HUMAN","AI"); self.assertIn("HUMAN or AI",p["caption"]); self.assertIn("HUMAN",p["pinned_comment"])
    def test_hashtags(self): self.assertEqual(len(build("x","history")["hashtags"]),5)
if __name__=="__main__": unittest.main()
