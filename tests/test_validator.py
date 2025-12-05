"""Tests for validator module"""

import unittest
from src.validator import Validator


class TestValidator(unittest.TestCase):
    """Test cases for Validator class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.validator = Validator()
    
    def test_required_field_valid(self):
        """Test required field validation with valid data"""
        self.validator.add_required_field("name")
        
        result = self.validator.validate_row({"name": "John"}, 0)
        self.assertTrue(result.is_valid)
        self.assertEqual(len(result.errors), 0)
    
    def test_required_field_invalid_empty(self):
        """Test required field validation with empty value"""
        self.validator.add_required_field("name")
        
        result = self.validator.validate_row({"name": ""}, 0)
        self.assertFalse(result.is_valid)
        self.assertEqual(len(result.errors), 1)
    
    def test_required_field_invalid_none(self):
        """Test required field validation with None value"""
        self.validator.add_required_field("name")
        
        result = self.validator.validate_row({"name": None}, 0)
        self.assertFalse(result.is_valid)
        self.assertEqual(len(result.errors), 1)
    
    def test_numeric_field_valid(self):
        """Test numeric field validation with valid number"""
        self.validator.add_numeric_field("age")
        
        result = self.validator.validate_row({"age": "30"}, 0)
        self.assertTrue(result.is_valid)
    
    def test_numeric_field_invalid(self):
        """Test numeric field validation with non-numeric value"""
        self.validator.add_numeric_field("age")
        
        result = self.validator.validate_row({"age": "not_a_number"}, 0)
        self.assertFalse(result.is_valid)
    
    def test_numeric_field_float(self):
        """Test numeric field validation with float"""
        self.validator.add_numeric_field("price")
        
        result = self.validator.validate_row({"price": "19.99"}, 0)
        self.assertTrue(result.is_valid)
    
    def test_email_field_valid(self):
        """Test email field validation with valid email"""
        self.validator.add_email_field("email")
        
        result = self.validator.validate_row({"email": "test@example.com"}, 0)
        self.assertTrue(result.is_valid)
    
    def test_email_field_invalid(self):
        """Test email field validation with invalid email"""
        self.validator.add_email_field("email")
        
        result = self.validator.validate_row({"email": "invalid-email"}, 0)
        self.assertFalse(result.is_valid)
    
    def test_length_rule_valid(self):
        """Test length rule with valid length"""
        self.validator.add_length_rule("username", min_length=3, max_length=20)
        
        result = self.validator.validate_row({"username": "john123"}, 0)
        self.assertTrue(result.is_valid)
    
    def test_length_rule_too_short(self):
        """Test length rule with value too short"""
        self.validator.add_length_rule("username", min_length=3)
        
        result = self.validator.validate_row({"username": "ab"}, 0)
        self.assertFalse(result.is_valid)
    
    def test_length_rule_too_long(self):
        """Test length rule with value too long"""
        self.validator.add_length_rule("username", max_length=5)
        
        result = self.validator.validate_row({"username": "toolongname"}, 0)
        self.assertFalse(result.is_valid)
    
    def test_validate_rows(self):
        """Test validating multiple rows"""
        self.validator.add_required_field("name")
        self.validator.add_numeric_field("age")
        
        rows = [
            {"name": "John", "age": "30"},
            {"name": "", "age": "25"},
            {"name": "Jane", "age": "not_a_number"}
        ]
        
        results = self.validator.validate_rows(rows)
        self.assertEqual(len(results), 3)
        self.assertTrue(results[0].is_valid)
        self.assertFalse(results[1].is_valid)
        self.assertFalse(results[2].is_valid)
    
    def test_get_invalid_rows(self):
        """Test filtering invalid rows"""
        self.validator.add_required_field("name")
        
        rows = [
            {"name": "John"},
            {"name": ""},
            {"name": "Jane"}
        ]
        
        results = self.validator.validate_rows(rows)
        invalid = self.validator.get_invalid_rows(results)
        
        self.assertEqual(len(invalid), 1)
        self.assertEqual(invalid[0].row_index, 1)
    
    def test_get_valid_rows(self):
        """Test filtering valid rows"""
        self.validator.add_required_field("name")
        
        rows = [
            {"name": "John"},
            {"name": ""},
            {"name": "Jane"}
        ]
        
        results = self.validator.validate_rows(rows)
        valid = self.validator.get_valid_rows(results)
        
        self.assertEqual(len(valid), 2)


if __name__ == "__main__":
    unittest.main()
