"""Automated tests for the Smart Library Management System (Section 7 test cases)."""
import io
import os
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import library_system as ls  # noqa: E402


def run(func, *inputs):
    """Run a function with scripted keyboard input and return what it printed."""
    out = io.StringIO()
    with patch("builtins.input", side_effect=list(inputs)), redirect_stdout(out):
        func()
    return out.getvalue()


class LibraryTests(unittest.TestCase):
    def setUp(self):
        ls.library.clear()

    def add(self, bid="B101", title="Python Programming", author="R. Nair", copies="3"):
        return run(ls.add_book, bid, title, author, copies)

    def test_01_add_new_book(self):
        out = self.add()
        self.assertIn("added successfully", out)
        self.assertEqual(ls.library[0]["available_copies"], 3)

    def test_02_add_duplicate_id(self):
        self.add()
        out = run(ls.add_book, "B101")
        self.assertIn("already exists", out)
        self.assertEqual(len(ls.library), 1)

    def test_03_add_invalid_copies(self):
        out = self.add(copies="abc")
        self.assertIn("valid whole number", out)
        self.assertEqual(len(ls.library), 0)

    def test_03b_add_zero_or_negative_copies(self):
        self.assertIn("positive integer", self.add(copies="0"))
        self.assertIn("positive integer", self.add(copies="-2"))
        self.assertEqual(len(ls.library), 0)

    def test_03c_add_empty_id(self):
        self.assertIn("cannot be empty", run(ls.add_book, "  "))

    def test_04_display_all_books(self):
        self.add()
        out = run(ls.display_books)
        self.assertIn("Title", out)
        self.assertIn("Python Programming", out)

    def test_04b_display_empty(self):
        self.assertIn("No books available", run(ls.display_books))

    def test_05_search_existing(self):
        self.add()
        self.assertIn("B101", run(ls.search_book, "Python"))
        self.assertIn("B101", run(ls.search_book, "b101"))

    def test_06_search_missing(self):
        self.add()
        self.assertIn("No matching book found", run(ls.search_book, "Chemistry"))

    def test_07_issue_available(self):
        self.add()
        out = run(ls.issue_book, "B101")
        self.assertIn("Available copies now: 2", out)
        self.assertEqual(ls.library[0]["available_copies"], 2)

    def test_08_issue_out_of_stock(self):
        self.add(copies="1")
        run(ls.issue_book, "B101")
        out = run(ls.issue_book, "B101")
        self.assertIn("out of stock", out)
        self.assertEqual(ls.library[0]["available_copies"], 0)

    def test_08b_issue_unknown_id(self):
        self.assertIn("not found", run(ls.issue_book, "X999"))

    def test_09_return_book(self):
        self.add()
        run(ls.issue_book, "B101")
        out = run(ls.return_book, "B101")
        self.assertIn("Available copies now: 3", out)

    def test_10_return_all_present(self):
        self.add(bid="B102", title="Data Structures")
        out = run(ls.return_book, "B102")
        self.assertIn("already in the library", out)
        self.assertEqual(ls.library[0]["available_copies"], 3)

    def test_11_invalid_menu_choice(self):
        out = run(ls.main, "9", "6")
        self.assertIn("Invalid choice", out)
        self.assertEqual(out.count("SMART LIBRARY MANAGEMENT SYSTEM ="), 2)

    def test_12_exit(self):
        self.assertIn("Goodbye", run(ls.main, "6"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
