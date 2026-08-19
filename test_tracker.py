import csv
import os
import pytest
import tracker  # Change this to your file's exact name if it isn't tracker.py

@pytest.fixture(autouse=True)
def setup_test_environment(monkeypatch, tmp_path):
    """
    Automatically creates a temporary test folder and routes all file operations
    to 'test_tracker.csv' so your actual project file doesn't get modified.
    """
    test_csv = tmp_path / "test_tracker.csv"
    
    # Crucial Fix: Pre-write headers into the test file so DictReader doesn't fail with KeyErrors
    with open(test_csv, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "category", "amount", "description"])
        writer.writeheader()
    
    # Save a reference to the original function to prevent infinite loops
    original_exists = os.path.exists
    
    # Safely override it using the original reference for other system files
    monkeypatch.setattr(os.path, "exists", lambda path: test_csv.exists() if path == "tracker.csv" else original_exists(path))
    
    # Safely mock built-in open() to redirect 'tracker.csv' calls to our temporary path
    original_open = open
    def mock_open(file, *args, **kwargs):
        if file == "tracker.csv":
            return original_open(test_csv, *args, **kwargs)
        return original_open(file, *args, **kwargs)
    
    monkeypatch.setattr("builtins.open", mock_open)
    return test_csv


def test_initialization_creates_file():
    """Verifies that the file check returns True since fixture sets it up."""
    assert os.path.exists("tracker.csv")


def test_add_expense(monkeypatch):
    """Tests adding a valid expense row into the tracking file."""
    user_inputs = iter(["45.50", "Food", "2026-08-19", "Lunch out"])
    monkeypatch.setattr("builtins.input", lambda _: next(user_inputs))
    
    tracker.add()
    
    expenses = tracker.view(0)
    assert len(expenses) == 1
    assert expenses[0]["Category"] == "Food"
    assert float(expenses[0]["Amount"]) == 45.50
    assert expenses[0]["Description"] == "Lunch out"


def test_add_expense_handles_negative_values(monkeypatch):
    """Tests that negative inputs loop until a valid positive string is submitted."""
    user_inputs = iter(["-10.00", "20.00", "Utilities", "2026-08-19", "Electric Bill"])
    monkeypatch.setattr("builtins.input", lambda _: next(user_inputs))
    
    tracker.add()
    
    expenses = tracker.view(0)
    assert float(expenses[0]["Amount"]) == 20.00


def test_view_empty_message(capsys):
    """Checks that selecting view options while empty safely triggers a warning message."""
    result = tracker.view(1)
    captured = capsys.readouterr()
    assert result is None
    assert "No expenses" in captured.out


def test_total_exp_calculation(monkeypatch, capsys):
    """Ensures total expenditures accurately sum up values dynamically."""
    inputs_1 = iter(["15.00", "Books", "2026-08-19", "Novel"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_1))
    tracker.add()
    
    inputs_2 = iter(["30.50", "Books", "2026-08-19", "Magazine"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_2))
    tracker.add()
    
    tracker.totalexp()
    captured = capsys.readouterr()
    assert "Total spent: 45.5" in captured.out


def test_viewcat_aggregates_properly(monkeypatch, capsys):
    """Verifies data types inside viewcat cluster matching parameters seamlessly."""
    inputs_1 = iter(["10.00", "Transport", "2026-08-19", "Bus"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_1))
    tracker.add()
    
    inputs_2 = iter(["15.00", "Transport", "2026-08-19", "Taxi"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_2))
    tracker.add()
    
    tracker.viewcat()
    captured = capsys.readouterr()
    assert "Category: Transport Total: 25.0" in captured.out


def test_delete_expense_flow(monkeypatch):
    """Verifies running selection targets the chosen row identity key for drops."""
    inputs_add = iter(["5.00", "Snacks", "2026-08-19", "Candy"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs_add))
    tracker.add()
    
    # Pass 1 to target the item, then 6 to break when it re-calls the core display loops
    user_inputs = iter(["1", "6"])
    monkeypatch.setattr("builtins.input", lambda _: next(user_inputs))
    tracker.delete()
    
    assert tracker.view(0) is None


def test_main_menu_exit(monkeypatch):
    """Confirms processing option 6 breaks user loop flow safely."""
    monkeypatch.setattr("builtins.input", lambda _: "6")
    tracker.main()
