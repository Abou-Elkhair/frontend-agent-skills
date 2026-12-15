import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT/'skills'
spec = importlib.util.spec_from_file_location('handoff',SKILLS/'fullstack-engineer/scripts/inspect_ux.py')
ux = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ux)


class Portable(unittest.TestCase):
    def test_docs(self):
        dirs = sorted(SKILLS.glob('*/SKILL.md'))
        self.assertEqual(len(dirs),9)
        readme = (ROOT/'README.md').read_text()
        for doc in dirs:
            name = doc.parent.name
            self.assertIn('name: '+name+'\n',doc.read_text())
            self.assertIn('skills/'+name+'/SKILL.md',readme)
            self.assertIn('$'+name,(doc.parent/'agents/openai.yaml').read_text())

    def test_links(self):
        for f in ROOT.rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)',f.read_text()):
                if target.startswith(('https://','#')):
                    continue
                path = (f.parent/target).resolve()
                self.assertTrue(path.is_file(),target)
                if f.is_relative_to(SKILLS):
                    self.assertTrue(path.is_relative_to(SKILLS/f.relative_to(SKILLS).parts[0]))

    def test_claude_link_in_temp_home(self):
        cmd = re.search(r'```sh\n(mkdir.*?)\n```',(ROOT/'README.md').read_text(),re.S)[1]
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'.claude/skills'
            saved = dest/'frontend-engineering'
            saved.mkdir(parents=True)
            for _ in range(2):
                subprocess.run(['sh','-ec',cmd],env=dict(os.environ,HOME=tmp),cwd=ROOT,check=True)
            self.assertFalse(saved.is_symlink())
            self.assertEqual(len(list(dest.iterdir())),9)
            self.assertTrue((dest/'fullstack-engineer').samefile(SKILLS/'fullstack-engineer'))


class Handoff(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.files = []
        for i,name in enumerate(ux.ORDER):
            folder = self.root/name
            folder.mkdir()
            (folder/'draft.md').write_text('Fixture')
            f = folder/'handoff.json'
            f.write_text(json.dumps(dict(stage=name,status='approved',approval='test',revision=1,
                upstream={ux.ORDER[i-1]:1} if i else {},inputs=[],artifacts=['draft.md'],open=[],
                records=[dict(id=str(i),parents=[str(i-1)] if i else [])])))
            self.files.append(f)

    def change(self,i,**edits):
        f=self.files[i]
        f.write_text(json.dumps(dict(json.loads(f.read_text()),**edits)))

    def test_valid_readonly(self):
        before = [p.read_bytes() for p in self.files]
        self.assertEqual(ux.inspect(self.root)['warnings'],[])
        self.assertEqual(before,[p.read_bytes() for p in self.files])

    def test_stale(self):
        self.change(1,revision=2)
        self.assertIn('structure: missing or stale dependency',ux.inspect(self.root)['warnings'])

    def test_draft(self):
        self.change(2,status='draft',open=['Unresolved'])
        self.assertEqual(len(ux.inspect(self.root)['warnings']),2)

    def test_missing(self):
        self.change(3,artifacts=['absent.html','../strategy/draft.md'])
        self.assertEqual(len(ux.inspect(self.root)['warnings']),2)

    def test_duplicate(self):
        self.change(4,records=[dict(id='0',parents=[])])
        with self.assertRaises(ValueError):
            ux.inspect(self.root)

    def test_orphan(self):
        self.change(4,records=[dict(id='4',parents=['missing'])])
        self.assertIn('surface: unknown parent for 4',ux.inspect(self.root)['warnings'])


class GitPractice(unittest.TestCase):
    def test_local_remote(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(folder,*args,ok=True):
                p = subprocess.run(['git',*args],cwd=folder,env=dict(os.environ,HOME=tmp,
                    GIT_CONFIG_NOSYSTEM='1',GIT_AUTHOR_NAME='Test',GIT_COMMITTER_NAME='Test',
                    GIT_AUTHOR_EMAIL='test@example.org',GIT_COMMITTER_EMAIL='test@example.org'),
                    text=True,capture_output=True)
                self.assertEqual(p.returncode==0,ok,p.stderr)
                return p.stdout.strip()
            git(root,'init','--bare','-b','main','remote')
            git(root,'clone','remote','first')
            a,b=root/'first',root/'second'
            def commit(folder,name):
                (folder/name).write_text(name)
                git(folder,'add','--',name)
                git(folder,'diff','--cached','--check')
                git(folder,'commit','-m','feat: add '+name)
            commit(a,'initial')
            git(a,'push','-u','origin','main')
            git(root,'clone','remote','second')
            commit(b,'other')
            git(b,'push','origin','main')
            git(a,'fetch','origin')
            git(a,'pull','--ff-only','origin','main')
            self.assertTrue((a/'other').exists())
            git(a,'switch','-c','feature/gallery')
            (a/'keep').write_text('local')
            commit(a,'gallery')
            git(a,'push','-u','origin','feature/gallery')
            self.assertEqual(git(a,'rev-parse','HEAD'),git(a,'ls-remote','origin','refs/heads/feature/gallery').split()[0])
            self.assertEqual(git(a,'status','--porcelain'),'?? keep')
            git(a,'switch','main')
            commit(a,'mine')
            commit(b,'theirs')
            git(b,'push','origin','main')
            sha=git(a,'rev-parse','HEAD')
            git(a,'pull','--ff-only','origin','main',ok=False)
            self.assertEqual(sha,git(a,'rev-parse','HEAD'))
