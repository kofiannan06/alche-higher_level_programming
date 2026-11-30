"""Exercise the real CommonJS modules with Node.js and literal fixtures."""

from pathlib import Path
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / 'javascript_objects_scopes_closures'
NODE = shutil.which('node')

CASES = {
    '0-rectangle.js': [
        ('console.log(typeof subject, subject.name);', 'function Rectangle\n'),
        ('console.log(new subject());', 'Rectangle {}\n'),
        ('console.log(Object.getOwnPropertyNames(subject.prototype));', "[ 'constructor' ]\n"),
    ],
    '1-rectangle.js': [
        (
            'for (const args of [[2, 3], [2, -3], [2]]) { '
            'const r = new subject(...args); console.log(r); '
            'console.log(r.width); console.log(r.height); }',
            'Rectangle { width: 2, height: 3 }\n2\n3\n'
            'Rectangle { width: 2, height: -3 }\n2\n-3\n'
            'Rectangle { width: 2, height: undefined }\n2\nundefined\n',
        ),
        ('console.log(new subject(0, 0));', 'Rectangle { width: 0, height: 0 }\n'),
        ('console.log(Object.keys(new subject()));', "[ 'width', 'height' ]\n"),
        ('console.log(new subject("2", "3"));', "Rectangle { width: '2', height: '3' }\n"),
    ],
    '2-rectangle.js': [],
    '3-rectangle.js': [
        ('new subject(2, 3).print();', 'XX\nXX\nXX\n'),
        ('new subject(10, 5).print();',
         'XXXXXXXXXX\nXXXXXXXXXX\nXXXXXXXXXX\nXXXXXXXXXX\nXXXXXXXXXX\n'),
        ('new subject(1, 1).print();', 'X\n'),
        ('new subject(0, 3).print();', ''),
        ('console.log(new subject(1, 1).print());', 'X\nundefined\n'),
    ],
    '4-rectangle.js': [
        (
            'const r = new subject(2, 3); console.log("Normal:"); r.print(); '
            'console.log("Double:"); r.double(); r.print(); '
            'console.log("Rotate:"); r.rotate(); r.print();',
            'Normal:\nXX\nXX\nXX\nDouble:\nXXXX\nXXXX\nXXXX\nXXXX\nXXXX\nXXXX\n'
            'Rotate:\nXXXXXX\nXXXXXX\nXXXXXX\nXXXXXX\n',
        ),
        ('const r = new subject(2, 3); r.rotate(); console.log(r.width, r.height);', '3 2\n'),
        ('const r = new subject(2, 3); r.double(); console.log(r.width, r.height);', '4 6\n'),
        ('const r = new subject(2, 3); r.rotate(); r.rotate(); console.log(r.width, r.height);', '2 3\n'),
        ('const a = new subject(2, 3); const b = new subject(1, 4); '
         'a.double(); console.log(b.width, b.height);', '1 4\n'),
        ('console.log(new subject(1, 2).rotate()); console.log(new subject(1, 2).double());',
         'undefined\nundefined\n'),
    ],
    '5-square.js': [
        ('const s = new subject(4); s.print(); s.double(); s.print();',
         'XXXX\nXXXX\nXXXX\nXXXX\n'
         'XXXXXXXX\nXXXXXXXX\nXXXXXXXX\nXXXXXXXX\nXXXXXXXX\nXXXXXXXX\nXXXXXXXX\nXXXXXXXX\n'),
        ('const Rectangle = require(process.argv[1].replace("5-square", "4-rectangle")); '
         'const s = new subject(3); console.log(s instanceof Rectangle, s.width, s.height);',
         'true 3 3\n'),
        ('const s = new subject(2); s.rotate(); console.log(s.width, s.height);', '2 2\n'),
        ('console.log(new subject().constructor.name);', 'Square\n'),
    ],
    '6-square.js': [
        ('const s = new subject(4); s.charPrint(); s.charPrint("C");',
         'XXXX\nXXXX\nXXXX\nXXXX\nCCCC\nCCCC\nCCCC\nCCCC\n'),
        ('new subject(2).charPrint("#");', '##\n##\n'),
        ('new subject(2).charPrint("");', '\n\n'),
        ('new subject(2).charPrint(undefined);', 'XX\nXX\n'),
        ('const s = new subject(1); s.double(); s.charPrint("A");', 'AA\nAA\n'),
        ('const Square = require(process.argv[1].replace("6-square", "5-square")); '
         'const Rectangle = require(process.argv[1].replace("6-square", "4-rectangle")); '
         'const s = new subject(2); console.log(s instanceof Square, s instanceof Rectangle);',
         'true true\n'),
        ('new subject(0).charPrint("C");', ''),
        ('const s = new subject(2); s.charPrint("C"); s.print();', 'CC\nCC\nXX\nXX\n'),
    ],
    '7-occurrences.js': [
        ('console.log(subject.nbOccurences([1, 2, 3, 4, 5, 6], 3));', '1\n'),
        ('console.log(subject.nbOccurences([3, 2, 3, 4, 5, 3, 3], 3));', '4\n'),
        ('console.log(subject.nbOccurences(["S", 12, "c", "S", "School", 8], "S"));', '2\n'),
        ('console.log(subject.nbOccurences([], 3));', '0\n'),
        ('console.log(subject.nbOccurences([1, 2], 3));', '0\n'),
        ('console.log(subject.nbOccurences([1, "1", 1, true], 1));', '2\n'),
        ('const item = {}; console.log(subject.nbOccurences([item, {}, item], item));', '2\n'),
        ('const list = [1, 1, 2]; subject.nbOccurences(list, 1); console.log(JSON.stringify(list));',
         '[1,1,2]\n'),
    ],
    '8-esrever.js': [
        ('console.log(JSON.stringify(subject.esrever([1, 2, 3, 4, 5])));', '[5,4,3,2,1]\n'),
        ('console.log(JSON.stringify(subject.esrever(["School", 89, { id: 12 }, "String"])));',
         '["String",{"id":12},89,"School"]\n'),
        ('console.log(JSON.stringify(subject.esrever([])));', '[]\n'),
        ('console.log(JSON.stringify(subject.esrever([89])));', '[89]\n'),
        ('console.log(JSON.stringify(subject.esrever([1, 2, 3, 4])));', '[4,3,2,1]\n'),
        ('const list = [1, 2, 3]; const result = subject.esrever(list); '
         'console.log(JSON.stringify(list), result === list);', '[1,2,3] false\n'),
        ('const item = { id: 12 }; const result = subject.esrever([item, 89]); '
         'console.log(result[1] === item);', 'true\n'),
    ],
    '9-logme.js': [
        ('subject.logMe("Hello"); subject.logMe("Best"); subject.logMe("School");',
         '0: Hello\n1: Best\n2: School\n'),
        ('subject.logMe(89); subject.logMe(0);', '0: 89\n1: 0\n'),
        ('subject.logMe(); subject.logMe(null); subject.logMe(false); subject.logMe("");',
         '0: undefined\n1: null\n2: false\n3: \n'),
        ('subject.logMe("A"); require(process.argv[1]).logMe("B");', '0: A\n1: B\n'),
    ],
    '10-converter.js': [
        ('const convert = subject.converter(10); '
         'console.log(convert(2)); console.log(convert(12)); console.log(convert(89));',
         '2\n12\n89\n'),
        ('const convert = subject.converter(16); '
         'console.log(convert(2)); console.log(convert(12)); console.log(convert(89));',
         '2\nc\n59\n'),
        ('console.log(subject.converter(2)(10));', '1010\n'),
        ('console.log(subject.converter(8)(89));', '131\n'),
        ('console.log(subject.converter(36)(35));', 'z\n'),
        ('console.log(subject.converter(2)(0));', '0\n'),
        ('console.log(subject.converter(16)(255));', 'ff\n'),
        ('console.log(subject.converter(2)(-10));', '-1010\n'),
        ('const binary = subject.converter(2); const hex = subject.converter(16); '
         'console.log(binary(12)); console.log(hex(12)); console.log(binary(12));',
         '1100\nc\n1100\n'),
        ('console.log(typeof subject.converter(16)(89));', 'string\n'),
    ],
}

# Each validated Rectangle version has the same constructor contract.
for task in (2, 3, 4):
    cases = CASES[str(task) + '-rectangle.js']
    cases.append(('console.log(JSON.stringify(new subject(2, 3)));', '{"width":2,"height":3}\n'))
    for arguments in ('2, -3', '2', '2, 0', '0, 3', '-2, 3',
                      '2.5, 3', '2, 3.5', 'NaN, 3', '2, Infinity',
                      '"2", 3', 'true, 3', 'null, 3'):
        cases.append(('console.log(JSON.stringify(new subject(' + arguments + ')));', '{}\n'))

for task in (5, 6):
    cases = CASES[str(task) + '-square.js']
    for argument in ('0', '-3', '2.5', 'NaN', 'Infinity', '"2"', ''):
        cases.append(('console.log(JSON.stringify(new subject(' + argument + ')));', '{}\n'))


class JavaScriptObjectsTests(unittest.TestCase):
    """Each case loads the real module in a fresh Node process."""


def module_case(filename, source, expected):
    def test(self):
        module = PROJECT / filename
        self.assertTrue(module.is_file(), 'Missing assignment file: ' + filename)
        result = subprocess.run(
            [NODE, '-e', 'const subject = require(process.argv[1]);\n' + source, str(module)],
            capture_output=True, text=True, encoding='utf-8', timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, '')
        self.assertEqual(result.stdout, expected)

    return test


for filename, cases in CASES.items():
    task = filename.split('-', 1)[0]
    for index, (source, expected) in enumerate(cases):
        setattr(JavaScriptObjectsTests, 'test_task_{}_case_{:02d}'.format(task, index),
                module_case(filename, source, expected))
    setattr(JavaScriptObjectsTests, 'test_task_{}_import_is_silent'.format(task),
            module_case(filename, '', ''))


if __name__ == '__main__':
    if NODE is None:
        raise SystemExit('Node.js 14 is required.')
    unittest.main()
