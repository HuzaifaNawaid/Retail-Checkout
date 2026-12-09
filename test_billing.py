import unittest
from billing import calculate_bill


class TestBilling(unittest.TestCase):
    def test_no_discount(self):
        self.assertEqual(calculate_bill({'Pants': 2}, False)[2], 2400)

    def test_bulk_discount(self):
        self.assertEqual(calculate_bill({'Cold Drink': 5}, False)[2], 675)

    def test_membership_discount(self):
        self.assertEqual(calculate_bill({'Pants': 2}, True)[2], 2280)

    def test_both_discounts(self):
        self.assertEqual(calculate_bill({'Cold Drink': 5}, True)[2], 637.5)

    def test_combined_quantity(self):
        self.assertEqual(calculate_bill({'Pants': 2, 'Cold Drink': 3}, True)[2], 2422.5)


if __name__ == '__main__':
    unittest.main()
