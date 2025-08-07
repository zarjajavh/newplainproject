#!/usr/bin/env python3
"""
Conformance tests for the "Display The Array" functional requirement.
"""
import unittest
import subprocess
import sys
import os


class TestDisplayArray(unittest.TestCase):
    """Test cases for verifying that the application correctly displays arrays."""

    def run_app_with_args(self, args):
        """
        Run the mediana.py application with the given arguments and return its output.
        
        Args:
            args (list): Command-line arguments to pass to the application
            
        Returns:
            str: The captured standard output from the application
        """
        # Construct the command to run the application
        cmd = [sys.executable, "mediana.py"] + args
        
        # Run the application and capture its output
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=False  # Don't raise an exception on non-zero exit code
        )
        
        # Return the standard output
        return result.stdout

    def test_display_empty_array(self):
        """Test that the application correctly displays an empty array."""
        output = self.run_app_with_args([])
        
        # Check that both input and sorted arrays are displayed
        self.assertIn("Input array: []", output, 
                     "Empty input array not displayed correctly")
        self.assertIn("Sorted array: []", output, 
                     "Empty sorted array not displayed correctly")

    def test_display_single_element_array(self):
        """Test that the application correctly displays a single-element array."""
        output = self.run_app_with_args(["42"])
        
        # Check that both input and sorted arrays are displayed
        self.assertIn("Input array: [42]", output, 
                     "Single-element input array not displayed correctly")
        self.assertIn("Sorted array: [42]", output, 
                     "Single-element sorted array not displayed correctly")

    def test_display_small_array(self):
        """Test that the application correctly displays a small array of positive integers."""
        output = self.run_app_with_args(["3", "1", "4", "2"])
        
        # Check that both input and sorted arrays are displayed
        self.assertIn("Input array: [3, 1, 4, 2]", output, 
                     "Small input array not displayed correctly")
        self.assertIn("Sorted array: [1, 2, 3, 4]", output, 
                     "Small sorted array not displayed correctly")

    def test_display_array_with_negative_numbers(self):
        """Test that the application correctly displays an array with negative numbers."""
        output = self.run_app_with_args(["-5", "10", "-3", "0", "7"])
        
        # Check that both input and sorted arrays are displayed
        self.assertIn("Input array: [-5, 10, -3, 0, 7]", output, 
                     "Input array with negative numbers not displayed correctly")
        self.assertIn("Sorted array: [-5, -3, 0, 7, 10]", output, 
                     "Sorted array with negative numbers not displayed correctly")

    def test_display_large_array(self):
        """Test that the application correctly displays a large array."""
        # Create a large array of integers
        large_array = [str(i) for i in range(100, 0, -1)]
        
        output = self.run_app_with_args(large_array)
        
        # Check that the output contains the expected text
        # For large arrays, we'll just check that the output contains the expected format
        # and a few sample values
        self.assertIn("Input array:", output, 
                     "Large input array not displayed")
        self.assertIn("Sorted array:", output, 
                     "Large sorted array not displayed")
        
        # Check for some specific values in the sorted output
        self.assertIn("1", output, "Sorted array missing expected value '1'")
        self.assertIn("50", output, "Sorted array missing expected value '50'")
        self.assertIn("100", output, "Sorted array missing expected value '100'")

    def test_display_array_with_duplicates(self):
        """Test that the application correctly displays an array with duplicate elements."""
        output = self.run_app_with_args(["5", "2", "5", "1", "2"])
        
        # Check that both input and sorted arrays are displayed
        self.assertIn("Input array: [5, 2, 5, 1, 2]", output, 
                     "Input array with duplicates not displayed correctly")
        self.assertIn("Sorted array: [1, 2, 2, 5, 5]", output, 
                     "Sorted array with duplicates not displayed correctly")


if __name__ == "__main__":
    unittest.main()