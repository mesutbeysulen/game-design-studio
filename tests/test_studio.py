import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import gds
import raster
import assets
import check_package

class StudioTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        (self.root/'project.godot').write_text('config_version=5\n')
        gds.initialize(self.root)
    def tearDown(self):self.temp.cleanup()
    def profile(self,**kw):
        p=gds.read(self.root/'.game-design/project.json');p.update(kw);gds.write(self.root/'.game-design/project.json',p)
    def png(self,name='art/runtime/a.png',color=(10,40,80,180)):
        p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);raster.save_png(p,4,4,bytes(color)*16);return p
    def registered(self):
        p=self.png();s=self.root/'art/source/a.txt';s.parent.mkdir(parents=True);s.write_text('authored fixture source')
        a={'id':'a','source':'art/source/a.txt','runtime':'art/runtime/a.png','sha256':gds.digest(p),'size':[4,4],'pivot':[0.5,1.0],'requires_alpha':True,'license':'MIT fixture','provenance':'synthetic unit fixture','dependencies':[]}
        gds.write(self.root/'.game-design/assets.json',{'schema_version':1,'assets':[a]});return a
    def spec(self):
        (self.root/'ref.txt').write_text('approved reference')
        p=self.root/'spec.json';gds.write(p,{'provider':'test','model_version':'1','prompt':'same hero','negative_constraints':['no identity change'],'references':['ref.txt'],'identity_revision':'1','seed':42,'settings':{'size':64},'tool_version':'1'});return p
    def test_package(self):self.assertEqual(check_package.check()['errors'],[])
    def test_init_non_destructive(self):
        f=self.root/'.game-design/art-direction-bible.md';f.write_text('canonical');gds.initialize(self.root);self.assertEqual(f.read_text(),'canonical')
    def test_detect_godot(self):self.assertEqual(gds.inspect(self.root)['engine_candidates'],['godot'])
    def test_detect_unity(self):
        p=self.root/'ProjectSettings';p.mkdir();(p/'ProjectVersion.txt').write_text('6000');self.assertEqual(gds.inspect(self.root)['engine_candidates'],['godot','unity'])
    def test_detect_web_and_ignore_deps(self):
        (self.root/'package.json').write_text('{"dependencies":{"phaser":"3"}}');n=self.root/'node_modules';n.mkdir();(n/'fake.uproject').write_text('{}');self.assertEqual(gds.inspect(self.root)['engine_candidates'],['godot','phaser'])
    def test_missing_project(self):
        with self.assertRaises(ValueError):gds.inspect(self.root/'missing')
    def test_no_symlink_traversal(self):
        (self.root/'linked').symlink_to(Path('/tmp'),target_is_directory=True);names,_=gds.files(self.root);self.assertFalse(any(x.startswith('linked/') for x in names))
    def test_scan_limit(self):
        for i in range(10):(self.root/f'a{i}').write_text('x')
        names,truncated=gds.files(self.root,3);self.assertEqual(len(names),3);self.assertTrue(truncated)
    def test_fighter_route(self):
        self.profile(multiplayer='server-authoritative');r=gds.route(self.root,'fix attack animation jitter');self.assertIn('multiplayer-animation',r['skills']);self.assertNotIn('game-ui-ux',r['skills'])
    def test_puzzle_route(self):
        self.profile(genres=['casual-mobile-puzzle'],multiplayer='none');self.assertEqual(gds.route(self.root,'fix UI menu layout')['skills'],['game-ui-ux'])
    def test_arcade_route(self):self.assertEqual(gds.route(self.root,'create sprite atlas')['skills'],['sprite-generation','asset-pipeline'])
    def test_unknown_task(self):self.assertEqual(gds.route(self.root,'help')['skills'],['game-director'])
    def test_bounded_route(self):
        r=gds.route(self.root,'audit character animation ui vfx audio performance');self.assertLessEqual(len(r['skills']),3);self.assertTrue(r['deferred_skills'])
    def test_identity_unapproved(self):
        with self.assertRaises(ValueError):gds.identity(self.root,True)
    def test_identity_drift(self):
        f=self.root/'canonical.md';f.write_text('blue');self.profile(identity_status='approved',identity_files=['canonical.md']);gds.identity(self.root,True);self.assertEqual(gds.identity(self.root)['status'],'unchanged');f.write_text('red');self.assertEqual(gds.identity(self.root)['status'],'drift')
    def test_lock_no_overwrite(self):
        (self.root/'ref').write_text('x');self.profile(identity_status='approved',identity_files=['ref']);gds.identity(self.root,True)
        with self.assertRaises(FileExistsError):gds.identity(self.root,True)
    def test_path_escape(self):
        for path in ['../secret','/tmp/secret']:
            with self.assertRaises(ValueError):gds.contained(self.root,path)
    def test_symlink_escape(self):
        (self.root/'escape').symlink_to('/tmp',target_is_directory=True)
        with self.assertRaises(ValueError):gds.contained(self.root,'escape/secret')
    def test_registry_valid(self):self.registered();self.assertEqual(gds.validate_assets(self.root)['status'],'static-pass')
    def test_empty_registry_unassessed(self):self.assertEqual(gds.validate_assets(self.root)['status'],'unassessed')
    def test_pixel_comparison(self):
        a=self.png();b=self.png('b.png',color=(1,2,3,180));self.assertEqual(assets.compare(a,a)['changed_pixels'],0);self.assertEqual(assets.compare(a,b)['changed_pixels'],16)
    def test_transitive_dependents(self):
        a=self.registered();b=copy.deepcopy(a);b.update(id='b',dependencies=['a']);c=copy.deepcopy(a);c.update(id='c',dependencies=['b']);gds.write(self.root/'.game-design/assets.json',{'schema_version':1,'assets':[a,b,c]});gds.changes(self.root,True)
        (self.root/'art/source/a.txt').write_text('new source');self.assertEqual(gds.changes(self.root)['affected'],['a','b','c'])
    def test_registry_hash_stale(self):
        self.registered();self.png(color=(1,2,3,4));self.assertEqual(gds.validate_assets(self.root)['status'],'failed')
    def test_registry_opaque(self):
        a=self.registered();p=self.png(color=(1,2,3,255));a['sha256']=gds.digest(p);gds.write(self.root/'.game-design/assets.json',{'schema_version':1,'assets':[a]});self.assertIn('fully opaque',gds.validate_assets(self.root)['errors'][0])
    def test_bad_pivot(self):
        a=self.registered();a['pivot']=[2,0];gds.write(self.root/'.game-design/assets.json',{'schema_version':1,'assets':[a]})
        with self.assertRaises(ValueError):gds.validate_assets(self.root)
    def test_missing_dependency(self):
        a=self.registered();a['dependencies']=['absent'];gds.write(self.root/'.game-design/assets.json',{'schema_version':1,'assets':[a]});self.assertTrue(gds.validate_assets(self.root)['errors'])
    def test_changes(self):
        self.registered();self.assertEqual(gds.changes(self.root,True)['affected'],['a']);self.assertEqual(gds.changes(self.root)['affected'],[]);(self.root/'art/source/a.txt').write_text('changed');self.assertEqual(gds.changes(self.root)['affected'],['a'])
    def test_cache_reservation_and_reuse(self):
        spec=self.spec();self.assertEqual(gds.cache(self.root,spec,'reserve')['state'],'reserved');self.assertEqual(gds.cache(self.root,spec,'reserve')['state'],'pending');self.png();gds.cache(self.root,spec,'commit','art/runtime/a.png');self.assertEqual(gds.cache(self.root,spec,'check')['state'],'complete')
    def test_cache_reference_invalidation(self):
        spec=self.spec();a=gds.cache(self.root,spec,'reserve');(self.root/'ref.txt').write_text('new');b=gds.cache(self.root,spec,'check');self.assertNotEqual(a['key'],b['key']);self.assertEqual(b['state'],'absent')
    def test_cache_stale(self):
        spec=self.spec();gds.cache(self.root,spec,'reserve');p=self.png();gds.cache(self.root,spec,'commit','art/runtime/a.png');p.unlink();self.assertEqual(gds.cache(self.root,spec,'check')['state'],'stale')
    def test_png_roundtrip(self):
        p=self.png();w,h,buf=raster.load_png(p);self.assertEqual((w,h),(4,4));self.assertEqual(buf,bytes((10,40,80,180))*16)
    def test_png_corrupt(self):
        p=self.png();b=bytearray(p.read_bytes());b[-8]^=1;p.write_bytes(b)
        with self.assertRaises(ValueError):raster.load_png(p)
    def test_png_bad_signature(self):
        p=self.root/'bad.png';p.write_bytes(b'not an image')
        with self.assertRaises(ValueError):raster.load_png(p)
    def test_atlas_roundtrip(self):
        a=self.png();b=self.png('art/runtime/b.png');meta=assets.atlas([a,b],self.root/'atlas.png',2,1,10);self.assertEqual(meta['size'],[12,6]);self.assertEqual(meta['frames'][1]['rect'],[7,1,4,4]);self.assertEqual(raster.load_png(self.root/'atlas.png')[:2],(12,6))
    def test_atlas_rejects_misaligned(self):
        a=self.png();b=self.root/'b.png';raster.save_png(b,2,2,bytes((0,0,0,255))*4)
        with self.assertRaises(ValueError):assets.atlas([a,b],self.root/'out.png')
    def test_atlas_no_overwrite(self):
        a=self.png();assets.atlas([a],self.root/'out.png')
        with self.assertRaises(ValueError):assets.atlas([a],self.root/'out.png')
    def test_preview(self):
        a=self.png();out=self.root/'preview.html';assets.preview([a],out);self.assertIn('data:image/png;base64',out.read_text());self.assertIn('not gameplay evidence',out.read_text())
    def audit_input(self):
        p=self.root/'capture.txt';p.write_text('fixture evidence')
        e={'build':'test','device':'fixture','categories':[{'category':'animation-quality','status':'assessed','reason':'test only','criteria':[{'name':'continuity','kind':'subjective','rating':3,'weight':1,'observation':'synthetic test observation','evidence':[{'path':'capture.txt','sha256':gds.digest(p)}]}]}],'recommendations':[]}
        f=self.root/'evidence.json';gds.write(f,e);return f
    def test_audit_score_and_missing(self):
        r=gds.audit(self.root,self.audit_input());self.assertEqual(r['categories'][0]['score'],75);self.assertEqual(r['status'],'incomplete');self.assertFalse(r['release_ready'])
    def test_audit_stale(self):
        f=self.audit_input();(self.root/'capture.txt').write_text('changed')
        with self.assertRaises(ValueError):gds.audit(self.root,f)
    def test_audit_na_reason(self):
        f=self.audit_input();e=gds.read(f);e['categories'][0].update(status='not-applicable',reason='');gds.write(f,e)
        with self.assertRaises(ValueError):gds.audit(self.root,f)
    def test_reject_nan(self):
        with self.assertRaises(ValueError):gds.schema_check(float('nan'),{'type':'number'})
    def test_reject_unknown_schema_keyword(self):
        with self.assertRaises(ValueError):gds.schema_check(1,{'oneOf':[]})
    def test_reject_bool_integer(self):
        with self.assertRaises(ValueError):gds.schema_check(True,{'type':'integer'})
    def test_fixture_routes(self):
        base=Path(__file__).resolve().parents[1]/'examples'
        self.assertIn('multiplayer-animation',gds.route(base/'fighter','attack animation')['skills'])
        self.assertEqual(gds.route(base/'puzzle','UI layout')['skills'],['game-ui-ux'])
        self.assertIn('level-design',gds.route(base/'arcade','level difficulty')['skills'])
        self.assertEqual(gds.inspect(base/'unity-detection')['engine_candidates'],['unity'])

if __name__=='__main__':unittest.main()
