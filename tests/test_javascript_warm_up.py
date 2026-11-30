"""Verify assignment outputs by executing the actual scripts on Linux."""

import json
from pathlib import Path
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'javascript-warm_up'
NODE = shutil.which('node')
LANGUAGES = 'C is fun\nPython is cool\nJavaScript is amazing\n'

# Expected strings are independent fixtures from the assignment and edge cases.
CASES = {
    '0-javascript_is_amazing.js': [
        ([], 'JavaScript is amazing\n'),
        (['ignored'], 'JavaScript is amazing\n'),
    ],
    '1-multi_languages.js': [([], LANGUAGES)],
    '2-arguments.js': [
        ([], 'No argument\n'),
        (['Best'], 'Argument found\n'),
        (['Best', 'School'], 'Arguments found\n'),
        ([''], 'Argument found\n'),
        (['one', 'two', 'three'], 'Arguments found\n'),
    ],
    '3-value_argument.js': [
        ([], 'No argument\n'),
        (['School'], 'School\n'),
        (['first', 'second'], 'first\n'),
        ([''], '\n'),
        (['0'], '0\n'),
        (['two words'], 'two words\n'),
    ],
    '4-concat.js': [
        (['c', 'cool'], 'c is cool\n'),
        (['c'], 'c is undefined\n'),
        ([], 'undefined is undefined\n'),
        (['', ''], ' is \n'),
        (['JavaScript', 'amazing', 'ignored'], 'JavaScript is amazing\n'),
    ],
    '5-to_integer.js': [
        ([], 'Not a number\n'),
        (['89'], 'My number: 89\n'),
        (['89.89'], 'My number: 89\n'),
        (['School'], 'Not a number\n'),
        (['0'], 'My number: 0\n'),
        (['-7.8'], 'My number: -7\n'),
        ([''], 'Not a number\n'),
        (['  12'], 'My number: 12\n'),
        (['42abc'], 'My number: 42\n'),
    ],
    '6-multi_languages_loop.js': [([], LANGUAGES)],
    '7-multi_c.js': [
        (['2'], 'C is fun\nC is fun\n'),
        (['5'], 'C is fun\nC is fun\nC is fun\nC is fun\nC is fun\n'),
        ([], 'Missing number of occurrences\n'),
        (['School'], 'Missing number of occurrences\n'),
        (['-3'], ''),
        (['0'], ''),
        (['1'], 'C is fun\n'),
        (['2.9'], 'C is fun\nC is fun\n'),
        ([''], 'Missing number of occurrences\n'),
    ],
    '8-square.js': [
        ([], 'Missing size\n'),
        (['School'], 'Missing size\n'),
        (['2'], 'XX\nXX\n'),
        (['6'], 'XXXXXX\nXXXXXX\nXXXXXX\nXXXXXX\nXXXXXX\nXXXXXX\n'),
        (['-3'], ''),
        (['0'], ''),
        (['1'], 'X\n'),
        (['2.9'], 'XX\nXX\n'),
        ([''], 'Missing size\n'),
    ],
    '9-add.js': [
        ([], 'NaN\n'),
        (['1'], 'NaN\n'),
        (['1', '7'], '8\n'),
        (['13', '89'], '102\n'),
        (['-7', '3'], '-4\n'),
        (['0', '0'], '0\n'),
        (['2.9', '3.8'], '5\n'),
        (['School', '1'], 'NaN\n'),
        (['1', '2', '100'], '3\n'),
    ],
    '10-factorial.js': [
        ([], '1\n'),
        (['3'], '6\n'),
        (['89'], '1.6507955160908452e+136\n'),
        (['333'], 'Infinity\n'),
        (['School'], '1\n'),
        (['0'], '1\n'),
        (['1'], '1\n'),
        (['5'], '120\n'),
        (['-3'], '1\n'),
        (['3.9'], '6\n'),
    ],
    '11-second_biggest.js': [
        ([], '0\n'),
        (['1'], '0\n'),
        (['4', '2', '5', '3', '0', '-3'], '4\n'),
        (['1', '2'], '1\n'),
        (['2', '1'], '1\n'),
        (['2', '10', '100'], '10\n'),
        (['-8', '-2', '-5'], '-5\n'),
        (['5', '5', '4'], '5\n'),
        (['0', '0'], '0\n'),
        (['100', '7', '5'], '7\n'),
    ],
    '12-object.js': [
        ([], "{ type: 'object', value: 12 }\n{ type: 'object', value: 89 }\n"),
    ],
}


class JavaScriptWarmUpTests(unittest.TestCase):
    def test_exported_add(self):
        script = PROJECT / '13-add.js'
        self.assertTrue(script.is_file(), 'Missing assignment file: 13-add.js')
        for a, b, expected in [(3, 5, '8\n'), (-7, 2, '-5\n'),
                                (0, 0, '0\n'), (1000000, 2, '1000002\n')]:
            with self.subTest(a=a, b=b):
                result = subprocess.run(
                    [NODE, '-e',
                     'const add = require(process.argv[1]).add; '
                     'const args = JSON.parse(process.argv[2]); '
                     'console.log(add(args[0], args[1]));',
                     str(script), json.dumps([a, b])],
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, '')
                self.assertEqual(result.stdout, expected)

    def test_add_module_has_no_print_side_effect(self):
        script = PROJECT / '13-add.js'
        self.assertTrue(script.is_file(), 'Missing assignment file: 13-add.js')
        result = subprocess.run(
            [NODE, '-e', 'require(process.argv[1]);', str(script)],
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, '')
        self.assertEqual(result.stderr, '')


def command_line_case(filename, arguments, expected):
    def test(self):
        script = PROJECT / filename
        self.assertTrue(script.is_file(), 'Missing assignment file: ' + filename)
        # Direct execution verifies the exact /usr/bin/node shebang too.
        result = subprocess.run(
            [str(script)] + arguments, capture_output=True, text=True,
            encoding='utf-8', timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertEqual(result.stdout, expected)

    return test


for filename, cases in CASES.items():
    task = filename.split('-', 1)[0]
    for index, (arguments, expected) in enumerate(cases):
        setattr(JavaScriptWarmUpTests,
                'test_task_{}_case_{:02d}'.format(task, index),
                command_line_case(filename, arguments, expected))


if __name__ == '__main__':
    if NODE is None:
        raise SystemExit('Install Node.js 14 and run this suite on Linux.')
    unittest.main()
