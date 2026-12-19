import unittest

from motion import passed, speed


class TestMotion(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(speed(0), 0.2)

    def test_brake(self):
        self.assertAlmostEqual(speed(0.95), 0.1)

    def test_stop(self):
        self.assertEqual(speed(0.99), 0)
        self.assertEqual(speed(1.1), 0)

    def test_sensor(self):
        for x in (float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                speed(x)

    def test_reject(self):
        self.assertFalse(passed(0, 0, 10))
        self.assertFalse(passed(1, 0.1, 8))
        self.assertFalse(passed(1, 0, 16))

    def test_model(self):
        x = 0.0
        for tick in range(1, 1501):
            v = speed(x)
            if v == 0:
                break
            x += v * 0.01
        self.assertTrue(passed(x, 0, tick * 0.01))
        self.assertEqual(speed(x), 0)
