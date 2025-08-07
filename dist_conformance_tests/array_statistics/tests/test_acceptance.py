#!/usr/bin/env python3
"""
Acceptance tests for the mediana.py application.
"""
import unittest
import subprocess
import sys
import os


class ApplicationAcceptanceTests(unittest.TestCase):
    """Test cases for verifying the application exits with status code 0."""

    def setUp(self):
        """Set up the test environment."""
        # Ensure the mediana.py script exists
        self.script_path = os.path.join(os.getcwd(), "mediana.py")
        self.assertTrue(os.path.exists(self.script_path), 
                        f"Script not found at {self.script_path}")

    def run_app_with_args(self, args):
        """
        Run the mediana.py application with the given arguments and return the process result.
        
        Args:
            args (list): List of command-line arguments to pass to the application
            
        Returns:
            CompletedProcess: The result of the subprocess.run command
        """
        cmd = [sys.executable, self.script_path] + args
        return subprocess.run(cmd, capture_output=True, text=True)

    def test_exit_code_empty_array(self):
        """Test that the application exits with status code 0 for an empty array."""
        result = self.run_app_with_args([])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for empty array, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_single_element(self):
        """Test that the application exits with status code 0 for a single-element array."""
        result = self.run_app_with_args(["42"])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for single-element array, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_multiple_elements(self):
        """Test that the application exits with status code 0 for an array with multiple elements."""
        result = self.run_app_with_args(["1", "3", "5", "7", "9"])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for multi-element array, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_negative_numbers(self):
        """Test that the application exits with status code 0 for an array with negative numbers."""
        result = self.run_app_with_args(["-5", "-10", "-15"])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for array with negative numbers, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_mixed_numbers(self):
        """Test that the application exits with status code 0 for an array with mixed positive and negative numbers."""
        result = self.run_app_with_args(["-5", "0", "10", "-15", "20"])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for array with mixed numbers, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_large_array(self):
        """Test that the application exits with status code 0 for a large array."""
        # Create an array with 100 elements
        large_array = [str(i) for i in range(100)]
        result = self.run_app_with_args(large_array)
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for large array, got {result.returncode}. "
                         f"Stderr: {result.stderr}")

    def test_exit_code_duplicate_values(self):
        """Test that the application exits with status code 0 for an array with duplicate values."""
        result = self.run_app_with_args(["5", "5", "5", "5"])
        self.assertEqual(result.returncode, 0, 
                         f"Application should exit with status code 0 for array with duplicate values, got {result.returncode}. "
                         f"Stderr: {result.stderr}")


if __name__ == "__main__":
    unittest.main()