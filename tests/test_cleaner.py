"""Tests for CSV cleaner module"""

import unittest
from src.cleaner import (
    is_empty_row,
    remove_empty_rows,
    trim_whitespace,
    normalize_column_names,
    convert_to_lowercase,
    apply_cleaning_pipeline
)


class TestCleaner(unittest.TestCase):
    """Test cases for cleaner functions"""
    
    def test_is_empty_row_with_empty_dict(self):
        """Test empty row detection with empty dict"""
        self.assertTrue(is_empty_row({}))
    
    def test_is_empty_row_with_none_values(self):
        """Test empty row detection with None values"""
        self.assertTrue(is_empty_row({"name": None, "age": None}))
    
    def test_is_empty_row_with_empty_strings(self):
        """Test empty row detection with empty strings"""
        self.assertTrue(is_empty_row({"name": "", "age": ""}))
    
    def test_is_empty_row_with_whitespace(self):
        """Test empty row detection with whitespace-only strings"""
        self.assertTrue(is_empty_row({"name": "   ", "age": "\t"}))
    
    def test_is_empty_row_with_data(self):
        """Test empty row detection with actual data"""
        self.assertFalse(is_empty_row({"name": "John", "age": "30"}))
    
    def test_remove_empty_rows(self):
        """Test removing empty rows"""
        rows = [
            {"name": "John", "age": "30"},
            {"name": "", "age": ""},
            {"name": "Jane", "age": "25"},
            {"name": "   ", "age": None}
        ]
        result = remove_empty_rows(rows)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["name"], "John")
        self.assertEqual(result[1]["name"], "Jane")
    
    def test_trim_whitespace(self):
        """Test whitespace trimming"""
        rows = [
            {"name": "  John  ", "age": "30"},
            {"name": "Jane", "age": "  25  "}
        ]
        result = trim_whitespace(rows)
        self.assertEqual(result[0]["name"], "John")
        self.assertEqual(result[1]["age"], "25")
    
    def test_normalize_column_names(self):
        """Test column name normalization"""
        rows = [
            {"First Name": "John", "Email Address": "john@example.com"},
            {"First Name": "Jane", "Email Address": "jane@example.com"}
        ]
        result, mapping = normalize_column_names(rows)
        self.assertIn("first_name", result[0])
        self.assertIn("email_address", result[0])
        self.assertEqual(mapping["First Name"], "first_name")
    
    def test_convert_to_lowercase(self):
        """Test lowercase conversion"""
        rows = [
            {"name": "John", "city": "NEW YORK"},
            {"name": "Jane", "city": "LOS ANGELES"}
        ]
        result = convert_to_lowercase(rows, columns=["city"])
        self.assertEqual(result[0]["name"], "John")  # Unchanged
        self.assertEqual(result[0]["city"], "new york")  # Changed
    
    def test_apply_cleaning_pipeline(self):
        """Test complete cleaning pipeline"""
        rows = [
            {"  Name  ": "  John  ", "Email": "john@example.com"},
            {"  Name  ": "", "Email": ""},
            {"  Name  ": "Jane", "Email": "jane@example.com"}
        ]
        result = apply_cleaning_pipeline(rows)
        
        # Should have 2 rows (one empty removed)
        self.assertEqual(len(result), 2)
        
        # Column names should be normalized
        self.assertIn("name", result[0])
        self.assertNotIn("  Name  ", result[0])
        
        # Whitespace should be trimmed
        self.assertEqual(result[0]["name"], "John")


if __name__ == "__main__":
    unittest.main()
