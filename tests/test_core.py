import tempfile, unittest
from pathlib import Path
from rooom_vision.core import Dataset
class VisionTests(unittest.TestCase):
 def test_duplicate(self):
  with tempfile.TemporaryDirectory() as d:
   a=Path(d)/'a.jpg'; b=Path(d)/'b.jpg'; a.write_bytes(b'x'); b.write_bytes(b'x')
   ds=Dataset(d); ds.add(a,['cat']); ds.add(b,['cat']); self.assertTrue(ds.duplicates())
if __name__=='__main__': unittest.main()
