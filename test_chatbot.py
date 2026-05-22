import unittest
from chatbot import get_response

class TestChatbot(unittest.TestCase):

    def test_greeting(self):
        reply = get_response("hello")
        self.assertIsInstance(reply, str)
        self.assertGreater(len(reply), 0)

    def test_farewell(self):
        reply = get_response("bye")
        self.assertIsInstance(reply, str)

    def test_time_response(self):
        reply = get_response("what time is it")
        self.assertIn("time", reply.lower())

    def test_date_response(self):
        reply = get_response("what is today's date")
        self.assertIn("today", reply.lower())

    def test_joke(self):
        reply = get_response("tell me a joke")
        self.assertIsInstance(reply, str)

    def test_unknown_input(self):
        reply = get_response("xyzzy abc 12345")
        self.assertIsInstance(reply, str)
        self.assertGreater(len(reply), 0)

    def test_empty_input_handling(self):
        reply = get_response("   ")
        # Should return a default reply (not crash)
        self.assertIsInstance(reply, str)

if __name__ == "__main__":
    unittest.main()
