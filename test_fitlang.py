import pytest
from interpreter import run
from lexer import LangError

# tests the language features of FitLang 
def test_arithmetic():
    output = []
    run("print 2 + 3 * 4;", output=output.append)
    assert output == ["14"]


def test_variables():
    output = []
    run("let weight = 100; print weight;", output=output.append)
    assert output == ["100"]


def test_exercise():
    output = []
    run('exercise "Squats" 3 sets 10 reps 100 lbs;', output=output.append)
    assert output == ["Squats: 3000 lbs of volume"]



def test_summary():
    output = []
    run('exercise "Squats" 3 sets 10 reps 100 lbs; summary;', output=output.append)
    assert output[-1] == "Total workout volume: 3000 lbs"


def test_boolean():
    output = []
    run("print true and false;", output=output.append)
    assert output == ["false"]


def test_comparison():
    output = []
    run("print 100 >= 50;", output=output.append)
    assert output == ["true"]


def test_short_circuit():
    output = []
    run("print true or (10 / 0);", output=output.append)
    assert output == ["true"]


def test_conditional():
    output = []
    run('if true { print "Heavy"; } else { print "Light"; }', output=output.append)
    assert output == ["Heavy"]


def test_loop():
    output = []
    run("let x = 1; while x <= 3 { print x; let x = x + 1; }", output=output.append)
    assert output == ["1", "2", "3"]

# test how invalid workout values are handled
def test_invalid_workout():
    with pytest.raises(LangError):
        run('exercise "Squats" 0 sets 10 reps 100 lbs;')


def test_invalid_name():
    with pytest.raises(LangError):
        run("exercise 123 3 sets 10 reps 100 lbs;")


def test_undefined_variable():
    with pytest.raises(LangError):
        run("print weight;")


def test_division_by_zero():
    with pytest.raises(LangError):
        run("print 10 / 0;")


def test_syntax_error():
    with pytest.raises(LangError):
        run("print 100")

# Regression Tests
def test_regression_expression():
    output = []
    run("print 100 >= 50 and true;", output=output.append)
    assert output == ["true"]


def test_regression_imports():
    output = []
    run("while false { print 10; }", output=output.append)
    assert output == []


def test_regression_if():
    output = []
    run('if false { print "Heavy"; } else { print "Light"; }',
        output=output.append)
    assert output == ["Light"]