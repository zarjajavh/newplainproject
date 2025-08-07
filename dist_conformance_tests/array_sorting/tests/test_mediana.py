#!/usr/bin/env python3
"""
Conformance tests for the mediana.py application.
Tests the functionality of sorting an array of integers.
"""
import unittest
import subprocess
import sys
import re


class MedianaSortingTests(unittest.TestCase):
    """Test cases for the array sorting functionality of mediana.py."""

    def _run_app_with_args(self, args):
        """
        Run the mediana.py application with the given arguments.
        
        Args:
            args (list): List of command-line arguments to pass to the app
            
        Returns:
            tuple: (return_code, stdout, stderr)
        """
        cmd = [sys.executable, "mediana.py"] + [str(arg) for arg in args]
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout, stderr = process.communicate()
        return process.returncode, stdout, stderr

    def _extract_sorted_array(self, stdout, stderr):
        """
        Extract the sorted array from the application output.
        
        Args:
            stdout (str): The stdout from the application
            stderr (str): The stderr from the application
            
        Returns:
            list or None: The sorted array as a list of integers, or None if not found
        """
        # Look for the line with "Sorted array: [...]"
        match = re.search(r"Sorted array: \[(.*)\]", stdout + stderr)
        if not match:
            return None
            
        # Extract the array content and convert to integers
        array_str = match.group(1)
        if not array_str:
            return []
            
        return [int(num) for num in array_str.split(", ")]

    def test_empty_array(self):
        """Test sorting an empty array."""
        return_code, stdout, stderr = self._run_app_with_args([])
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, [], "Empty array should remain empty after sorting")

    def test_single_element_array(self):
        """Test sorting an array with a single element."""
        return_code, stdout, stderr = self._run_app_with_args([42])
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, [42], "Single element array should remain unchanged after sorting")

    def test_already_sorted_array(self):
        """Test sorting an array that is already sorted."""
        input_array = [1, 2, 3, 4, 5]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, input_array, "Already sorted array should remain unchanged")

    def test_reverse_sorted_array(self):
        """Test sorting an array that is sorted in reverse order."""
        input_array = [5, 4, 3, 2, 1]
        expected_array = [1, 2, 3, 4, 5]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, expected_array, "Reverse sorted array should be sorted correctly")

    def test_array_with_duplicates(self):
        """Test sorting an array with duplicate elements."""
        input_array = [3, 1, 4, 1, 5, 9, 2, 6, 5]
        expected_array = [1, 1, 2, 3, 4, 5, 5, 6, 9]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, expected_array, "Array with duplicates should be sorted correctly")

    def test_array_with_negative_numbers(self):
        """Test sorting an array with negative numbers."""
        input_array = [-3, -1, -4, -1, -5]
        expected_array = [-5, -4, -3, -1, -1]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, expected_array, "Array with negative numbers should be sorted correctly")

    def test_array_with_mixed_numbers(self):
        """Test sorting an array with both positive and negative numbers."""
        input_array = [3, -1, 4, -1, 5, -9, 2, 6, -5]
        expected_array = [-9, -5, -1, -1, 2, 3, 4, 5, 6]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, expected_array, "Array with mixed numbers should be sorted correctly")

    def test_array_with_large_numbers(self):
        """Test sorting an array with large numbers."""
        input_array = [1000000, 10000, 100, 1000, 100000]
        expected_array = [100, 1000, 10000, 100000, 1000000]
        return_code, stdout, stderr = self._run_app_with_args(input_array)
        
        self.assertEqual(return_code, 0, f"Application failed with return code {return_code}")
        sorted_array = self._extract_sorted_array(stdout, stderr)
        self.assertIsNotNone(sorted_array, f"Could not find sorted array in output. Stdout: {stdout}, Stderr: {stderr}")
        self.assertEqual(sorted_array, expected_array, "Array with large numbers should be sorted correctly")

    def test_invalid_input(self):
        """Test application behavior with invalid input (non-integer)."""
        return_code, stdout, stderr = self._run_app_with_args(["1", "2", "abc", "3"])
        
        self.assertEqual(return_code, 1, "Application should return non-zero exit code for invalid input")
        self.assertIn("Error", stderr, "Error message should be present in stderr")
        self.assertIn("invalid", stderr.lower(), "Error message should indicate invalid input")


if __name__ == "__main__":
    unittest.main()