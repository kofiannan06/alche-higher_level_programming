# JavaScript objects, scopes, and closures

Eleven CommonJS modules for the JavaScript objects, scopes, and closures assignment. They cover classes, instance attributes, inheritance, list operations, module state, and closures.

Each JavaScript file begins with `#!/usr/bin/node`, ends with a newline, avoids `var`, uses semicolons, and is executable. The modules target Node.js 14.x and require no third-party runtime packages. Importing or executing a module by itself prints nothing; use the exported classes or functions to run the exercises.

## Task review checklist

All eleven tasks are implemented and passed local checks. Leave these boxes for your course review; the online checker determines the course score.

- [ ] **0. Rectangle #0** — `0-rectangle.js`: export an empty `Rectangle` using class notation.
- [ ] **1. Rectangle #1** — `1-rectangle.js`: initialize `width` and `height` from constructor arguments `w` and `h`.
- [ ] **2. Rectangle #2** — `2-rectangle.js`: initialize attributes only when both dimensions are positive integers; otherwise leave the instance empty.
- [ ] **3. Rectangle #3** — `3-rectangle.js`: add `print()` to draw a rectangle using `X`.
- [ ] **4. Rectangle #4** — `4-rectangle.js`: add `rotate()` to exchange the dimensions and `double()` to multiply both by two.
- [ ] **5. Square #0** — `5-square.js`: extend the rectangle from task 4 and initialize it with `super(size, size)`.
- [ ] **6. Square #1** — `6-square.js`: extend the square from task 5 and add `charPrint(c)`, defaulting to `X` only when `c` is undefined.
- [ ] **7. Occurrences** — `7-occurrences.js`: export `nbOccurences(list, searchElement)` with the exact spelling required by the assignment.
- [ ] **8. Esrever** — `8-esrever.js`: export `esrever(list)`, returning a new reversed list without using the built-in `reverse` method.
- [ ] **9. Log me** — `9-logme.js`: export `logMe(item)` and retain the count between calls, starting at `0`.
- [ ] **10. Number conversion** — `10-converter.js`: export `converter(base)`, returning a function that converts a number to a string in that base; use no imports or variable declarations.

## Examples

From the project directory:

```sh
node -e "const Rectangle = require('./4-rectangle'); const r = new Rectangle(2, 3); r.print(); r.rotate(); r.print();"
node -e "const Square = require('./6-square'); new Square(4).charPrint('C');"
node -e "console.log(require('./7-occurrences').nbOccurences([3, 2, 3, 3], 3));"
node -e "console.log(require('./8-esrever').esrever([1, 2, 3]));"
node -e "const logMe = require('./9-logme').logMe; logMe('Hello'); logMe('Best'); logMe('School');"
node -e "console.log(require('./10-converter').converter(16)(89));"
```

The final example prints `59`. Each converter retains its own base through a closure. The logging counter is shared by calls to the same loaded module and starts over in a new Node process.

Task 1 stores the supplied values directly. Tasks 2–4 and the squares require positive integer dimensions, so zero, negative, fractional, missing, or nonnumeric dimensions produce instances without width and height attributes. Occurrence counting uses strict equality. Reversal preserves the original list and retains references to its elements.

## Verification

From the repository root on Ubuntu with Node.js 14.x:

```sh
python3 tests/test_javascript_objects_scopes_closures.py
npx --package=semistandard@16.0.1 semistandard javascript_objects_scopes_closures/*.js
```

The Python standard-library suite contains **123 tests** covering all supplied examples, constructor validation, rectangle transformations, inheritance, list operations, persistent logging state, and independent converter closures. The assignment modules themselves do not require Python.

To run both JavaScript projects' test suites:

```sh
python3 -m unittest discover -s tests -p 'test_javascript*.py'
```

Local verification used Node.js **14.21.3** and semistandard **16.0.1** on Ubuntu 26.04. Syntax, exact shebangs, Unix line endings, executable Git modes, inheritance requirements, the ban on `reverse`, and task 10's import and variable restrictions were checked. The exact Ubuntu 20.04 course image was not available locally.

The submission belongs in [`kofiannan06/alche-higher_level_programming`](https://github.com/kofiannan06/alche-higher_level_programming/tree/master/javascript_objects_scopes_closures), directory **`javascript_objects_scopes_closures`**, on the repository's default **`master`** branch. Run each task's “Review your work” check in the course portal after publishing.
