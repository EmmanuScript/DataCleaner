"""Main application entry point"""

from src.pipeline import DataCleaningPipeline
from src.validator import Validator


def main():
    """Main application function"""
    print("=" * 60)
    print("DataClean - CSV Cleaning & Validation Tool")
    print("=" * 60)
    print()
    
    # Example usage demonstrating the pipeline
    try:
        # Create pipeline
        pipeline = DataCleaningPipeline()
        
        # Create validator with rules
        validator = Validator()
        validator.add_required_field("name")
        validator.add_required_field("email")
        validator.add_email_field("email")
        validator.add_numeric_field("age")
        
        # Load, clean, validate, and save
        (pipeline
         .load("data/sample.csv")
         .clean()
         .validate(validator)
         .save_cleaned("data/output_cleaned.csv")
         .save_valid_only("data/output_valid.csv")
         .save_invalid_only("data/output_invalid.csv")
         .save_report("data/validation_report.txt"))
        
        # Print summary
        print()
        print("=" * 60)
        print("Summary")
        print("=" * 60)
        summary = pipeline.get_summary()
        for key, value in summary.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please ensure 'data/sample.csv' exists.")
        print()
        print("You can create a sample CSV file by running the setup script.")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
