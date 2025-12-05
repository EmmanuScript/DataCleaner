"""Setup script to create sample data for testing"""

import csv
from pathlib import Path


def create_sample_csv():
    """Create a sample CSV file with various data quality issues"""
    
    # Create data directory if it doesn't exist
    data_dir = Path("data")
    data_dir.mkdir(exist_ok=True)
    
    # Sample data with various issues:
    # - Empty rows
    # - Whitespace issues
    # - Inconsistent formatting
    # - Invalid emails
    # - Non-numeric ages
    sample_data = [
        ["Name", "Email", "Age", "City"],
        ["  John Doe  ", "john@example.com", "28", "  New York  "],
        ["", "", "", ""],  # Empty row
        ["Jane Smith", "jane@example.com", "34", "Los Angeles"],
        ["Bob Johnson", "invalid-email", "45", "Chicago"],
        ["  Alice Brown  ", "alice@example.com", "  ", "Boston"],
        [" ", " ", " ", " "],  # Whitespace-only row
        ["Charlie Davis", "charlie@example.com", "not_a_number", "Seattle"],
        ["Eve Wilson", "eve@example.com", "29", "Austin"],
        ["", "frank@example.com", "31", "Denver"],  # Missing name
        ["Grace Lee", "grace@example.com", "26", "Miami"],
    ]
    
    output_path = data_dir / "sample.csv"
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(sample_data)
    
    print(f"✓ Created sample CSV file: {output_path}")
    print(f"  Total rows: {len(sample_data) - 1}")
    print()
    print("Sample data includes:")
    print("  - Empty rows")
    print("  - Rows with only whitespace")
    print("  - Whitespace around values")
    print("  - Invalid email addresses")
    print("  - Non-numeric age values")
    print("  - Missing required fields")


if __name__ == "__main__":
    create_sample_csv()
