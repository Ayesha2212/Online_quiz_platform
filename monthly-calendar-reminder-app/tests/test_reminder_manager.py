import unittest
from src.reminder_manager import ReminderManager
from datetime import datetime

class TestReminderManager(unittest.TestCase):

    def setUp(self):
        self.reminder_manager = ReminderManager()

    def test_add_reminder(self):
        date = datetime(2023, 10, 15).date()
        reminder = "Doctor's appointment"
        self.reminder_manager.add_reminder(date, reminder)
        self.assertIn(reminder, self.reminder_manager.get_reminders(date))

    def test_get_reminders(self):
        date = datetime(2023, 10, 16).date()
        reminder1 = "Meeting with team"
        reminder2 = "Grocery shopping"
        self.reminder_manager.add_reminder(date, reminder1)
        self.reminder_manager.add_reminder(date, reminder2)
        reminders = self.reminder_manager.get_reminders(date)
        self.assertEqual(len(reminders), 2)
        self.assertIn(reminder1, reminders)
        self.assertIn(reminder2, reminders)

    def test_get_reminders_no_reminders(self):
        date = datetime(2023, 10, 17).date()
        reminders = self.reminder_manager.get_reminders(date)
        self.assertEqual(reminders, [])

if __name__ == '__main__':
    unittest.main()