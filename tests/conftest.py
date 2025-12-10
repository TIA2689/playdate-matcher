"""
Pytest configuration file
Shared fixtures and setup for all tests
"""
import pytest
import sys
import os

# Add src directory to Python path so tests can import modules
src_path = os.path.join(os.path.dirname(__file__), '..', 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)

print(f"Added to sys.path: {src_path}")
