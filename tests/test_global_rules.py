import sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from install_global_rules import merge,install,START,END
class GlobalRulesTests(unittest.TestCase):
 def test_preserves_existing(self):
  text='Existing CodeGraph rules\n';new=merge(text,'Game rules');self.assertTrue(new.startswith(text));self.assertIn('Game rules',new)
 def test_idempotent(self):
  text=merge('Existing\n','Game rules');self.assertEqual(merge(text,'Game rules'),text)
 def test_replaces_only_block(self):
  text='before\n'+START+'\nold\n'+END+'\nafter';new=merge(text,'new');self.assertTrue(new.startswith('before\n'));self.assertTrue(new.endswith('\nafter'));self.assertNotIn('old',new)
 def test_invalid_markers(self):
  for text in [START,END,END+START,START+END+START+END]:
   with self.assertRaises(ValueError):merge(text,'rules')
 def test_dry_run(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'AGENTS.md';r=install(p,'rules');self.assertEqual(r['status'],'would-update');self.assertFalse(p.exists())
 def test_apply_backup_verify(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'AGENTS.md';p.write_text('existing');r=install(p,'rules',True);self.assertEqual(Path(r['backup']).read_text(),'existing');self.assertIn('existing',p.read_text());self.assertEqual(install(p,'rules',True)['status'],'unchanged')
 def test_symlink_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'real';p.write_text('existing');link=Path(d)/'link';link.symlink_to(p)
   with self.assertRaises(ValueError):install(link,'rules',True)
if __name__=='__main__':unittest.main()
