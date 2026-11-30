# JavaScript warm-up

Fourteen JavaScript scripting exercises for `alche-higher_level_programming`, covering constants, command-line arguments, loops, functions, recursion, arrays, objects, and CommonJS exports.

Each JavaScript file starts with `#!/usr/bin/node`, ends with a newline, uses semicolons, avoids `var`, and is executable. The scripts require Node.js 14.x and no third-party runtime packages.

## Task review checklist

All tasks below are implemented and have passed local output and style checks. These boxes are for your course review; local checks do not establish the course grader's score.

- [ ] **0. First constant, first print** — `0-javascript_is_amazing.js`: define `myVar` as a constant and print `JavaScript is amazing`.
- [ ] **1. 3 languages** — `1-multi_languages.js`: print the three required language messages on separate lines.
- [ ] **2. Arguments** — `2-arguments.js`: distinguish zero, one, and multiple user arguments.
- [ ] **3. Value of my argument** — `3-value_argument.js`: print the first argument or `No argument`, without using `length`.
- [ ] **4. Create a sentence** — `4-concat.js`: print the first two arguments in the format `<first> is <second>`.
- [ ] **5. An Integer** — `5-to_integer.js`: print the converted integer or `Not a number`, without try/catch.
- [ ] **6. Loop to languages** — `6-multi_languages_loop.js`: use an array, a loop, one `console.log`, and no if/else.
- [ ] **7. I love C** — `7-multi_c.js`: loop to print `C is fun` the requested number of times; use two `console.log` statements.
- [ ] **8. Square** — `8-square.js`: loop to print an `X` square or `Missing size`.
- [ ] **9. Add** — `9-add.js`: define `add(a, b)` and print the sum of the two converted integers.
- [ ] **10. Factorial** — `10-factorial.js`: calculate factorial recursively; invalid input produces `1`.
- [ ] **11. Second biggest!** — `11-second_biggest.js`: use numeric sorting to find the second entry in descending order; fewer than two arguments produces `0`.
- [ ] **12. Object** — `12-object.js`: print the original object, change its value from `12` to `89`, and print it again.
- [ ] **13. Add file** — `13-add.js`: export the `add` function for use with `require`.

## Run the scripts

On Ubuntu with Node.js installed at `/usr/bin/node`:

```sh
cd javascript-warm_up
./0-javascript_is_amazing.js
./2-arguments.js Best School
./8-square.js 2
./9-add.js 13 89
./10-factorial.js 3
node -e "console.log(require('./13-add').add(3, 5));"
```

An empty string is still an argument for tasks 2 and 3. Integer conversion uses `parseInt`, so `89.89` becomes `89`. Zero or negative repetition counts and square sizes produce no output. Task 11 keeps repeated values when selecting the second sorted entry.

## Verify the submission

From the repository root, on Ubuntu with Node.js 14.x:

```sh
python3 tests/test_javascript_warm_up.py
npx --package=semistandard@16.0.1 semistandard javascript-warm_up/*.js
```

The Python standard-library suite runs **79 tests**, executing the scripts directly and importing the exported function. It covers all supplied output examples and additional boundary cases. The JavaScript scripts themselves do not require Python.

Local verification used Node.js **14.21.3** and semistandard **16.0.1** on Ubuntu 26.04. Syntax, shebangs, Unix line endings, executable Git modes, and task-specific code restrictions were also checked. The assignment's course runtime is Ubuntu 20.04; that exact operating-system image was not available locally.

The submission directory is [`javascript-warm_up`](https://github.com/kofiannan06/alche-higher_level_programming/tree/master/javascript-warm_up) in **`kofiannan06/alche-higher_level_programming`**, on the repository's default **`master`** branch. Run each task's “Review your work” check in the course portal after the files have been pushed.
