"""Tests for CSV reader module"""

import unittest
import tempfile
from pathlib import Path
from src.reader import read_csv


class TestCSVReader(unittest.TestCase):
    """Test cases for read_csv function"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up test files"""
        import shutil
        shutil.rmtree(self.temp_dir)
    
    def test_read_valid_csv(self):
        """Test reading a valid CSV file"""
        # Create a test CSV
        csv_path = Path(self.temp_dir) / "test.csv"
        with open(csv_path, 'w') as f:
            f.write("name,age\n")
            f.write("John,30\n")
            f.write("Jane,25\n")
        
        # Read and verify
        rows = read_csv(str(csv_path))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["name"], "John")
        self.assertEqual(rows[0]["age"], "30")
    
    def test_file_not_found(self):
        """Test error when file doesn't exist"""
        with self.assertRaises(FileNotFoundError):
            read_csv("/nonexistent/file.csv")
    
    def test_non_csv_file(self):
        """Test error when file is not CSV"""
        # Create a non-CSV file
        txt_path = Path(self.temp_dir) / "test.txt"
        txt_path.write_text("test")
        
        with self.assertRaises(ValueError):
            read_csv(str(txt_path))
    
    def test_empty_csv(self):
        """Test reading an empty CSV (header only)"""
        csv_path = Path(self.temp_dir) / "empty.csv"
        with open(csv_path, 'w') as f:
            f.write("name,age\n")
        
        rows = read_csv(str(csv_path))
        self.assertEqual(len(rows), 0)


if __name__ == "__main__":
    unittest.main()
