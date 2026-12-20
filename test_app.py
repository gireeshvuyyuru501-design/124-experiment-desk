import unittest,json
from unittest.mock import patch
from app import DIR,analyze,brief
class Tests(unittest.TestCase):
    def setUp(self):
        self.x=json.loads((DIR/'example.json').read_text())
    def test_reference(self):
        r=analyze(self.x)[0]
        self.assertEqual((r['label'],r['score']),('Guided tour', 71.12))
    def test_range(self):
        self.assertTrue(all(0<=r['score']<=100 and r['evidence'] for r in analyze(self.x)))
    def test_bad_input(self):
        with self.assertRaises((KeyError,ValueError)):
            analyze({})
    @patch('app.urllib.request.urlopen')
    def test_mock_local_brief(self,call):
        call.return_value.__enter__.return_value.read.return_value=b'{"response":"summary"}'
        self.assertEqual(brief(analyze(self.x)),'summary')
