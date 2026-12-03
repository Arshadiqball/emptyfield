import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import formstop

class FormStopTests(unittest.TestCase):
    def test_receipt_and_not_submitted(self):
        result = formstop.fill({"name": "Ada", "city": "Lisbon"})
        self.assertFalse(result["submitted"])
        self.assertEqual(result["receipt"][0], {"field": "name", "value": "Ada"})

    def test_submit_field_rejected(self):
        with self.assertRaises(RuntimeError):
            formstop.fill({"name": "Ada", "submit": "yes"})

    def test_empty_fields_rejected(self):
        with self.assertRaises(ValueError):
            formstop.fill({})

    def test_blank_field_name_rejected(self):
        with self.assertRaises(ValueError):
            formstop.fill({" ": "Ada"})

if __name__ == "__main__":
    unittest.main()
