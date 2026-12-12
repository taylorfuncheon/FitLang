"""The tree's node classes.  Each one remembers its line and column for error messages."""
from dataclasses import dataclass


@dataclass
class Num:
    value: float
    line: int
    col: int


@dataclass
class Var:
    name: str
    line: int
    col: int


@dataclass
class BinOp:
    op: str
    left: object
    right: object
    line: int
    col: int


@dataclass
class Let:
    name: str
    value: object
    line: int
    col: int


@dataclass
class Print:
    value: object
    line: int
    col: int

@dataclass
class String:
    value: str
    line: int
    col: int

# stores the information about an exercise, including its name, sets, reps, and weight
@dataclass
class Exercise:
    name: object
    sets: object
    reps: object
    weight: object
    line: int
    col: int 

# represents workout summary information
@dataclass
class Summary:
    ine: int
    col: int

@dataclass
class Bool:
    value: bool
    line: int
    col: int

@dataclass
class UnaryOp:
    op: str
    operand: object
    line: int
    col: int

@dataclass
class If:
    condition: object
    then_body: list
    else_body: list
    line: int
    col: int

#stores the condition and code for the loop
@dataclass
class While:
    condition: object
    body: list
    line: int
    col: int
