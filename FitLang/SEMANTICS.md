# FitLang Semantics

## Data Types
FitLang supports three main data types:

Numbers: Used for sets, reps, weights, and calculations.
Strings: Used for exercise names.
Booleans: Represent the true and false values.

## Variables and Scope
Variables are created using "let".

Example:
```
let weight = 100;
```
Variables are stored in a shared environment.
They can be accessed and updated inside conditionals
and loops. Blocks do not create separate scopes.

## Arithmetic
FitLang supports +, -, * , and /.

Multiplication and division have higher precedence than addition and subtraction.

Parentheses can change the order of evaluation.

## Boolean Logic
Supports and, or, and not.

In FitLang, the second operand is only evaluated
when necessary.

## Conditionals
If/else statements allow the program to choose
which instructions to use based on a condition.

## Loops
While loops repeat a block of instructions
until the condition becomes false.

## Distinctive Feature
The exercise command calculates workout volume
using the formula:

Volume = sets * reps * weight

Each exercise's volume is stored in the environment.
The summary command adds these values together
to calculate the total workout volume.

## Error Handling
FitLang will detect errors like:

Undefined variables
Division by zero
Missing semicolons
Invalid workout values
Invalid exercise name types

## Limitations
FitLang doesn't support functions, separate variable scopes, and it doesn't saving workout history between separate program runs.

Sets and reps do accept decimal values.

## Examples of Language Behavior

### Arithmetic

```
print 2 + 3 * 4;
```

Output: 14

### Short-Circuit Evaluation

```
print true or (10 / 0);
```

Output: true

The second expression is not evaluated because
the first value is already true so it doesn't need to.

### Workout Volume

```
exercise "Squats" 3 sets 10 reps 100 lbs;
summary;
```

Output:
```
Squats: 3000 lbs of volume
Total workout volume: 3000 lbs
```

### Runtime Error

```
print weight;
```

This gives a runtime error if weight hasn't
been defined.
