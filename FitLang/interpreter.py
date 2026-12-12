"""Interpreter: walks the tree.  One case per node class."""
from ast_nodes import BinOp, Let, Num, Print, Var, String, Exercise, Summary, Bool, UnaryOp, If, While
from lexer import LangError
from parser import parse


def evaluate(node, env):
    """Return the value of an expression node."""
    if isinstance(node, Num):
        return node.value
    # Returns the value of a string inside the node
    if isinstance(node, String):
        return node.value
    if isinstance(node, Bool):
        return node.value
    if isinstance(node, UnaryOp):
        return not evaluate(node.operand, env)
    if isinstance(node, Var):
        if node.name not in env:
            raise LangError("Runtime", f"undefined variable {node.name!r}", node.line, node.col)
        return env[node.name]
    if isinstance(node, BinOp):
        left = evaluate(node.left, env)
    # this only evaluates the left side first and then the right if needed
        if node.op =="and":
            return bool(left) and bool(evaluate(node.right, env))
        if node.op =="or":
            return bool(left) or bool(evaluate(node.right, env))
        right = evaluate(node.right, env)
    # compares the left and right values
        if node.op == "==":
            return left == right
        if node.op == "!=":
            return left != right
        if node.op == ">":
            return left > right
        if node.op == "<":
            return left < right
        if node.op == ">=":
            return left >= right
        if node.op == "<=":
            return left <= right
        if node.op == "+":
            return left + right
        if node.op == "-":
            return left - right
        if node.op == "*":
            return left * right
        if right == 0:
            raise LangError("Runtime", "division by zero", node.line, node.col)
        return left / right 
    raise TypeError(f"no evaluate case for {type(node).__name__}")

def execute(node, env, output=print):
    """Run one statement node."""
    if isinstance(node, Let):
        env[node.name] = evaluate(node.value, env)

    elif isinstance(node, Print):
        output(show(evaluate(node.value, env)))

# performs any calculations related to the workout
    elif isinstance(node, Exercise):
        name = evaluate(node.name, env)
        sets = evaluate(node.sets, env)
        reps = evaluate(node.reps, env)
        weight = evaluate(node.weight, env)

#checks if any workout values are invalid
        if not isinstance(name, str):
            raise LangError("Runtime", "Exercise name must be a string", node.line, node.col)

        if not all(isinstance(v, (int, float)) for v in (sets, reps, weight)):
            raise LangError("Runtime", "Workout values must be numbers", node.line, node.col)

        if sets <= 0 or reps <= 0 or weight < 0:
            raise LangError("Runtime", "Invalid workout values", node.line, node.col)
# calculates the total exercise volume and stores it
        volume = sets * reps * weight
        env.setdefault("@workout", []).append(volume)
        output(f"{name}: {show(volume)} lbs of volume")

# adds the volume of each exercise to the total workout volume
    elif isinstance(node, Summary):
        total = sum(env.get("@workout", []))
        output(f"Total workout volume: {show(total)} lbs")

# executes the if statement based on the condition
    elif isinstance(node, If):
        if evaluate(node.condition, env):
            for stmt in node.then_body:
                execute(stmt, env, output)
        else:
            for stmt in node.else_body:
                execute(stmt, env, output)

# repeats the loop as long as the condition is true
    elif isinstance(node, While):
        while evaluate(node.condition, env):
            for stmt in node.body:
                execute(stmt, env, output)
# if none of the above cases match, raise an error
    else:
        raise TypeError(f"no execute case for {type(node).__name__}")


def show(value):
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def run(source, env=None, output=print):
    """Parse source and run it.  Pass an env to keep variables between calls, as the REPL does."""
    env = {} if env is None else env
    for stmt in parse(source):
        execute(stmt, env, output)
