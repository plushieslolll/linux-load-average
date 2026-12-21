import json
import pathlib
import subprocess
import sys
import unittest

SCRIPT = pathlib.Path(__file__).with_name('linux-load-average.py')

class Cases(unittest.TestCase):
    def check(self, args, data, expected):
        result = subprocess.run([sys.executable, SCRIPT, *args], input=data,
                                capture_output=True, text=True)
        if expected is None:
            self.assertNotEqual(result.returncode, 0)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), expected)

    def test_input_boundaries(self):
        self.check(['2'], '1 2 4 1/300 999', '1m 0.50 per CPU\n5m 1.00 per CPU\n15m 2.00 per CPU')
        result = subprocess.run(
            [sys.executable, SCRIPT, *['2']], input='1 2',
            capture_output=True, text=True, timeout=5,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn("Traceback", result.stderr)
        self.assertTrue(result.stderr.strip())
        self.assertEqual(result.stdout.strip(), '')

    def test_json_lines(self):
        args = ['--jsonl', '4', '1', '2', '4']
        result = subprocess.run(
            [sys.executable, SCRIPT, *args], input='',
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        rows = [json.loads(line) for line in result.stdout.splitlines()]
        expected = [{'minutes': 1, 'load': 1, 'cpus': 4, 'per_cpu': 0.25},
         {'minutes': 5, 'load': 2, 'cpus': 4, 'per_cpu': 0.5},
         {'minutes': 15, 'load': 4, 'cpus': 4, 'per_cpu': 1.0}]
        self.assertEqual(rows, expected)

    def test_examples(self):
        self.check(['2', '0', '1', '2'], '', '1m 0.00 per CPU\n5m 0.50 per CPU\n15m 1.00 per CPU')
        self.check(['0', '1', '2', '3'], '', None)

if __name__ == '__main__':
    unittest.main()
