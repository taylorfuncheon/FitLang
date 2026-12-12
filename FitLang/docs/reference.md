# FitLang Language Reference

## Keywords
let, print, exercise, sets, reps, lbs, summary,
true, false, and, or, not, if, else, while

## Changes from the Starter Code
The original supported variables, arithmetic,
and print statements. I added strings, booleans, comparisons, logical operators,
conditionals, and loops.

I also added the exercise and summary commands to
support workout tracking and volume calculations.

## Variables
Variables are declared/updated using let.

```
let weight = 100;
let weight = weight + 10;
```

## Arithmetic
Supported operators: +, -, *, /

```
print 5 + 3 * 2;
```

## Comparisons and Boolean Logic
Supported comparisons: ==, !=, <, >, <=, >=
Logical operators: and, or, not

```
print 100 >= 50 and true;
```

## Conditionals
```
let weight = 135;

if weight >= 100 {
    print "Heavy workout";
} else {
    print "Light workout";
}
```

## Loops
```
let round = 1;

while round <= 3 {
    print round;
    let round = round + 1;
}
```

## Workout Commands
```
exercise "Squats" 3 sets 10 reps 100 lbs;
summary;
```

The exercise command calculates the volume of an
exercise. The summary command displays the total volume.

## Grammar
The syntax of FitLang using EBNF notation:

```
program    ::= stmt*

stmt       ::= "let" IDENT "=" expr ";"
             | "print" expr ";"
             | "exercise" expr expr "sets"
               expr "reps" expr "lbs" ";"
             | "summary" ";"
             | "if" expr block ("else" block)?
             | "while" expr block

block      ::= "{" stmt* "}"

expr       ::= and_expr ("or" and_expr)*

and_expr   ::= not_expr ("and" not_expr)*

not_expr   ::= "not" not_expr | comparison

comparison ::= arithmetic
               (("==" | "!=" | "<" | ">" | "<=" | ">=")
               arithmetic)*

arithmetic ::= term (("+" | "-") term)*

term       ::= factor (("*" | "/") factor)*

factor     ::= NUM | STRING | IDENT
             | "true" | "false" | "(" expr ")"
```

## Operator Precedence
Highest to lowest:

1. Parentheses
2. Multiplication and division
3. Addition and subtraction
4. Comparisons
5. not
6. and
7. or

## AST Nodes
- Num: Stores numbers used in the program.
- Var: Represents a variable.
- BinOp: Handles expressions with two operands.
- Let: Creates or updates a variable.
- Print: Displays information to the user.
- String: Stores text (exercise names).
- Exercise: Holds the exercise name, sets, reps, and weight.
- Summary: The command to show total volume.
- Bool: Stores true or false.
- UnaryOp: Represents operations like not.
- If: Stores the condition and the possible blocks of code.
- While: Stores the condition and the code that gets repeated.

The parser creates these nodes, and the interpreter uses
them to figure out what instructions to execute.

## Design Scorecard

### Readability
I wanted FitLang to be easy to read. I used words like exercise, sets, reps, and lbs. This unfortunatley makes the code longer, but easier to understand.

### Writability
I wanted users to be able to create workouts without
having to write a lot of code. Variables and loops
help reduce repetition but users still have
to follow a specific syntax.

### Reliability
I added error checking to prevent invalid workout
values and incorrect syntax! I focused more on common
errors rather than trying to handle every possible situation.

### Implementation Cost
I chose to build off the provided Python starter code
because it already had the basic structure of a
programming language. I focused more on workout tracking
instead of adding more complicated features like
functions or saving workout history.
