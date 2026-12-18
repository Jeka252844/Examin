import math
import subprocess
import sys
import unittest


def run_cli(case, values, repeat, check=False):
    cmd = [sys.executable, 'main.py', '--values']
    for i in range(len(values)):
        cmd.append(str(values[i]))
    cmd.append('--repeat')
    cmd.append(str(repeat))
    if check:
        cmd.append('--check')
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=5)
    case.assertEqual(result.returncode, 0, result.stderr)
    lines = result.stdout.strip().splitlines()
    case.assertEqual(len(lines), 3)
    numbers = lines[0].split()
    answer = []
    for i in range(len(numbers)):
        answer.append(int(numbers[i]))
    case.assertEqual(answer, sorted(values))
    methods = ['quick', 'heap']
    for i in range(2):
        fields = lines[i + 1].split()
        case.assertEqual(len(fields), 3)
        case.assertEqual(fields[0], methods[i])
        low = float(fields[1])
        avg = float(fields[2])
        case.assertTrue(0 <= low <= avg + 1e-12 and math.isfinite(avg))


def probe(case, code):
    result = subprocess.run([sys.executable, '-c', code], text=True,
                            capture_output=True, timeout=5)
    case.assertEqual(result.returncode, 0, result.stderr)




class Task1(unittest.TestCase):
    def test_cli(self):
        run_cli(self, [3, 1, 2], 3)

    def test_measure(self):
        probe(self, """
import main
seen = []
def record(a):
    seen.append(a[:])
    a.sort()
data = [3, 1, 2]
low, avg = main.measure(record, data, 3)
assert data == [3, 1, 2]
assert seen == [[3, 1, 2]] * 3
assert 0 <= low <= avg + 1e-12
""")


class Task2(unittest.TestCase):
    def test_cli(self):
        run_cli(self, [3, 1, 2], 3, True)

    def test_failure(self):
        probe(self, """
import main
calls = []
def broken(a):
    calls.append(a[:])
    if len(calls) != 2:
        a.sort()
data = [2, 1]
assert main.measure(broken, data, 4, check=True) == (None, 2)
assert len(calls) == 2
assert data == [2, 1]

""")


if __name__ == "__main__":
    unittest.main()