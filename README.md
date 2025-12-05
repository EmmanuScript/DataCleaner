# DataClean – CSV Cleaning & Validation Tool

A comprehensive Python tool for cleaning and validating CSV files with configurable rules and extensible architecture.

## Features

- **Read CSV Files**: Load CSV data with proper error handling
- **Clean Data**:
  - Remove completely empty rows
  - Trim whitespace from string values
  - Normalize column names (lowercase, replace spaces with underscores)
- **Validate Data**: Enforce validation rules with custom error messages
- **Generate Reports**: Create detailed validation reports
- **Flexible Output**: Save cleaned data, valid rows, invalid rows separately

## Built-in Validation Rules

- **Required Field**: Ensure field is not empty
- **Numeric Field**: Validate numeric values (int/float)
- **Email Field**: Validate email format
- **Length Rule**: Enforce min/max string length

## Data Deduplication

- **Remove Duplicate Rows**: Identify and remove exact duplicate rows based on all columns
- **Remove Duplicates by Key**: Remove duplicates based on specific column(s)
- **Case-Insensitive Deduplication**: Remove duplicates while ignoring case sensitivity
- **Deduplication Report**: Generate a report showing which rows were removed as duplicates and why

## Project Structure

```
data_clean/
├── src/
│   ├── __init__.py           # Package initialization
│   ├── reader.py             # CSV file reading
│   ├── cleaner.py            # Data cleaning functions
│   ├── validator.py          # Data validation rules
│   ├── writer.py             # CSV and report writing
│   └── pipeline.py           # Main orchestration pipeline
├── tests/
│   ├── __init__.py
│   ├── test_reader.py        # Reader tests
│   ├── test_cleaner.py       # Cleaner tests
│   └── test_validator.py     # Validator tests
├── data/                      # Data directory
├── main.py                    # Main application entry point
├── setup_sample_data.py       # Sample data generator
└── README.md                  # This file
```

## Installation

1. Clone or download the project
2. Navigate to the project directory
3. No external dependencies required (uses Python standard library)

## Quick Start

### 1. Generate Sample Data

```bash
python setup_sample_data.py
```

This creates `data/sample.csv` with various data quality issues for testing.

### 2. Run the Pipeline

```bash
python main.py
```

This will:

- Load the sample CSV
- Clean the data (remove empty rows, normalize columns, trim whitespace)
- Validate rows based on defined rules
- Generate cleaned CSV, separated valid/invalid rows, and a validation report

### 3. Check Output Files

After running `main.py`, you'll find:

- `data/output_cleaned.csv` - All cleaned rows
- `data/output_valid.csv` - Only valid rows
- `data/output_invalid.csv` - Only invalid rows
- `data/validation_report.txt` - Detailed validation report

## Usage Examples

### Basic Cleaning

```python
from src.pipeline import DataCleaningPipeline

pipeline = DataCleaningPipeline()
pipeline.load("data/input.csv").clean().save_cleaned("data/output.csv")
```

### Cleaning with Validation

```python
from src.pipeline import DataCleaningPipeline
from src.validator import Validator

# Create validator with rules
validator = Validator()
validator.add_required_field("email")
validator.add_email_field("email")
validator.add_numeric_field("age")

# Run pipeline
pipeline = DataCleaningPipeline()
(pipeline
 .load("data/input.csv")
 .clean()
 .validate(validator)
 .save_cleaned("data/cleaned.csv")
 .save_valid_only("data/valid.csv")
 .save_report("data/report.txt"))
```

### Custom Validation Rules

```python
from src.validator import Validator

validator = Validator()

# Built-in rules
validator.add_required_field("name")
validator.add_email_field("email")
validator.add_numeric_field("age")
validator.add_length_rule("username", min_length=3, max_length=20)

# Custom rules
validator.add_rule(
    name="positive_age",
    column="age",
    rule_func=lambda x: x is None or x == "" or (float(x) > 0 if x else False),
    error_message="Age must be positive"
)
```

### Using Individual Modules

```python
from src.reader import read_csv
from src.cleaner import apply_cleaning_pipeline, convert_to_lowercase
from src.validator import Validator
from src.writer import write_csv

# Read CSV
rows = read_csv("data/input.csv")

# Clean
rows = apply_cleaning_pipeline(rows)
rows = convert_to_lowercase(rows, columns=["email"])

# Validate
validator = Validator()
validator.add_required_field("email")
results = validator.validate_rows(rows)

# Write
valid_indices = {r.row_index for r in validator.get_valid_rows(results)}
valid_rows = [row for idx, row in enumerate(rows) if idx in valid_indices]
write_csv("data/output.csv", valid_rows)
```

### Deduplication

```python
from src.pipeline import DataCleaningPipeline

# Remove all duplicate rows
pipeline = DataCleaningPipeline()
(pipeline
 .load("data/input.csv")
 .clean()
 .deduplicate()  # Remove exact duplicates
 .save_cleaned("data/deduplicated.csv")
 .save_deduplication_report("data/dedup_report.txt"))

# Remove duplicates based on specific columns
pipeline = DataCleaningPipeline()
(pipeline
 .load("data/input.csv")
 .clean()
 .deduplicate(columns=["email", "name"])  # Consider only these columns
 .save_cleaned("data/deduplicated.csv"))

# Case-insensitive deduplication
pipeline = DataCleaningPipeline()
(pipeline
 .load("data/input.csv")
 .clean()
 .deduplicate(case_sensitive=False)  # Ignore case when comparing
 .save_cleaned("data/deduplicated.csv"))
```

## Running Tests

```bash
python -m pytest tests/
```

Or run individual test files:

```bash
python -m unittest tests.test_cleaner
python -m unittest tests.test_validator
python -m unittest tests.test_reader
```

## Module Documentation

### reader.py

- `read_csv(file_path)` - Load CSV file and return list of dictionaries

### cleaner.py

- `is_empty_row(row)` - Check if row is completely empty
- `remove_empty_rows(rows)` - Remove empty rows
- `trim_whitespace(rows)` - Trim whitespace from string values
- `normalize_column_names(rows)` - Normalize column names to lowercase with underscores
- `convert_to_lowercase(rows, columns)` - Convert specific columns to lowercase
- `apply_cleaning_pipeline(rows)` - Apply complete cleaning pipeline

### validator.py

- `ValidationRule` - Data class representing a validation rule
- `ValidationResult` - Data class representing validation results
- `Validator` - Main validator class with methods for adding rules and validating rows

### writer.py

- `write_csv(file_path, rows, overwrite)` - Write rows to CSV file
- `write_validation_report(file_path, results, rows)` - Write validation report

### pipeline.py

- `DataCleaningPipeline` - Main orchestration class with fluent API for chaining operations
- `deduplicate(columns=None, case_sensitive=True)` - Remove duplicate rows
- `save_deduplication_report(report_path)` - Save report of removed duplicates

## Design Patterns

### Pipeline Pattern

The `DataCleaningPipeline` class implements the pipeline pattern with method chaining for readable, fluent operations:

```python
pipeline.load(file).clean().validate(validator).save_cleaned(output)
```

### Validator Pattern

The `Validator` class allows flexible rule definition and composition:

```python
validator.add_required_field("name")
validator.add_email_field("email")
validator.add_numeric_field("age")
```

### Separation of Concerns

- **reader.py** - File I/O
- **cleaner.py** - Data transformation
- **validator.py** - Data validation
- **writer.py** - Output generation
- **pipeline.py** - Orchestration

## Common Use Cases

### 1. Clean User-Submitted Data

```python
validator = Validator()
validator.add_required_field("name")
validator.add_required_field("email")
validator.add_email_field("email")

pipeline = DataCleaningPipeline()
(pipeline.load("user_data.csv")
         .clean()
         .validate(validator)
         .save_valid_only("clean_users.csv"))
```

### 2. Import and Validate Product Catalog

```python
validator = Validator()
validator.add_required_field("product_id")
validator.add_required_field("product_name")
validator.add_numeric_field("price")
validator.add_numeric_field("stock_quantity")

pipeline = DataCleaningPipeline()
(pipeline.load("products.csv")
         .clean()
         .validate(validator)
         .save_report("import_report.txt"))
```

### 3. Standardize Company Records

```python
pipeline = DataCleaningPipeline()
(pipeline.load("company_records.csv")
         .clean()
         .save_cleaned("standardized_records.csv"))
```

## Error Handling

The tool includes comprehensive error handling:

- **FileNotFoundError**: When CSV file doesn't exist
- **ValueError**: For invalid file types, empty data, or validation failures
- **Details**: Error messages include context for debugging

## Performance Considerations

- Processes data in-memory (suitable for files < 1GB)
- Uses efficient list comprehensions for filtering
- Minimal memory overhead with generator patterns where possible

## Future Enhancements

- Support for large files with streaming/chunking
- Additional validation rules (regex patterns, range checks)
- Export to other formats (JSON, Excel, Parquet)
- Data profiling and statistics
- Duplicate detection and removal
- Data type inference

## License

This project is provided as-is for educational and practical use.

## Support

For issues or questions, review the code comments and test files for usage examples.
