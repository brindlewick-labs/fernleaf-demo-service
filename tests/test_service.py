import unittest

from service import cache, payments, queue


class ServiceTest(unittest.TestCase):
    def test_pool_share(self):
        self.assertEqual(cache.pool_in_use(25, 50), 0.5)

    def test_known_schema(self):
        self.assertTrue(queue.accept({"schema": 2}))

    def test_unknown_schema(self):
        self.assertFalse(queue.accept({"schema": 9}))

    def test_retry_limit(self):
        self.assertFalse(payments.may_retry(2))


if __name__ == "__main__":
    unittest.main()
