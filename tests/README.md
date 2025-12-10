# 🧪 Test Suite for Pet Playdate Matcher

This folder contains comprehensive tests for the Pet Playdate Matcher application.

## Test Files

1. **test_models.py** - Tests for User, Pet, and Location classes
   - User creation and display name logic
   - Pet compatibility scoring algorithm
   - Location suitability checks

2. **test_data_loader.py** - Tests for database operations
   - UserManager CRUD operations
   - PetManager matching and filtering
   - LocationManager queries

3. **test_compatibility.py** - Tests for pet matching algorithm
   - Compatibility scoring edge cases
   - Behavior, size, age, and health factors
   - Score range validation

4. **conftest.py** - Pytest configuration
   - Shared fixtures
   - Path setup for imports

## Running Tests

### Run all tests:
```bash
cd tests/
pytest
```

### Run with verbose output:
```bash
pytest -v
```

### Run specific test file:
```bash
pytest test_models.py -v
```

### Run specific test class:
```bash
pytest test_models.py::TestPet -v
```

### Run specific test function:
```bash
pytest test_models.py::TestPet::test_compatibility_perfect_match -v
```

### Run with coverage:
```bash
pytest --cov=../src --cov-report=html
```

## Test Coverage

The test suite covers:
- ✅ 15+ tests for model classes
- ✅ 15+ tests for database operations  
- ✅ 20+ tests for compatibility algorithm
- ✅ Edge cases and error handling
- ✅ Input validation

## Expected Output

When you run `pytest`, you should see:
```
========================= test session starts =========================
collected 50+ items

test_models.py ..................                              [ 36%]
test_data_loader.py ..................                         [ 72%]
test_compatibility.py ....................                     [100%]

========================= 50+ passed in 2.34s =========================
```

## Requirements

Install pytest if you haven't:
```bash
pip install pytest pytest-cov --break-system-packages
```

## Troubleshooting

### Import Errors
If you get `ModuleNotFoundError`, make sure you're running from the tests/ folder:
```bash
cd tests/
pytest
```

### Database Tests Failing
The database tests use temporary databases, so they won't affect your actual data.

### Slow Tests
Some tests create temporary databases. This is normal and ensures tests are isolated.
