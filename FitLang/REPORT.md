# FitLang Project Report

## Project Overview
FitLang is a programming language designed for creating
workouts and calculating workout volume. I chose this
idea because I wanted to connect programming with my
interest in the gym and athletics.

## Bugs and Fixes

### Bug 1: Parser Indentation
When I added Boolean expressions, the parser stopped
processing regular expressions correctly. The problem
was that a return statement was placed inside the
wrong block of code in the not_expr function.

I fixed the indentation and tested Boolean expressions
again to make sure they worked.

### Bug 2: Missing AST Imports
When I was testing conditionals and loops I got a
NameError. The interpreter didn't recognize the new
AST classes because I didn't import them.

I fixed the imports and tested both
conditionals and loops.

### Bug 3: Parsing Conditional Statements
When I was adding if statements, I incorrectly referenced
the token's line number. I did token,line instead of token.line.  This caused an error when creating the If node.

## Testing
I made 5 sample programs to demonstrate the
different features of FitLang.

I also created 17 automated tests using pytest and they all passed.

## Known Limitations
One limitation is that certain combinations of data
types produce Python errors instead of FitLang errors.

Another limitation is that Boolean values can be
accepted as workout numbers because of how Python
handles Boolean values.

## Future Improvements
In the future, I would like to add workout history,
rest timers, better type checking, and personal
record tracking.

## AI Usage
I used ChatGPT to help me throughout this project. It helped me build on the provided starter code, understand different programming concepts, fix errors, create tests, and organize my documentation. I worked through the project step by step and ran the code and tests myself to make sure everything worked correctly.

## Individual Contribution
I completed this project alone so I was
responsible for the implementation, testing,
documentation, and presentation.

## Regression Tests
test_regression_expression checks the parser fix.
test_regression_imports checks the AST import fix.
test_regression_if checks conditional parsing.

All passed.

## Individual Reflection

### Which stage was easiest to extend and why?
The AST was the easiest part because I could follow
the structure of the starter code. Adding new classes
was pretty simple once I understood what they did.

### Which design decision would I change and how much work would it require?
I would improve how my language handles different
data types and errors. This would probably take a few
more hours. It would have been easier if I had planned
for it from the beginning.

## Portfolio Post Draft

For my Principles of Programming Languages final projec, I created a programming language called FitLang. As a college athlete who enjoys working out, I wanted to create something that combined my interest in fitness with computer science.

FitLang allows users to create workouts, enter exercises, sets, reps, and weights, and calculate their total workout volume. The language also supports variables, arithmetic, Boolean logic, conditionals, and loops.

One of the biggest accomplishments for me this semester was teaching myself Python while taking this course. Learning a programming language while also learning how programming languages are designed and implemented was challenging, but it made this project even more rewarding.

Throughout this project, I gained a better understanding of lexers, parsers, abstract syntax trees, and interpreters. Using the provided starter code, I successfully created five sample programs and passed all 17 automated tests.

I'm proud of how much I have learned throughout this semester and how I was able to apply that knowledge to something I am personally interested in. I look forward to continuing to improve my programming skills as I pursue a career in software engineering.
