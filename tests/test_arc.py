import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/"cityarc-film/scripts"),str(ROOT)]
import install
import music
import renderer
import storyboard as sb
import numpy as np

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name)

    def test_install(self):
        dest=install.install(self.base)
        self.assertTrue((dest/"SKILL.md").exists())
        self.assertTrue((dest/"shaders/scene.frag").exists())
        self.assertFalse((dest/"examples").exists())
        with self.assertRaises(FileExistsError):
            install.install(self.base)

    def test_plan(self):
        f=sb.scaffold(self.base,"广西","GUANGXI")
        b=sb.read(f)
        self.assertEqual((len(b["shots"]),b["shots"][0]["cn"]),(39,"广西"))
        self.assertEqual(b["shots"][0],b["shots"][-1])
        with self.assertRaises(ValueError):
            sb.check(b,self.base,False)
        for i,s in enumerate(b["shots"]):
            if not s["cn"]:
                s.update(cn="样例"+str(i),en="TEST")
        sb.check(b,self.base,False)
        self.assertEqual(len(sb.prompts(b)),36)
        with self.assertRaises(FileExistsError):
            sb.scaffold(self.base,"云南","YUNNAN")
        with self.assertRaises(ValueError):
            sb.plate(self.base,{"file":"../secrets.png"})
        b["shots"][4]["arc"]=[.99,1]
        with self.assertRaises(ValueError):
            sb.check(b,self.base,False)

    def test_templates(self):
        self.assertEqual((len(sb.CUTS),sb.CUTS[-3:]),(40,[945,1051,1203]))
        self.assertEqual(sb.read(sb.ROOT/"templates/wuzhou.json"), sb.read(ROOT/"examples/wuzhou/storyboard.json"))
        for city in ("hangzhou","wuzhou"):
            root=ROOT/"examples"/city
            b=sb.read(root/"storyboard.json")
            sb.check(b,root)
            for s in b["shots"]:
                self.assertGreater(min(renderer.load(root,s).size),0)
            t1=sb.timing(0,0,sb.CUTS,b["shots"])[2]
            t0=sb.timing(38,1202,sb.CUTS,b["shots"])[2]
            self.assertAlmostEqual(t1-t0,1/60)
            bad=copy.deepcopy(b)
            bad["shots"][-1]["en"]="MISMATCH"
            with self.assertRaises(ValueError):
                sb.check(bad,root)

    def test_bundled_reference(self):
        path,pcm,credit,cuts=music.prepare(self.base)
        self.assertEqual(path,music.REFERENCE)
        self.assertEqual(credit,music.REFERENCE_CREDIT)
        self.assertEqual(cuts,sb.CUTS)
        self.assertFalse((self.base/"track.wav").exists())
        self.assertLess(abs(len(pcm)-music.LENGTH),1024)
        self.assertEqual(pcm.shape[1],2)
        self.assertTrue(np.max(abs(pcm))>.2)
        with self.assertRaises(ValueError):
            music.prepare(self.base,snap=True)

    def test_custom_audio_and_sync(self):
        a=music.local_track(music.REFERENCE,0)*.5
        self.assertEqual(a.shape,(962400,2))
        self.assertTrue(0.2<np.max(abs(a))<1)
        self.assertLess(np.std(a[16*48000+24000:17*48000]),.5*np.std(a[:48000]))
        cuts=music.sync(a)
        self.assertEqual(cuts[-3:],[945,1051,1203])
        self.assertGreaterEqual(min(np.diff(cuts)),9)
        self.assertLessEqual(max(abs(np.subtract(cuts,sb.CUTS))),5)
        self.assertEqual(music.sync(np.zeros_like(a)),sb.CUTS)
        with self.assertRaises(ValueError):
            music.save(self.base/"silent.wav",np.zeros_like(a))
        file=self.base/"test.wav"
        music.save(file,a)
        wav,_,_,snapped=music.prepare(self.base,file,snap=True)
        self.assertEqual(wav,self.base/"track.wav")
        self.assertTrue(wav.is_file())
        self.assertEqual(snapped[-3:],[945,1051,1203])
        self.assertTrue(np.allclose(music.local_track(file,0),a,atol=.0001))
        with self.assertRaises(ValueError):
            music.local_track(file,2)

if __name__=="__main__":
    unittest.main()
