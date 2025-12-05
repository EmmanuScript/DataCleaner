"""CSV file reader module"""

import csv
from pathlib import Path
from typing import List, Dict, Any


def read_csv(file_path: str) -> List[Dict[str, Any]]:
    """
    Read a CSV file and return as list of dictionaries.
    
    Args:
        file_path: Path to the CSV file
        
    Returns:
        List of dictionaries representing rows
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file is not a valid CSV
    """
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if not path.suffix.lower() == ".csv":
        raise ValueError(f"File must be a CSV file, got: {path.suffix}")
    
    rows = []
    try:
        with open(path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    except Exception as e:
        raise ValueError(f"Error reading CSV file: {str(e)}")
    
    return rows
