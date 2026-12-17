from contextlib import redirect_stdout
from io import StringIO
import unittest
from lab import M2


class ChapterM2(unittest.TestCase):
    def test_experiment(self):
        with redirect_stdout(StringIO()) as result:
            M2()
        self.assertEqual(result.getvalue().splitlines(), [
            'False [3, 2, 3, 0] 2 2 2 0',
            'True [3, 2, 3, 0] 2 0 0 2',
        ])


if __name__ == "__main__":
    unittest.main()
