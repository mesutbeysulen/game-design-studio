import copy,json,sys,tempfile,unittest,hashlib,subprocess
from html.parser import HTMLParser
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import gds
import quality_report as qr
class ReportTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);gds.initialize(self.root)
  (self.root/'proof.txt').write_text('synthetic test evidence')
  self.e={'build':'v2','device':'fixture-device','project_id':'test','scenario':'one','protocol_id':'rubric-1','is_example':True,'recommendations':[], 'categories':[]}
  for key in gds.CATEGORIES:
   self.e['categories'].append({'category':key,'status':'assessed','reason':'test','criteria':[{'name':'criterion','kind':'subjective','rating':3,'weight':1,'observation':'synthetic observation','evidence':[{'path':'proof.txt','sha256':gds.digest(self.root/'proof.txt')}]}]})
 def tearDown(self):self.tmp.cleanup()
 def audit(self,data=None):
  p=self.root/'input.json';gds.write(p,data or self.e);return gds.audit(self.root,p)
 def test_full_score(self):
  s=qr.summarize(self.audit(),'balanced');self.assertEqual(s['overall_score'],75);self.assertEqual(s['weighted_coverage'],100)
 def test_incomplete_total_hidden(self):
  self.e['categories'].pop();s=qr.summarize(self.audit(),'balanced');self.assertIsNone(s['overall_score']);self.assertEqual(s['assessed_score'],75);self.assertEqual(s['weighted_coverage'],90)
 def test_no_evidence_not_zero(self):
  self.e['categories']=[];s=qr.summarize(self.audit(),'balanced');self.assertIsNone(s['overall_score']);self.assertIsNone(s['assessed_score']);self.assertEqual(s['weighted_coverage'],0)
 def test_all_na(self):
  for c in self.e['categories']:c.update(status='not-applicable',reason='not used',criteria=[])
  s=qr.summarize(self.audit(),'balanced');self.assertIsNone(s['overall_score']);self.assertIsNone(s['weighted_coverage'])
 def test_na_excluded(self):
  self.e['categories'][0].update(status='not-applicable',reason='not used',criteria=[])
  s=qr.summarize(self.audit(),'balanced');self.assertEqual(s['applicable'],9);self.assertEqual(s['overall_score'],75)
 def test_genre_weighting(self):
  self.e['categories'][4]['criteria'][0]['rating']=4
  r=self.audit();self.assertGreater(qr.summarize(r,'mobile-puzzle')['overall_score'],qr.summarize(r,'platform-fighter')['overall_score'])
 def test_presets(self):
  for weights in qr.PROFILES.values():self.assertEqual(len(weights),10);self.assertEqual(sum(weights),100);self.assertGreater(min(weights),0)
 def test_ambiguous_genre_balanced(self):self.assertEqual(qr.resolve_profile(['puzzle','platform-fighter'])[0],'balanced')
 def test_auto_fighter(self):self.assertEqual(qr.resolve_profile(['platform-fighter'])[0],'platform-fighter')
 def test_invalid_profile(self):
  with self.assertRaises(ValueError):qr.resolve_profile([],'invented')
 def test_matching_comparison(self):
  r=self.audit();old=copy.deepcopy(r);old['build']='v1'
  for c in old['categories']:c['score']=50
  x=qr.comparison(r,old,qr.summarize(r,'balanced'));self.assertEqual(x['overall_delta'],25)
 def test_device_change_blocks(self):
  r=self.audit();old=copy.deepcopy(r);old['device']='other';self.assertFalse(qr.comparison(r,old,qr.summarize(r,'balanced'))['compatible'])
 def test_missing_protocol_blocks(self):
  r=self.audit();old=copy.deepcopy(r);del old['protocol_id'];self.assertFalse(qr.comparison(r,old,qr.summarize(r,'balanced'))['compatible'])
 def test_changed_criterion_no_delta(self):
  r=self.audit();old=copy.deepcopy(r);old['categories'][0]['criteria'][0]['weight']=2
  x=qr.comparison(r,old,qr.summarize(r,'balanced'));self.assertNotIn('art-direction',x['deltas']);self.assertIsNone(x['overall_delta'])
 def test_missing_category_no_delta(self):
  r=self.audit();old=copy.deepcopy(r);old['categories'][0].update(status='unassessed',score=None,criteria=[])
  x=qr.comparison(r,old,qr.summarize(r,'balanced'));self.assertIsNone(x['overall_delta'])
 def test_example_real_mismatch(self):
  r=self.audit();old=copy.deepcopy(r);old['is_example']=False;self.assertFalse(qr.comparison(r,old,qr.summarize(r,'balanced'))['compatible'])
 def recommendation(self,**extra):return {'issue':'Low VFX score','impact':5,'effort':2,'risk':1,'action':'inspect','evidence':'test',**extra}
 def test_low_score_no_p0(self):self.assertEqual(qr.priority(self.recommendation()),'P1')
 def test_p0_requires_reason(self):
  with self.assertRaises(ValueError):qr.priority(self.recommendation(release_blocker=True,severity='critical'))
 def test_p0_requires_critical(self):
  with self.assertRaises(ValueError):qr.priority(self.recommendation(release_blocker=True,severity='minor',blocker_reason='bad'))
 def test_explicit_p0(self):self.assertEqual(qr.priority(self.recommendation(release_blocker=True,severity='critical',blocker_reason='Game cannot start')),'P0')
 def test_blocker_sorted_first(self):
  self.e['recommendations']=[self.recommendation(),self.recommendation(release_blocker=True,severity='critical',blocker_reason='Crash',impact=1,effort=5)]
  self.assertTrue(self.audit()['recommendations'][0]['release_blocker'])
 def test_html_escapes_input(self):
  self.e['build']='<script>alert(1)</script>';r=self.audit();s=qr.summarize(r,'balanced');page=qr.render(r,s,qr.comparison(r,None,s))
  self.assertNotIn('<script>',page);self.assertIn('&lt;script&gt;',page);self.assertIn('lang="tr"',page);self.assertIn('ÖRNEK RAPOR',page);self.assertIn('Öznel değerlendirme',page)
 def test_save_no_overwrite(self):
  r=self.audit();p=self.root/'report.html';qr.save(r,self.root,output=p)
  with self.assertRaises(ValueError):qr.save(r,self.root,output=p)
 def test_auto_report_and_snapshot(self):
  r=qr.save(self.audit(),self.root);p=Path(r['html_report']);self.assertTrue(p.is_file());self.assertTrue(p.with_suffix('.json').is_file());self.assertIn('.game-design/reports',str(p))
 def test_cache_key_survives_report_only_upgrade(self):
  spec={'provider':'demo','model_version':'1','prompt':'same','negative_constraints':[],'references':['proof.txt'],'identity_revision':'1','seed':1,'settings':{},'tool_version':'1'}
  path=self.root/'spec.json';gds.write(path,spec)
  old_key=hashlib.sha256(json.dumps({'version':'0.1.0','spec':spec,'references':{'proof.txt':gds.digest(self.root/'proof.txt')}},sort_keys=True).encode()).hexdigest()
  self.assertEqual(gds.cache(self.root,path,'check')['key'],old_key)
 def test_html_structure_and_no_remote_assets(self):
  class Parser(HTMLParser):
   def __init__(self):super().__init__();self.meters=[];self.details=0;self.remote=[]
   def handle_starttag(self,tag,attrs):
    d=dict(attrs)
    if tag=='meter':self.meters.append(float(d['value']))
    if tag=='details':self.details+=1
    for k in ('src','href'):
     if k in d:self.remote.append(d[k])
  r=self.audit();s=qr.summarize(r,'balanced');p=Parser();p.feed(qr.render(r,s,qr.comparison(r,None,s)));self.assertEqual(len(p.meters),10);self.assertEqual(p.details,10);self.assertFalse(p.remote)
 def test_cli_automatically_generates_html(self):
  self.audit();run=subprocess.run([sys.executable,str(gds.ROOT/'scripts/gds.py'),'audit',str(self.root),str(self.root/'input.json')],capture_output=True,text=True)
  self.assertEqual(run.returncode,0,run.stderr);result=json.loads(run.stdout);self.assertTrue(Path(result['html_report']).is_file());self.assertEqual(result['quality_summary']['overall_score'],75)
 def test_stale_baseline_rejected(self):
  self.audit();(self.root/'proof.txt').write_text('changed')
  with self.assertRaises(ValueError):gds.audit(self.root,self.root/'input.json')
if __name__=='__main__':unittest.main()
