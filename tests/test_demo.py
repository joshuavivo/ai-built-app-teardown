"""The README shows this output, so a change to it has to be noticed."""
import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import demo
import exploits


class Demo(unittest.TestCase):
    def test_every_attack_is_shown_working_before_and_blocked_after(self):
        self.assertEqual([attack for _, attack in demo.ATTACKS], exploits.FINDINGS)
        out = io.StringIO()
        with redirect_stdout(out):
            demo.main()
        rows = out.getvalue().splitlines()[1:]
        self.assertEqual(len(rows), 9)
        for number, row in enumerate(rows, 1):
            with self.subTest(row=row):
                self.assertTrue(row.startswith(f"F{number}  "))
                self.assertEqual(row.split()[-2:], ["WORKED", "blocked"])


if __name__ == "__main__":
    unittest.main()
