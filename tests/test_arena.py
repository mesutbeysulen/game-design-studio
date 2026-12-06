import copy,json,subprocess,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import arena,gds
R=Path(__file__).resolve().parents[1]; F=R/'examples/arena-toolkit'
class ArenaTests(unittest.TestCase):
 def setUp(self):self.s=arena.load(F/'combat.json')
 def test_valid(self):self.assertEqual(arena.validate(self.s)['status'],'passed')
 def test_bounds(self):
  self.s['moves'][0]['hitboxes'][0]['end']=9;self.assertEqual(arena.validate(self.s)['status'],'failed')
 def test_boolean_version(self):
  self.s['schema_version']=True
  with self.assertRaises(ValueError):arena.validate(self.s)
 def test_bounded_history(self):
  self.s['network']['history_ticks']=13
  r=arena.rollback_fixture(self.s,12);self.assertEqual(r['confirmed_tick_checks'],80);self.assertLessEqual(r['peak_history_states'],13);self.assertFalse(r['divergent_ticks'])
 def test_empty_active(self):
  self.s['moves'][0]['active']=0
  with self.assertRaises(ValueError):arena.validate(self.s)
 def test_duplicate(self):
  self.s['moves'][1]['id']='jab';self.assertTrue(arena.validate(self.s)['errors'])
 def test_unknown_move(self):
  self.s['characters'][0]['moves']=['nope'];self.assertTrue(arena.validate(self.s)['errors'])
 def test_cancel(self):
  self.s['moves'][0]['cancels']=[{'start':20,'end':21,'target':'unknown','condition':'hit'}];self.assertEqual(len(arena.validate(self.s)['errors']),2)
 def test_history(self):
  self.s['network']['history_ticks']=12;self.assertTrue(arena.validate(self.s)['errors'])
 def test_frames(self):
  m=arena.frames(self.s)['moves'][0];self.assertEqual((m['first_active_tick'],m['last_active_tick'],m['actionable_tick']),(5,7,20))
 def test_delay(self):
  for d in [0,1,6,12]:self.assertEqual(arena.rollback_fixture(self.s,d)['status'],'passed')
 def test_delay_overflow(self):
  with self.assertRaises(ValueError):arena.rollback_fixture(self.s,13)
 def test_step_pure(self):
  s=arena.initial();before=copy.deepcopy(s);arena.step(s,[{'move':1,'attack':True}]*2,[self.s['moves'][0]]*2);self.assertEqual(s,before)
 def test_trade(self):
  s=arena.initial();s['players'][0]['x']=0;s['players'][1]['x']=0
  result=arena.step(s,[{'move':0,'attack':True}]*2,[self.s['moves'][0]]*2)
  self.assertEqual([p['hp'] for p in result['players']],[92,92]);self.assertEqual(len(result['events']),2)
 def test_bots_reproducible(self):
  a=arena.bots(self.s,20,9);self.assertEqual(a,arena.bots(self.s,20,9));self.assertEqual(sum(a['wins'])+a['draws'],20);self.assertTrue(a['fixture'])
 def test_bot_invalid_count(self):
  with self.assertRaises(ValueError):arena.bots(self.s,3,7)
 def test_wilson(self):
  lo,hi=arena.wilson(5,10);self.assertLess(lo,.5);self.assertGreater(hi,.5)
 def test_replay(self):
  a=arena.load(F/'trace-a.json');b=copy.deepcopy(a);b['frames'][1]['events']=['hit'];self.assertEqual(arena.replay(a,b)['first_divergent_tick'],1)
 def test_replay_metadata(self):
  a=arena.load(F/'trace-a.json');b=copy.deepcopy(a);b['seed']=8
  with self.assertRaises(ValueError):arena.replay(a,b)
 def test_replay_gap(self):
  a=arena.load(F/'trace-a.json');a['frames'][1]['tick']=7
  with self.assertRaises(ValueError):arena.replay(a,a)
 def test_telemetry(self):
  d=arena.load(F/'telemetry.json');d['samples'][0]['sim_ms']=99;self.assertEqual(arena.telemetry(d)['status'],'failed')
 def test_nan(self):
  d=arena.load(F/'telemetry.json');d['samples'][0]['sim_ms']=float('nan')
  with self.assertRaises(ValueError):arena.telemetry(d)
 def test_review_unassessed(self):
  r=arena.rubric(arena.load(F/'review-template.json'),F);self.assertIsNone(r['score']);self.assertFalse(r['release_ready'])
 def test_review_missing_domain(self):
  d=arena.load(F/'review-template.json');d['criteria'].pop()
  with self.assertRaises(ValueError):arena.rubric(d,F)
 def test_review_evidence(self):
  d=arena.load(F/'review-template.json');c=d['criteria'][0];c.update(status='assessed',score=100,evidence=['../../README.md'])
  with self.assertRaises(ValueError):arena.rubric(d,F)
 def test_review_threshold_and_critical(self):
  d=arena.load(F/'review-template.json')
  for c in d['criteria']:c.update(status='assessed',score=100,evidence=['README.md'])
  self.assertTrue(arena.rubric(d,F)['release_ready'])
  c=next(c for c in d['criteria'] if c['id']=='authority');c.update(critical=False,score=99)
  self.assertFalse(arena.rubric(d,F)['release_ready'])
 def test_route_specialty(self):
  self.assertIn('multiplayer-netcode',gds.route(R/'examples/fighter','fix rollback desync')['skills'])
  self.assertIn('competitive-balance',gds.route(R/'examples/fighter','bot simulation matchup balance')['skills'])
 def test_cli_invalid(self):
  p=subprocess.run([sys.executable,str(R/'scripts/arena.py'),'validate',str(F/'telemetry.json')],capture_output=True,text=True)
  self.assertEqual(p.returncode,2);self.assertEqual(json.loads(p.stdout)['status'],'invalid')
if __name__=='__main__':unittest.main()
