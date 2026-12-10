import os
import unittest
from main import write_entry

class TestMain(unittest.TestCase):
    def test_write_entry(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, 'entry.txt')
            write_entry(path)
            self.assertTrue(os.path.exists(path))
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertEqual(content, "大家總說開會是為了找出解決問題的方法，但我每次開完會只多出了三個必須發信道歉對象。")
            self.assertGreaterEqual(len(content), 1)
            self.assertLess(len(content), 200)
            self.assertNotIn('\n', content)
            self.assertNotIn('\r', content)

if __name__ == '__main__':
    unittest.main()
