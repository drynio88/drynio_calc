import unittest
from drynio_calc.expressions import evaluate

class ExpressionTests(unittest.TestCase):
    def test_arithmetic(self):
        expr = {"op":"mul","args":[{"input":"watts"}, {"op":"add","args":[1,0.25]}]}
        self.assertEqual(evaluate(expr, {"watts":48}), 60)
    def test_rejections(self):
        for expr in (True, float("inf"), {"input":"missing"}, {"op":"exec","args":[1,2]}, {"op":"div","args":[1,0]}, {"op":"mul","args":[1e308,1e308]}, {"op":[],"args":[1,2]}):
            with self.subTest(expr=expr), self.assertRaises(ValueError):
                evaluate(expr, {})
    def test_depth(self):
        expr = 1
        for _ in range(20):
            expr = {"op":"add","args":[expr,1]}
        with self.assertRaises(ValueError):
            evaluate(expr,{})
