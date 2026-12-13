# FitLang

## About FitLang

FitLang is a language that is designed for creating and tracking your workout. I chose this project because I am a collegiate athlete who started taking their workouts seriously about a year and a half ago.

This language has users enter exercises, their sets, reps, and weight. It calculates the volume of each exercise and the total volume of the whole workout. 

## Example

'''
exercise "Squats" 3 sets 10 reps 150lbs;
summary;
'''

Output:

'''
Squats: 3000 lbs of volume
Total workout voumeL 4500 lbs
'''

## How to Run It

To start the language: 

'''bash
python3 repl.py
'''
To run a sample:

'''bash
python3 repl.py samples/workout.lang

## Testing

Running the tests:

'''bash
python3 -m pytest tests/
'''

All 17 automates tests passed!

## Files

lexer.py: Breaks source code into tokens.
parser.py: Checks syntax and creates the AST.
ast_nodes.py: Defines the AST classes.
interpreter.py: Executes the instructions.
repl.py: Runs the language.
samples/: Contains five example programs.
tests/: Contains automated tests.

## Credits

Principals of Programming Languages,
Created by Taylor Funcheon

Built using Bill Mongan given starter code.

## Assignment Reflection

### What I Did
I created FitLang using  given Python starter
code. I added workout commands, strings, booleans,
conditionals, and loops.

### Challenges
My biggest challenges were debugging the parser
and understanding how the different files worked
together. I solved these problems through testing
and working through the code step by step.

### Collaboration and Outside Resources
I completed this project alone. I used
Dr. Mongan's starter code and ChatGPT for help
with implementation, debugging, testing,
and documentation.

### Time Spent
About 35 hours.

### Overall Impression
I enjoyed this project because I was able to
connect computer science with my interest in being an athlete.

### Self-Assessment
- Proposal: I chose a clear niche and feature.
- Design: I documented the grammar and semantics.
- Implementation: All five sample programs work.
- Testing: All 17 automated tests passed.
- Reproducibility: A fresh GitHub download worked.

### Known Issues
Some invalid data types produce Python errors,
and Boolean values can be accepted as workout numbers.

