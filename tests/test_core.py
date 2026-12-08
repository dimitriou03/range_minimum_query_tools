import unittest

from range_minimum_query_tools import RangeMinimumQuery


class TestRangeMinimumQuery(unittest.TestCase):
    def test_single_element(self):
        rmq = RangeMinimumQuery([42.0])
        self.assertEqual(rmq.query(0, 1), 42.0)

    def test_simple_array(self):
        rmq = RangeMinimumQuery([3.0, 1.0, 4.0, 1.0, 5.0, 9.0, 2.0, 6.0])
        self.assertEqual(rmq.query(0, 8), 1.0)
        self.assertEqual(rmq.query(1, 4), 1.0)
        self.assertEqual(rmq.query(2, 3), 4.0)
        self.assertEqual(rmq.query(6, 8), 2.0)
        self.assertEqual(rmq.query(0, 1), 3.0)

    def test_all_equal(self):
        rmq = RangeMinimumQuery([7.0, 7.0, 7.0, 7.0])
        self.assertEqual(rmq.query(0, 4), 7.0)
        self.assertEqual(rmq.query(1, 3), 7.0)

    def test_strictly_increasing(self):
        rmq = RangeMinimumQuery([1.0, 2.0, 3.0, 4.0, 5.0])
        self.assertEqual(rmq.query(0, 5), 1.0)
        self.assertEqual(rmq.query(2, 5), 3.0)
        self.assertEqual(rmq.query(4, 5), 5.0)

    def test_strictly_decreasing(self):
        rmq = RangeMinimumQuery([5.0, 4.0, 3.0, 2.0, 1.0])
        self.assertEqual(rmq.query(0, 5), 1.0)
        self.assertEqual(rmq.query(0, 2), 4.0)
        self.assertEqual(rmq.query(3, 5), 1.0)

    def test_negative_values(self):
        rmq = RangeMinimumQuery([-3.0, -1.0, -4.0, -1.5])
        self.assertEqual(rmq.query(0, 4), -4.0)
        self.assertEqual(rmq.query(0, 2), -3.0)
        self.assertEqual(rmq.query(2, 4), -4.0)

    def test_empty_array(self):
        rmq = RangeMinimumQuery([])
        self.assertEqual(len(rmq), 0)
        with self.assertRaises(ValueError):
            rmq.query(0, 0)

    def test_invalid_interval(self):
        rmq = RangeMinimumQuery([1.0, 2.0, 3.0])
        with self.assertRaises(IndexError):
            rmq.query(0, 0)
        with self.assertRaises(IndexError):
            rmq.query(1, 0)
        with self.assertRaises(IndexError):
            rmq.query(-1, 2)
        with self.assertRaises(IndexError):
            rmq.query(0, 4)

    def test_copied_input_is_not_aliased(self):
        data = [3.0, 1.0, 4.0]
        rmq = RangeMinimumQuery(data)
        data[1] = 99.0
        self.assertEqual(rmq.query(0, 3), 1.0)

    def test_len_and_repr(self):
        rmq = RangeMinimumQuery([2.0, 1.0])
        self.assertEqual(len(rmq), 2)
        self.assertEqual(repr(rmq), "RangeMinimumQuery([2.0, 1.0])")

    def test_repeated_queries_are_stable(self):
        rmq = RangeMinimumQuery([4.0, 2.0, 8.0, 1.0, 9.0, 3.0])
        for _ in range(5):
            self.assertEqual(rmq.query(1, 4), 1.0)
            self.assertEqual(rmq.query(0, 6), 1.0)
            self.assertEqual(rmq.query(4, 6), 3.0)


if __name__ == "__main__":
    unittest.main()
