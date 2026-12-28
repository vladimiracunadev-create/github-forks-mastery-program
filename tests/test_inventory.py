import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from validate import validate
from sync import compare, list_forks

class InventoryTest(unittest.TestCase):
    def test_catalog(self):
        n, classes = validate()
        self.assertGreaterEqual(n, 106)
        self.assertGreater(classes, n)
    def test_sync_diff(self):
        previous = [{"id":"1","name":"old","archived":False}, {"id":"2","name":"missing"}]
        current = {"1":{"id":"1","name":"renamed","archived":False},"3":{"id":"3","name":"new"}}
        report = compare(previous,current)
        self.assertEqual(report["changed"][0]["id"], "1")
        self.assertEqual(report["not_observed"][0]["id"], "2")
        self.assertEqual(report["new"][0]["id"], "3")
    def test_filter_and_pagination(self):
        def row(i, fork=True, private=False):
            return {"id":i,"name":f"r{i}","full_name":f"test/r{i}","owner":{"login":"test"},"html_url":f"https://github.com/test/r{i}","default_branch":"main","archived":False,"fork":fork,"private":private}
        def fake(url):
            return [row(i) for i in range(100)] if "page=1&" in url else [row(101),row(102,False),row(103,True,True)]
        self.assertEqual(len(list_forks("test",fake)),101)
    def test_invalid_response(self):
        with self.assertRaises(RuntimeError):
            list_forks("test",lambda url: {"message":"error"})
if __name__ == "__main__":
    unittest.main()
