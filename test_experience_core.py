import unittest
import experience_core as c
class Tests(unittest.TestCase):
    def test_integrity(self):self.assertEqual(c.verify()["status"],"PASS")
    def test_summary(self):
        s=c.stats();self.assertGreater(s["records"],1000);self.assertGreater(s["local_workflows"],200);self.assertEqual(len(s["versions"]),5)
    def test_reference_only(self):
        for x in c.load():
            if x["kind"]=="external-reference":self.assertNotIn("steps",x);self.assertNotIn("description",x)
    def test_unknown(self):self.assertEqual(c.search("zzqxnonexistentzz"),[])
    def test_bad_limit(self):
        for n in (0,31):
            with self.assertRaises(ValueError):c.search("CAD",n)
    def test_bad_group(self):
        with self.assertRaises(ValueError):c.search("CAD",group="zzinvalid")
    def test_bad_version(self):
        with self.assertRaises(ValueError):c.search("CAD",version=6)
    def test_design(self):
        for q,g in (("AutoCAD DWG layer","autocad"),("Blender UV PBR texture","blender-shading"),("SolidWorks assembly mates","solidworks"),("KiCad PCB schematic","eda")):
            with self.subTest(group=g):
                r=c.search(q,group=g);self.assertTrue(r);self.assertTrue(all(x["group"]==g for x in r))
    def test_vietnamese(self):self.assertTrue(c.search("luyện kim bột",group="materials"))
    def test_filter_version(self):
        r=c.search("Blender",version=5);self.assertTrue(r);self.assertTrue(all(x["version"]==5 for x in r))
    def test_exact_local(self):self.assertEqual(c.search("v5-local-d5-autocad-autolisp-automation",limit=1)[0]["id"],"v5-local-d5-autocad-autolisp-automation")
    def test_prompt_review(self):self.assertIn("REFERENCE ONLY",c.prompt("design")["mode"])
if __name__=="__main__":unittest.main(verbosity=2)
