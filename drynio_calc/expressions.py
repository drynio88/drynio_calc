"""Bounded arithmetic expressions; no Python evaluation or imports from modules."""
import math
import operator

OPS = {"add": operator.add, "sub": operator.sub, "mul": operator.mul, "div": operator.truediv}

def number(value):
    if type(value) not in (int, float):
        raise ValueError("Expected number")
    try:
        result = float(value)
    except OverflowError as exc:
        raise ValueError("Number out of range") from exc
    if not math.isfinite(result):
        raise ValueError("Non-finite number")
    return result

def evaluate(expression, inputs):
    budget = 256
    def visit(node, depth):
        nonlocal budget
        budget -= 1
        if budget < 0 or depth > 16:
            raise ValueError("Expression too complex")
        if type(node) in (int, float):
            return number(node)
        if not isinstance(node, dict):
            raise ValueError("Invalid expression")
        if set(node) == {"input"}:
            key = node["input"]
            if not isinstance(key, str) or key not in inputs:
                raise ValueError("Unknown input")
            return number(inputs[key])
        if set(node) != {"op", "args"}:
            raise ValueError("Invalid operation")
        op, args = node["op"], node["args"]
        if not isinstance(op, str) or op not in OPS or not isinstance(args, list) or len(args) != 2:
            raise ValueError("Unsupported operation")
        try:
            return number(OPS[op](visit(args[0], depth+1), visit(args[1], depth+1)))
        except (ZeroDivisionError, OverflowError) as exc:
            raise ValueError("Invalid arithmetic") from exc
    return visit(expression, 0)
