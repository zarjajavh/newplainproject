#!/usr/bin/env python3
"""
Conformance tests for the median calculation functionality of the mediana.py application.
"""
import unittest
import subprocess
import sys
import os
import re


class MedianCalculationTests(unittest.TestCase):
    """Test cases for verifying the median calculation functionality."""

    def setUp(self):
        """Set up the test environment."""
        # Ensure the mediana.py script exists
        self.script_path = os.path.join(os.getcwd(), "mediana.py")
        self.assertTrue(os.path.exists(self.script_path), 
                        f"Script not found at {self.script_path}")

    def run_app_with_args(self, args):
        """
        Run the mediana.py application with the given arguments and return its output.
        
        Args:
            args (list): List of command-line arguments to pass to the application
            
        Returns:
            str: The captured stdout output from the application
        """
        cmd = [sys.executable, self.script_path] + args
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout

    def extract_median(self, output):
        """
        Extract the median value from the application output.
        
        Args:
            output (str): The output from the application
            
        Returns:
            float or None: The extracted median value, or None if not found
        """
        match = re.search(r"Median: ([-+]?\d*\.?\d+)", output)
        if match:
            return float(match.group(1))
        return None

    def test_empty_array(self):
        """Test that the application handles an empty array correctly."""
        output = self.run_app_with_args([])
        # The application should not display a median for an empty array
        self.assertNotIn("Median:", output, 
                         "Application should not display a median for an empty array")

    def test_single_element_array(self):
        """Test that the application correctly calculates the median of a single-element array."""
        output = self.run_app_with_args(["42"])
        median = self.extract_median(output)
        self.assertEqual(median, 42, 
                         f"Expected median 42 for single-element array, got {median}")

    def test_odd_length_array(self):
        """Test that the application correctly calculates the median of an odd-length array."""
        output = self.run_app_with_args(["1", "3", "2"])
        median = self.extract_median(output)
        self.assertEqual(median, 2, 
                         f"Expected median 2 for array [1, 3, 2], got {median}")

    def test_even_length_array(self):
        """Test that the application correctly calculates the median of an even-length array."""
        output = self.run_app_with_args(["1", "2", "3", "4"])
        median = self.extract_median(output)
        self.assertEqual(median, 2.5, 
                         f"Expected median 2.5 for array [1, 2, 3, 4], got {median}")

    def test_negative_numbers(self):
        """Test that the application correctly handles negative numbers."""
        output = self.run_app_with_args(["-5", "-2", "-10", "-1"])
        median = self.extract_median(output)
        self.assertEqual(median, -3.5, 
                         f"Expected median -3.5 for array [-5, -2, -10, -1], got {median}")

    def test_duplicate_values(self):
        """Test that the application correctly handles arrays with duplicate values."""
        output = self.run_app_with_args(["3", "3", "5", "9", "3"])
        median = self.extract_median(output)
        self.assertEqual(median, 3, 
                         f"Expected median 3 for array [3, 3, 5, 9, 3], got {median}")

    def test_large_array(self):
        """Test that the application correctly handles large arrays."""
        # Create an array with 101 elements (1 to 101)
        large_array = [str(i) for i in range(1, 102)]
        output = self.run_app_with_args(large_array)
        median = self.extract_median(output)
        self.assertEqual(median, 51, 
                         f"Expected median 51 for array of 1-101, got {median}")

    def test_mixed_values(self):
        """Test that the application correctly handles arrays with mixed positive and negative values."""
        output = self.run_app_with_args(["-10", "5", "0", "15", "-5"])
        median = self.extract_median(output)
        self.assertEqual(median, 0, 
                         f"Expected median 0 for array [-10, 5, 0, 15, -5], got {median}")

    def test_invalid_input(self):
        """Test that the application handles invalid input appropriately."""
        # The application should not crash but should not display a median
        cmd = [sys.executable, self.script_path, "1", "2", "not_a_number", "4"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        # Check that the process returned an error code
        self.assertNotEqual(result.returncode, 0, 
                            "Application should return non-zero exit code for invalid input")
        
        # Check that the error message mentions invalid input
        self.assertIn("Error", result.stderr, 
                      "Application should log an error for invalid input")


if __name__ == "__main__":
    unittest.main()