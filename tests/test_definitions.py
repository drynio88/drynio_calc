import json
import unittest
from drynio_calc.definitions import parse, calculate

class DefinitionTests(unittest.TestCase):
    def definition(self):
        return {"schema":1,"fields":[{"id":"watts","label":"Moc","default":48,"min":1,"max":1000,"integer":True}],"outputs":[{"label":"Budżet","expression":{"op":"mul","args":[{"input":"watts"},1.25]}}]}
    def test_calculation(self):
        data = parse(json.dumps(self.definition()).encode())
        self.assertEqual(calculate(data,{"watts":48}),[("Budżet",60)])
        for value in (0,1001,1.5,True,float("nan")):
            with self.assertRaises(ValueError):
                calculate(data,{"watts":value})
    def test_invalid_definition(self):
        for raw in (b'{"schema":1,"schema":1}', b' '*65537, b'['*2000+b']'*2000):
            with self.assertRaises(ValueError):
                parse(raw)
        data = self.definition()
        data["outputs"][0]["expression"] = {"input":"unknown"}
        with self.assertRaises(ValueError):
            parse(json.dumps(data).encode())
