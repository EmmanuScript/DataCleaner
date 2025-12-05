"""
Advanced example demonstrating all DataClean features
"""

from src.pipeline import DataCleaningPipeline
from src.validator import Validator


def example_1_basic_cleaning():
    """Example 1: Basic cleaning without validation"""
    print("\n" + "="*70)
    print("EXAMPLE 1: Basic Cleaning")
    print("="*70)
    
    pipeline = DataCleaningPipeline()
    pipeline.load("data/sample.csv").clean().save_cleaned("data/example1_cleaned.csv")
    
    summary = pipeline.get_summary()
    print("\nSummary:")
    for key, value in summary.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")


def example_2_with_validation():
    """Example 2: Cleaning with validation"""
    print("\n" + "="*70)
    print("EXAMPLE 2: Cleaning with Validation")
    print("="*70)
    
    # Create validator with rules
    validator = Validator()
    validator.add_required_field("name")
    validator.add_required_field("email")
    validator.add_email_field("email")
    validator.add_numeric_field("age")
    
    pipeline = DataCleaningPipeline()
    (pipeline
     .load("data/sample.csv")
     .clean()
     .validate(validator)
     .save_valid_only("data/example2_valid.csv")
     .save_invalid_only("data/example2_invalid.csv"))
    
    summary = pipeline.get_summary()
    print("\nSummary:")
    for key, value in summary.items():
        print(f"  {key.replace('_', ' ').title()}: {value}")


def example_3_custom_rules():
    """Example 3: Custom validation rules"""
    print("\n" + "="*70)
    print("EXAMPLE 3: Custom Validation Rules")
    print("="*70)
    
    validator = Validator()
    
    # Built-in rules
    validator.add_required_field("name")
    validator.add_required_field("email")
    validator.add_email_field("email")
    
    # Custom rule: Age must be positive
    validator.add_rule(
        name="positive_age",
        column="age",
        rule_func=lambda x: x is None or x == "" or (
            str(x).replace('.', '', 1).isdigit() and float(x) > 0
        ),
        error_message="Age must be a positive number"
    )
    
    # Custom rule: Email domain must be example.com
    validator.add_rule(
        name="domain_check",
        column="email",
        rule_func=lambda x: x is None or x == "" or str(x).endswith("@example.com"),
        error_message="Email must be from example.com domain"
    )
    
    pipeline = DataCleaningPipeline()
    (pipeline
     .load("data/sample.csv")
     .clean()
     .validate(validator)
     .save_report("data/example3_report.txt"))
    
    # Show validation results
    print("\nValidation Results:")
    invalid = validator.get_invalid_rows(pipeline.validation_results)
    for result in invalid[:3]:  # Show first 3 invalid
        print(f"\n  Row {result.row_index}:")
        for error in result.errors:
            print(f"    - {error}")


def example_4_step_by_step():
    """Example 4: Step-by-step processing"""
    print("\n" + "="*70)
    print("EXAMPLE 4: Step-by-Step Processing")
    print("="*70)
    
    from src.reader import read_csv
    from src.cleaner import apply_cleaning_pipeline, convert_to_lowercase
    from src.writer import write_csv
    
    # Step 1: Read
    print("\nStep 1: Reading CSV...")
    rows = read_csv("data/sample.csv")
    print(f"  Loaded {len(rows)} rows")
    
    # Step 2: Clean
    print("\nStep 2: Cleaning data...")
    rows = apply_cleaning_pipeline(rows)
    print(f"  Cleaned to {len(rows)} rows")
    
    # Step 3: Transform
    print("\nStep 3: Converting email to lowercase...")
    rows = convert_to_lowercase(rows, columns=["email"])
    print(f"  Transformed {len(rows)} rows")
    
    # Step 4: Write
    print("\nStep 4: Writing output...")
    write_csv("data/example4_output.csv", rows)
    print("  Written to data/example4_output.csv")


def example_5_error_handling():
    """Example 5: Error handling"""
    print("\n" + "="*70)
    print("EXAMPLE 5: Error Handling")
    print("="*70)
    
    # Example 1: File not found
    print("\nTesting: File not found")
    try:
        pipeline = DataCleaningPipeline()
        pipeline.load("nonexistent.csv")
    except FileNotFoundError as e:
        print(f"  ✓ Caught: {e}")
    
    # Example 2: Invalid file type
    print("\nTesting: Invalid file type")
    try:
        pipeline = DataCleaningPipeline()
        pipeline.load("README.md")
    except ValueError as e:
        print(f"  ✓ Caught: {e}")
    
    # Example 3: No data to clean
    print("\nTesting: No data loaded before clean")
    try:
        pipeline = DataCleaningPipeline()
        pipeline.clean()
    except ValueError as e:
        print(f"  ✓ Caught: {e}")


def main():
    """Run all examples"""
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  DataClean - Advanced Examples".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    try:
        example_1_basic_cleaning()
        example_2_with_validation()
        example_3_custom_rules()
        example_4_step_by_step()
        example_5_error_handling()
        
        print("\n" + "="*70)
        print("✓ All examples completed successfully!")
        print("="*70)
        print("\nGenerated files:")
        print("  - data/example1_cleaned.csv")
        print("  - data/example2_valid.csv")
        print("  - data/example2_invalid.csv")
        print("  - data/example3_report.txt")
        print("  - data/example4_output.csv")
        
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
