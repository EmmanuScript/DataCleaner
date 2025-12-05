"""Main data cleaning pipeline module"""

from typing import List, Dict, Any, Optional
from .reader import read_csv
from .cleaner import apply_cleaning_pipeline
from .validator import Validator, ValidationResult
from .writer import write_csv, write_validation_report


class DataCleaningPipeline:
    """Main pipeline orchestrating the entire data cleaning workflow"""
    
    def __init__(self):
        """Initialize the pipeline"""
        self.raw_data: List[Dict[str, Any]] = []
        self.cleaned_data: List[Dict[str, Any]] = []
        self.validation_results: List[ValidationResult] = []
        self.validator: Optional[Validator] = None
    
    def load(self, file_path: str) -> 'DataCleaningPipeline':
        """
        Load CSV file.
        
        Args:
            file_path: Path to CSV file
            
        Returns:
            Self for method chaining
        """
        self.raw_data = read_csv(file_path)
        print(f"✓ Loaded {len(self.raw_data)} rows from {file_path}")
        return self
    
    def clean(self) -> 'DataCleaningPipeline':
        """
        Apply cleaning pipeline.
        
        Returns:
            Self for method chaining
        """
        if not self.raw_data:
            raise ValueError("No data loaded. Call load() first.")
        
        self.cleaned_data = apply_cleaning_pipeline(self.raw_data)
        removed_count = len(self.raw_data) - len(self.cleaned_data)
        print(f"✓ Cleaned data: removed {removed_count} empty rows")
        print(f"✓ Normalized column names to lowercase with underscores")
        print(f"✓ Trimmed whitespace from all values")
        return self
    
    def validate(self, validator: Validator = None) -> 'DataCleaningPipeline':
        """
        Validate cleaned data.
        
        Args:
            validator: Validator instance with rules (uses empty validator if None)
            
        Returns:
            Self for method chaining
        """
        if not self.cleaned_data:
            raise ValueError("No data to validate. Call clean() first.")
        
        if validator is None:
            validator = Validator()
        
        self.validator = validator
        self.validation_results = validator.validate_rows(self.cleaned_data)
        
        invalid_count = len(validator.get_invalid_rows(self.validation_results))
        valid_count = len(validator.get_valid_rows(self.validation_results))
        
        print(f"✓ Validation complete: {valid_count} valid, {invalid_count} invalid rows")
        return self
    
    def save_cleaned(self, output_path: str) -> 'DataCleaningPipeline':
        """
        Save cleaned data to CSV file.
        
        Args:
            output_path: Path to output CSV file
            
        Returns:
            Self for method chaining
        """
        if not self.cleaned_data:
            raise ValueError("No cleaned data to save. Call clean() first.")
        
        write_csv(output_path, self.cleaned_data)
        print(f"✓ Saved cleaned data to {output_path}")
        return self
    
    def save_valid_only(self, output_path: str) -> 'DataCleaningPipeline':
        """
        Save only valid rows to CSV file.
        
        Args:
            output_path: Path to output CSV file
            
        Returns:
            Self for method chaining
        """
        if not self.validation_results:
            raise ValueError("No validation results. Call validate() first.")
        
        valid_indices = {r.row_index for r in self.validator.get_valid_rows(self.validation_results)}
        valid_rows = [row for idx, row in enumerate(self.cleaned_data) if idx in valid_indices]
        
        write_csv(output_path, valid_rows)
        print(f"✓ Saved {len(valid_rows)} valid rows to {output_path}")
        return self
    
    def save_invalid_only(self, output_path: str) -> 'DataCleaningPipeline':
        """
        Save only invalid rows to CSV file.
        
        Args:
            output_path: Path to output CSV file
            
        Returns:
            Self for method chaining
        """
        if not self.validation_results:
            raise ValueError("No validation results. Call validate() first.")
        
        invalid_indices = {r.row_index for r in self.validator.get_invalid_rows(self.validation_results)}
        invalid_rows = [row for idx, row in enumerate(self.cleaned_data) if idx in invalid_indices]
        
        if invalid_rows:
            write_csv(output_path, invalid_rows)
            print(f"✓ Saved {len(invalid_rows)} invalid rows to {output_path}")
        else:
            print("✓ No invalid rows to save")
        return self
    
    def save_report(self, report_path: str) -> 'DataCleaningPipeline':
        """
        Save validation report.
        
        Args:
            report_path: Path to output report file
            
        Returns:
            Self for method chaining
        """
        if not self.validation_results:
            raise ValueError("No validation results. Call validate() first.")
        
        write_validation_report(report_path, self.validation_results, self.cleaned_data)
        print(f"✓ Saved validation report to {report_path}")
        return self
    
    def get_summary(self) -> Dict[str, Any]:
        """
        Get summary statistics of the pipeline execution.
        
        Returns:
            Dictionary with summary information
        """
        invalid_count = 0
        if self.validation_results:
            invalid_count = len(self.validator.get_invalid_rows(self.validation_results))
        
        return {
            "raw_row_count": len(self.raw_data),
            "cleaned_row_count": len(self.cleaned_data),
            "valid_row_count": len(self.cleaned_data) - invalid_count,
            "invalid_row_count": invalid_count,
            "removed_empty_rows": len(self.raw_data) - len(self.cleaned_data)
        }
