import csv
import datetime
import os
import tempfile
import unittest
from unittest.mock import patch

import main


def make_data(**changes):
    data = {"Balance": 1000.0, "Income": 500.0, "Income date": 28,
            "LastAppliedIncome": "2026-01", "Currency": "€",
            "Monthly": [], "Transactions": []}
    data.update(changes)
    return data


def rent(last, day=5):
    return {"Name": "Rent", "Amount": 200.0, "Day": day, "LastApplied": last}


class MonthlyPayments(unittest.TestCase):
    def check(self, data, year, month, day):
        data["Balance"] = main.checkly(data, datetime.date(year, month, day))
        return data["Balance"]

    def test_expense_waits_for_its_day_and_is_charged_once(self):
        data = make_data(Monthly=[rent("2026-01")])
        self.assertEqual(self.check(data, 2026, 2, 4), 1000)
        self.assertEqual(self.check(data, 2026, 2, 5), 800)
        self.assertEqual(self.check(data, 2026, 2, 20), 800)

    def test_missed_months_are_caught_up_across_new_year(self):
        data = make_data(LastAppliedIncome="2026-02", Monthly=[rent("2025-11", day=25)])
        self.assertEqual(self.check(data, 2026, 2, 3), 600)
        self.assertEqual(data["Monthly"][0]["LastApplied"], "2026-01")

    def test_income_is_added_on_pay_day(self):
        data = make_data()
        self.assertEqual(self.check(data, 2026, 2, 27), 1000)
        self.assertEqual(self.check(data, 2026, 2, 28), 1500)

    def test_day_already_past_at_setup_is_not_counted(self):
        today = datetime.date(2026, 1, 18)
        self.assertEqual(main.FirstApplied(5, today), "2026-01")
        self.assertEqual(main.FirstApplied(25, today), "2025-12")

    def test_old_file_without_last_month(self):
        data = make_data(LastAppliedIncome=None, Monthly=[rent(None)])
        self.assertEqual(self.check(data, 2026, 2, 5), 800)


class Transactions(unittest.TestCase):
    def test_balance_keeps_the_starting_amount(self):
        data = make_data()
        with patch("builtins.input", side_effect=["Lunch", "12.5", "food"]):
            main.AddTransaction(data)
        self.assertEqual(data["Balance"], 987.5)
        with patch("builtins.input", side_effect=["Gift", "50", " Income "]):
            main.AddTransaction(data)
        self.assertEqual(data["Balance"], 1037.5)

    def test_csv_export(self):
        row = {"Name": "Café", "Amount": 2.5, "Type": "food", "Date": "2026-02-01"}
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "out.csv")
            main.ExportCSV(make_data(Transactions=[row]), path)
            with open(path, encoding="utf-8-sig", newline="") as f:
                self.assertEqual(list(csv.DictReader(f))[0]["Name"], "Café")


if __name__ == "__main__":
    unittest.main()
