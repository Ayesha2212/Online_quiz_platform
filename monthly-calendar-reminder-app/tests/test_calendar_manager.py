import unittest
from src.calendar_manager import CalendarManager

class TestCalendarManager(unittest.TestCase):

    def setUp(self):
        self.calendar_manager = CalendarManager()

    def test_get_days_in_month(self):
        # Test for a month with 31 days
        self.assertEqual(self.calendar_manager.get_days_in_month(2023, 1), 31)
        # Test for a month with 30 days
        self.assertEqual(self.calendar_manager.get_days_in_month(2023, 4), 30)
        # Test for February in a leap year
        self.assertEqual(self.calendar_manager.get_days_in_month(2020, 2), 29)
        # Test for February in a non-leap year
        self.assertEqual(self.calendar_manager.get_days_in_month(2023, 2), 28)

    def test_display_calendar(self):
        # Test the display_calendar method for a specific month and year
        calendar_data = self.calendar_manager.display_calendar(2023, 1)
        self.assertIsInstance(calendar_data, list)
        self.assertEqual(calendar_data[0][-1], 1)
        self.assertEqual(calendar_data[-1][0], 30)


if __name__ == '__main__':
    unittest.main()
