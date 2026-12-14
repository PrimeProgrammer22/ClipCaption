"""Small API tests. Install requirements.txt and run: python -m unittest test_app"""
import unittest
from unittest.mock import patch
import app as module

class ClipCaptionTests(unittest.TestCase):
    def setUp(self):
        module.app.config['TESTING'] = True
        self.client = module.app.test_client()

    def test_home_loads(self):
        self.assertEqual(self.client.get('/').status_code, 200)

    def test_transcribe_requires_file(self):
        response = self.client.post('/api/transcribe')
        self.assertEqual(response.status_code, 400)

    def test_srt_export(self):
        response = self.client.post('/api/srt', json={'segments':[{'start':0.5,'end':1.25,'text':'Hello world'}]})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'00:00:00,500 --> 00:00:01,250', response.data)
        self.assertIn(b'Hello world', response.data)

if __name__ == '__main__':
    unittest.main()
