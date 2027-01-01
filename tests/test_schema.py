import unittest

from service import queue


class SchemaTest(unittest.TestCase):
    def test_refuse_reason(self):
        self.assertEqual(queue.accept({"schema": 9}), "unknown schema version")
