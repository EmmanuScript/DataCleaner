"""CSV data cleaning and normalization module"""

from typing import List, Dict, Any, Tuple


def is_empty_row(row: Dict[str, Any]) -> bool:
    """
    Check if a row is completely empty (all values are None, empty string, or whitespace).
    
    Args:
        row: Dictionary representing a CSV row
        
    Returns:
        True if row is empty, False otherwise
    """
    for value in row.values():
        if value is None:
            continue
        if isinstance(value, str) and value.strip():
            return False
    return True


def remove_empty_rows(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Remove completely empty rows from the dataset.
    
    Args:
        rows: List of row dictionaries
        
    Returns:
        List of rows with empty rows removed
    """
    return [row for row in rows if not is_empty_row(row)]


def trim_whitespace(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Trim leading/trailing whitespace from all string values.
    
    Args:
        rows: List of row dictionaries
        
    Returns:
        List of rows with whitespace trimmed
    """
    cleaned_rows = []
    for row in rows:
        cleaned_row = {}
        for key, value in row.items():
            if isinstance(value, str):
                cleaned_row[key] = value.strip()
            else:
                cleaned_row[key] = value
        cleaned_rows.append(cleaned_row)
    return cleaned_rows


def normalize_column_names(rows: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], Dict[str, str]]:
    """
    Normalize column names to lowercase and replace spaces with underscores.
    
    Args:
        rows: List of row dictionaries
        
    Returns:
        Tuple of (normalized rows, mapping of original->normalized names)
    """
    if not rows:
        return rows, {}
    
    # Get the first row to identify original column names
    original_keys = list(rows[0].keys())
    name_mapping = {}
    
    normalized_rows = []
    for row in rows:
        normalized_row = {}
        for key, value in row.items():
            normalized_key = key.lower().strip().replace(' ', '_')
            name_mapping[key] = normalized_key
            normalized_row[normalized_key] = value
        normalized_rows.append(normalized_row)
    
    return normalized_rows, name_mapping


def convert_to_lowercase(rows: List[Dict[str, Any]], columns: List[str] = None) -> List[Dict[str, Any]]:
    """
    Convert string values to lowercase in specified columns (or all if none specified).
    
    Args:
        rows: List of row dictionaries
        columns: List of column names to convert (None = all columns)
        
    Returns:
        List of rows with values converted to lowercase
    """
    converted_rows = []
    for row in rows:
        converted_row = {}
        for key, value in row.items():
            if columns is None or key in columns:
                if isinstance(value, str):
                    converted_row[key] = value.lower()
                else:
                    converted_row[key] = value
            else:
                converted_row[key] = value
        converted_rows.append(converted_row)
    return converted_rows


def apply_cleaning_pipeline(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Apply complete cleaning pipeline: remove empty rows, normalize names, trim whitespace.
    
    Args:
        rows: List of row dictionaries
        
    Returns:
        Cleaned list of rows
    """
    # Step 1: Remove empty rows
    rows = remove_empty_rows(rows)
    
    # Step 2: Trim whitespace from all string values
    rows = trim_whitespace(rows)
    
    # Step 3: Normalize column names
    rows, _ = normalize_column_names(rows)
    
    return rows
