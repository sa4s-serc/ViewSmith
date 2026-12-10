"""Tests of the inventory cleaning (viewsmith/prepare/inventory_clean.py). Run: python -m unittest discover tests"""
import os
import tempfile
import unittest

from viewsmith.indexing.fact_extractor import norm
from viewsmith.indexing.fact_inventory import clean


def el(key, names, *files, kind='component'):
    return {'key': key, 'names': names, 'kind': kind, 'kinds': {kind: 1}, 'files': list(files), 'verified': True}


class Clean(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def put(self, rel, text):
        p = os.path.join(self.repo, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w').write(text)

    def run_clean(self, *elements):
        res = clean({'elements': list(elements), 'relations': []}, self.repo)
        return {d['key']: d['rule'] for d in res['cleaning']['dropped']}, {e['key'] for e in res['elements']}

    def test_readme_list_item_is_a_part_not_a_setting(self):
        self.put('README.md', '# Shop\n\n- API Gateway: routes requests to the services\n')
        dropped, kept = self.run_clean(el('apigateway', ['API Gateway'], 'README.md:3'))
        self.assertIn('apigateway', kept)

    def test_settings_inside_docs_still_dropped(self):
        self.put('docs/setup.md', '```js\napp = {\n  callback: function (cb) {\n```\n')
        dropped, _ = self.run_clean(el('callback', ['callback'], 'docs/setup.md:3'))
        self.assertEqual(dropped.get('callback'), 'variable')

    def test_python_stdlib_does_not_drop_a_js_module(self):
        self.put('web/app.js', "import Queue from './queue'\nconst q = new Queue()\n")
        self.put('worker/run.py', 'import queue\nq = queue.Queue()\n')
        dropped, kept = self.run_clean(el('queue', ['Queue'], 'web/app.js:2'))
        self.assertIn('queue', kept)
        dropped, _ = self.run_clean(el('queue', ['queue'], 'worker/run.py:2'))
        self.assertEqual(dropped.get('queue'), 'standard_lib')

    def test_go_and_java_standard_packages(self):
        self.put('cmd/root.go', 'import (\n\t"net/http"\n)\nc := new(http.Cookie)\n')
        self.put('src/A.java', 'import java.util.Map;\nclass A { Map<String, String> m; }\n')
        dropped, _ = self.run_clean(el('cookie', ['http.Cookie'], 'cmd/root.go:4'), el('map', ['Map'], 'src/A.java:2'))
        self.assertEqual(dropped, {'cookie': 'standard_lib', 'map': 'standard_lib'})

    def test_go_module_package_is_not_standard(self):
        self.put('cmd/root.go', 'import (\n\t"github.com/acme/shop/events"\n)\nevents.Publish()\n')
        _, kept = self.run_clean(el('events', ['events'], 'cmd/root.go:4'))
        self.assertIn('events', kept)

    def test_robot_motor_is_not_mongodb(self):
        self.put('robot/drive.py', 'class Motor:\n    pass\n')
        _, kept = self.run_clean(el('motor', ['Motor'], 'robot/drive.py:1'))
        self.assertEqual(kept, {'motor'})

    def test_motor_library_is_mongodb(self):
        self.put('app/db.py', 'import motor.motor_asyncio\nclient = motor.motor_asyncio.AsyncIOMotorClient()\n')
        _, kept = self.run_clean(el('motor', ['motor'], 'app/db.py:1'))
        self.assertEqual(kept, {'mongodb'})


class Norm(unittest.TestCase):
    def test_monorepo_role_folders_stay_apart(self):
        self.assertNotEqual(norm('frontend/service'), norm('backend/service'))

    def test_qualified_names_still_join(self):
        self.assertEqual(norm('core.MasterDb'), norm('MasterDb'))
        self.assertEqual(norm('entities/Account'), norm('Account'))


if __name__ == '__main__':
    unittest.main()
