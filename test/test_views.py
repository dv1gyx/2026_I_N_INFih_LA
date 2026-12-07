import json
import unittest
import xml.etree.ElementTree as ET
from hello_world import app
from hello_world.formater import SUPPORTED
from hello_world.views import moje_imie, msg


class FlaskrTestCase(unittest.TestCase):
    def setUp(self):
        app.config['TESTING'] = True
        self.app = app.test_client()

    def test_outputs(self):
        rv = self.app.get('/outputs')
        s = str(rv.data)
        ','.join(SUPPORTED) in s

    def test_msg_with_output_json(self):
        rv = self.app.get('/?output=json')
        data = json.loads(rv.data.decode('utf-8'))
        self.assertEqual({"imie": moje_imie, "msg": msg}, data)

    def test_msg_with_output_xml(self):
        rv = self.app.get('/?output=xml')
        root = ET.fromstring(rv.data.decode('utf-8'))
        self.assertEqual("greetings", root.tag)
        self.assertEqual(moje_imie, root.find("name").text)
        self.assertEqual(msg, root.find("msg").text)

    def test_msg_with_custom_name(self):
        rv = self.app.get('/?name=apolonia&output=json')
        data = json.loads(rv.data.decode('utf-8'))
        self.assertEqual({"imie": "apolonia", "msg": msg}, data)
