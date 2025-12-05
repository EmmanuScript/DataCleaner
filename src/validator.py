"""CSV data validation and rule enforcement module"""

from typing import List, Dict, Any, Callable, Optional
from dataclasses import dataclass


@dataclass
class ValidationRule:
    """Represents a single validation rule"""
    name: str
    column: str
    rule_func: Callable[[Any], bool]
    error_message: str


@dataclass
class ValidationResult:
    """Represents the result of validating a row"""
    row_index: int
    is_valid: bool
    errors: List[str]


class Validator:
    """Handles data validation based on defined rules"""
    
    def __init__(self):
        """Initialize validator with empty rules"""
        self.rules: List[ValidationRule] = []
    
    def add_rule(self, name: str, column: str, rule_func: Callable[[Any], bool], 
                 error_message: str) -> None:
        """
        Add a validation rule.
        
        Args:
            name: Rule name (e.g., 'non_empty', 'numeric')
            column: Column name to validate
            rule_func: Function that returns True if value is valid
            error_message: Error message if validation fails
        """
        self.rules.append(ValidationRule(name, column, rule_func, error_message))
    
    def add_required_field(self, column: str) -> None:
        """Add rule for required (non-empty) field"""
        self.add_rule(
            name="required",
            column=column,
            rule_func=lambda x: x is not None and str(x).strip() != "",
            error_message=f"Column '{column}' is required and cannot be empty"
        )
    
    def add_numeric_field(self, column: str) -> None:
        """Add rule for numeric field"""
        def is_numeric(value):
            if value is None or value == "":
                return True  # Treat empty as valid unless required rule is set
            try:
                float(str(value))
                return True
            except (ValueError, TypeError):
                return False
        
        self.add_rule(
            name="numeric",
            column=column,
            rule_func=is_numeric,
            error_message=f"Column '{column}' must contain numeric values"
        )
    
    def add_email_field(self, column: str) -> None:
        """Add rule for email field validation"""
        import re
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        def is_valid_email(value):
            if value is None or value == "":
                return True  # Treat empty as valid unless required rule is set
            return re.match(email_pattern, str(value)) is not None
        
        self.add_rule(
            name="email",
            column=column,
            rule_func=is_valid_email,
            error_message=f"Column '{column}' must contain valid email addresses"
        )
    
    def add_length_rule(self, column: str, min_length: int = None, max_length: int = None) -> None:
        """Add rule for string length validation"""
        def check_length(value):
            if value is None or value == "":
                return True  # Treat empty as valid unless required rule is set
            length = len(str(value))
            if min_length is not None and length < min_length:
                return False
            if max_length is not None and length > max_length:
                return False
            return True
        
        length_desc = ""
        if min_length is not None and max_length is not None:
            length_desc = f"between {min_length} and {max_length}"
        elif min_length is not None:
            length_desc = f"at least {min_length}"
        elif max_length is not None:
            length_desc = f"at most {max_length}"
        
        self.add_rule(
            name="length",
            column=column,
            rule_func=check_length,
            error_message=f"Column '{column}' must have length {length_desc}"
        )
    
    def validate_row(self, row: Dict[str, Any], row_index: int) -> ValidationResult:
        """
        Validate a single row against all rules.
        
        Args:
            row: Row dictionary to validate
            row_index: Index of the row (for error reporting)
            
        Returns:
            ValidationResult with validation status and errors
        """
        errors = []
        
        for rule in self.rules:
            if rule.column not in row:
                errors.append(f"Column '{rule.column}' not found in row")
                continue
            
            value = row[rule.column]
            if not rule.rule_func(value):
                errors.append(rule.error_message)
        
        return ValidationResult(
            row_index=row_index,
            is_valid=len(errors) == 0,
            errors=errors
        )
    
    def validate_rows(self, rows: List[Dict[str, Any]]) -> List[ValidationResult]:
        """
        Validate all rows.
        
        Args:
            rows: List of row dictionaries
            
        Returns:
            List of ValidationResult objects
        """
        results = []
        for idx, row in enumerate(rows):
            results.append(self.validate_row(row, idx))
        return results
    
    def get_invalid_rows(self, results: List[ValidationResult]) -> List[ValidationResult]:
        """Get only invalid rows from validation results"""
        return [r for r in results if not r.is_valid]
    
    def get_valid_rows(self, results: List[ValidationResult]) -> List[ValidationResult]:
        """Get only valid rows from validation results"""
        return [r for r in results if r.is_valid]
