"""CSV file writer module"""

import csv
from pathlib import Path
from typing import List, Dict, Any


def write_csv(file_path: str, rows: List[Dict[str, Any]], overwrite: bool = True) -> None:
    """
    Write rows to a CSV file.
    
    Args:
        file_path: Path to output CSV file
        rows: List of dictionaries to write
        overwrite: Whether to overwrite existing file
        
    Raises:
        ValueError: If file exists and overwrite is False
        ValueError: If rows is empty
    """
    path = Path(file_path)
    
    if path.exists() and not overwrite:
        raise ValueError(f"File already exists: {file_path}. Set overwrite=True to replace.")
    
    if not rows:
        raise ValueError("Cannot write empty list of rows")
    
    # Ensure parent directory exists
    path.parent.mkdir(parents=True, exist_ok=True)
    
    # Get fieldnames from first row
    fieldnames = list(rows[0].keys())
    
    try:
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except Exception as e:
        raise ValueError(f"Error writing CSV file: {str(e)}")


def write_validation_report(file_path: str, results, rows: List[Dict[str, Any]]) -> None:
    """
    Write validation report showing invalid rows and their errors.
    
    Args:
        file_path: Path to output report file
        results: List of ValidationResult objects
        rows: Original rows (for context)
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(path, 'w', encoding='utf-8') as f:
        invalid_results = [r for r in results if not r.is_valid]
        
        f.write("Validation Report\n")
        f.write("=================\n\n")
        f.write(f"Total rows validated: {len(results)}\n")
        f.write(f"Valid rows: {len(results) - len(invalid_results)}\n")
        f.write(f"Invalid rows: {len(invalid_results)}\n\n")
        
        if invalid_results:
            f.write("Invalid Rows Details:\n")
            f.write("-" * 80 + "\n")
            
            for result in invalid_results:
                f.write(f"\nRow {result.row_index}:\n")
                if result.row_index < len(rows):
                    f.write(f"  Data: {rows[result.row_index]}\n")
                f.write(f"  Errors:\n")
                for error in result.errors:
                    f.write(f"    - {error}\n")
        else:
            f.write("All rows are valid!\n")
