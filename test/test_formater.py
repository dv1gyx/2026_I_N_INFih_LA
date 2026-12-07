import json
import unittest
import xml.etree.ElementTree as ET
from hello_world.formater import (
    JSON,
    PLAIN,
    PLAIN_LO,
    PLAIN_UP,
    XML,
    format_to_json,
    format_to_xml,
    get_formatted,
    plain_text,
    plain_text_lower_case,
    plain_text_upper_case,
)


class TestFormater(unittest.TestCase):
    def setUp(self):
        self.msg = "Hello World!"
        self.name = "Patryk"

    def test_plain_text(self):
        r = plain_text(self.msg, self.name)
        self.assertEqual(f"{self.name} {self.msg}", r)

    def test_plain_uppercase(self):
        r = plain_text_upper_case(self.msg, self.name)
        self.assertEqual(f"{self.name.upper()} {self.msg.upper()}", r)

    def test_plain_lowercase(self):
        r = plain_text_lower_case(self.msg, self.name)
        self.assertEqual(f"{self.name.lower()} {self.msg.lower()}", r)

    def test_format_to_json(self):
        r = format_to_json(self.msg, self.name)
        data = json.loads(r)
        self.assertEqual({"imie": self.name, "msg": self.msg}, data)

    def test_format_to_xml(self):
        r = format_to_xml(self.msg, self.name)
        root = ET.fromstring(r)
        self.assertEqual("greetings", root.tag)
        self.assertEqual(self.name, root.find("name").text)
        self.assertEqual(self.msg, root.find("msg").text)

    def test_get_formatted(self):
        self.assertEqual(
            f"{self.name} {self.msg}",
            get_formatted(self.msg, self.name, PLAIN),
        )
        self.assertEqual(
            f"{self.name.upper()} {self.msg.upper()}",
            get_formatted(self.msg, self.name, PLAIN_UP),
        )
        self.assertEqual(
            f"{self.name.lower()} {self.msg.lower()}",
            get_formatted(self.msg, self.name, PLAIN_LO),
        )
        self.assertEqual(
            {"imie": self.name, "msg": self.msg},
            json.loads(get_formatted(self.msg, self.name, JSON)),
        )
        root = ET.fromstring(get_formatted(self.msg, self.name, XML))
        self.assertEqual(self.name, root.find("name").text)
        self.assertEqual(self.msg, root.find("msg").text)
        self.assertEqual("", get_formatted(self.msg, self.name, "unknown"))
