import unittest
from analyzer import analyze
from app import app
class Tests(unittest.TestCase):
    def test_counts(self):
        r=analyze('INFO start\nERROR timeout\nERROR timeout\nWARN slow\nFATAL crash')
        self.assertEqual(r['total'],5); self.assertEqual(r['failures'],3); self.assertEqual(r['rate'],60); self.assertEqual(r['top'][0],('timeout',2))
    def test_empty(self): self.assertEqual(analyze('')['rate'],0)
    def test_unknown(self): self.assertEqual(analyze('plain text')['counts'],{'UNKNOWN':1})
    def test_limit(self): self.assertTrue(analyze('INFO x\n'*1001)['truncated'])
    def test_api(self):
        c=app.test_client(); self.assertEqual(c.get('/').status_code,200); self.assertEqual(c.post('/api/analyze',json={'text':'ERROR x'}).json['failures'],1); self.assertEqual(c.post('/api/analyze',json={}).status_code,400)
