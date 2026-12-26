import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]/'skills/guided-learning/scripts'
sys.path.insert(0, str(SCRIPTS))
import study


def item(i, first='right', result='right', help=False, parent='', prompt=''):
    return dict(id=str(i), topic='比例', prompt=prompt or f'{i} packs of two', answer='x',
                first=first, result=result, helped=help, hints=int(help),
                variant_of=parent, reason='', solution='')


def session(*items, mode='practice', done=True):
    return dict(title='Ratios',mode=mode,pace='daily',submitted=done,next='Find the unit rate',items=list(items))


class StudyTests(unittest.TestCase):
    def setUp(self):
        self.db = study.empty()
        self.db['sessions']['set'] = session(
            item(1), item(2,'wrong','right',True), item(3,'wrong','wrong'),
            item(4,'untried','disputed'), mode='exam')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name)/'test.json'

    def cli(self,*args,data=None,fail=False):
        res = subprocess.run([sys.executable,str(SCRIPTS/'study.py'),*args,'--db',str(self.path)],
                             capture_output=True,input=json.dumps(data).encode())
        self.assertEqual(res.returncode!=0,fail,res.stderr)
        if not fail:
            return json.loads(res.stdout)

    def test_scores_and_rewards(self):
        self.db['sessions']['lesson']=session(item(1),mode='learn')
        o=study.overview(self.db)
        self.assertEqual(study.scores(o['rows']),dict(total=3,independent=1,final=2))
        self.assertEqual(o['xp'],25)
        self.assertEqual(o['rows'][3]['review'],'')
        self.assertEqual(study.overview(self.db),o)

    def test_variants(self):
        items=[]
        self.db['sessions']['retry']=session()
        self.db['sessions']['retry']['items']=items
        def add(expected,**kw):
            items.append(item(10+len(items),parent='set/2',**kw))
            o=study.overview(self.db)
            self.assertEqual(o['rows'][1]['streak'],expected)
            self.assertEqual(o['rows'][1]['review'],'archived' if expected==2 else 'active')
            self.assertEqual(o['rows'][1]['status'],'assisted')
        add(0,prompt='2 packs of two')
        add(1)
        add(1,prompt='11 packs of two')
        add(0,help=True)
        add(1)
        add(2)
        add(0,first='wrong',result='wrong')

    def test_exam_submission(self):
        test=session(item(1,'pending','pending',True),mode='exam',done=False)
        self.cli('save','trial',data=test)
        self.assertEqual(self.cli('summary')['rows'],[])
        self.assertNotIn('review',self.cli('quick','trial'))
        self.cli('report','trial','--out',str(self.path.with_suffix('.html')),fail=True)
        test['items'][0]['solution']='premature'
        self.cli('save','trial',data=test,fail=True)
        graded=session(item(1,'untried','right',True),mode='exam')
        self.cli('save','trial',data=graded)
        self.cli('save','trial',data=graded)
        self.assertEqual(self.cli('summary')['scores'],dict(total=1,independent=0,final=1))
        self.cli('save','trial',data=test,fail=True)

    def test_transfer(self):
        self.cli('restore',data=self.db)
        self.cli('mark','set/2',data='star')
        self.assertTrue(self.cli('summary')['rows'][1]['starred'])
        self.cli('mark','set/2',data='remove')
        self.assertEqual(self.cli('summary')['rows'][1]['review'],'removed')
        self.cli('mark','set/2',data='clear')
        self.assertEqual(self.cli('quick','set')['review'],['比例'])
        out=self.path.with_name('export.json')
        self.cli('export','--out',str(out))
        self.cli('restore','--input',str(out),fail=True)
        self.path=self.path.with_name('restored.json')
        self.cli('restore','--input',str(out))
        self.assertEqual(self.cli('inspect','set'),self.db['sessions']['set'])

    def test_report(self):
        q=self.db['sessions']['set']['items'][0]
        q['prompt']='</script><script>alert(1)</script>'
        self.cli('restore',data=self.db)
        out=self.path.with_suffix('.html')
        self.cli('report','set','--out',str(out),'--lang','zh')
        html=out.read_text(encoding='utf8')
        self.assertNotIn(q['prompt'],html)
        self.assertIn(r'\u003c/script>',html)
        self.assertNotIn('/*DATA*/null',html)
        self.cli('report','set','--out',str(out),fail=True)

    def test_reject_invalid(self):
        self.db['sessions']['set']['items'][0]['variant_of']='unavailable'
        self.cli('restore',data=self.db,fail=True)
        self.assertFalse(self.path.exists())
