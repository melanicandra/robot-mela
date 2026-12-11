
import unittest
from firmware.pid import PID


class TestPID(unittest.TestCase):

    def test_zero_error(self):
        pid = PID(2.0, 0.5, 0.1)

        output = pid.update(50, 50, 0.1)

        self.assertEqual(output, 0)

    def test_positive_saturation(self):
        pid = PID(2.0, 0.5, 0.1)

        output = pid.update(1000, 0, 0.1)

        self.assertEqual(output, 100)

    def test_negative_saturation(self):
        pid = PID(2.0, 0.5, 0.1)

        output = pid.update(-1000, 0, 0.1)

        self.assertEqual(output, -100)

    def test_anti_windup(self):
        pid = PID(2.0, 0.5, 0.1)

        for _ in range(100):
            pid.update(1000, 0, 0.1)

        self.assertEqual(pid.integral, 0)

    def test_invalid_dt(self):
        pid = PID(2.0, 0.5, 0.1)

        with self.assertRaises(ValueError):
            pid.update(50, 0, 0)


if __name__ == "__main__":
    unittest.main()
