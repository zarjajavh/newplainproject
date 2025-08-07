#!/usr/bin/env python3
"""
Conformance tests for the mediana.py application.
Tests the functionality of receiving an array of integers.
"""
import unittest
import subprocess
import sys
import os


class MedianaAppTests(unittest.TestCase):
    """Test suite for the mediana.py application."""

    def setUp(self):
        """Set up the test environment."""
        # Ensure the mediana.py file exists
        self.app_path = os.path.join(os.getcwd(), "mediana.py")
        self.assertTrue(os.path.exists(self.app_path), 
                        f"Application file not found at {self.app_path}")
        
        # Make sure it's executable
        if sys.platform != "win32":
            os.chmod(self.app_path, 0o755)

    def run_app(self, args=None):
        """
        Run the mediana.py application with the given arguments.
        
        Args:
            args (list): Command-line arguments to pass to the application
            
        Returns:
            tuple: (return_code, stdout, stderr)
        """
        cmd = [sys.executable, self.app_path]
        if args:
            cmd.extend(args)
            
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True
        )
        stdout, stderr = process.communicate()
        # Combine stdout and stderr for checking log messages
        return process.returncode, stdout, stderr, stdout + stderr

    # Basic functionality tests
    
    def test_no_arguments(self):
        """Test that the app runs successfully with no arguments (empty array)."""
        return_code, stdout, stderr, combined_output = self.run_app()
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given no arguments. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Received array: []", combined_output, 
                      f"App should acknowledge receiving an empty array. "
                      f"Output: {combined_output}")

    def test_single_integer(self):
        """Test that the app accepts a single integer argument."""
        return_code, stdout, stderr, combined_output = self.run_app(["42"])
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given a valid integer. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Received array: [42]", combined_output, 
                      f"App should acknowledge receiving the integer. "
                      f"Output: {combined_output}")

    def test_multiple_integers(self):
        """Test that the app accepts multiple integer arguments."""
        test_args = ["1", "2", "3", "4", "5"]
        return_code, stdout, stderr, combined_output = self.run_app(test_args)
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given valid integers. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Received array: [1, 2, 3, 4, 5]", combined_output, 
                      f"App should acknowledge receiving the integers. "
                      f"Output: {combined_output}")

    # Input validation tests
    
    def test_non_integer_input(self):
        """Test that the app handles non-integer inputs appropriately."""
        return_code, stdout, stderr, combined_output = self.run_app(["abc"])
        
        self.assertEqual(return_code, 1, 
                         f"App should exit with code 1 when given non-integer input. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Error processing input", combined_output, 
                      f"App should report an error for non-integer input. "
                      f"Output: {combined_output}")

    def test_mixed_valid_invalid_inputs(self):
        """Test that the app handles a mix of valid and invalid inputs."""
        test_args = ["1", "abc", "3"]
        return_code, stdout, stderr, combined_output = self.run_app(test_args)
        
        self.assertEqual(return_code, 1, 
                         f"App should exit with code 1 when given mixed inputs. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Error processing input", combined_output, 
                      f"App should report an error for mixed inputs. "
                      f"Output: {combined_output}")

    # Edge case tests
    
    def test_large_numbers(self):
        """Test that the app handles large integer values."""
        large_num = "1000000000"  # 1 billion
        return_code, stdout, stderr, combined_output = self.run_app([large_num])
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given large integers. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn(f"Received array: [1000000000]", combined_output, 
                      f"App should correctly process large integers. "
                      f"Output: {combined_output}")

    def test_negative_numbers(self):
        """Test that the app handles negative integer values."""
        test_args = ["-1", "-42", "-100"]
        return_code, stdout, stderr, combined_output = self.run_app(test_args)
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given negative integers. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Received array: [-1, -42, -100]", combined_output, 
                      f"App should correctly process negative integers. "
                      f"Output: {combined_output}")

    def test_zero(self):
        """Test that the app handles zero as input."""
        return_code, stdout, stderr, combined_output = self.run_app(["0"])
        
        self.assertEqual(return_code, 0, 
                         f"App should exit with code 0 when given zero. "
                         f"Got {return_code}. Stderr: {stderr}")
        self.assertIn("Received array: [0]", combined_output, 
                      f"App should correctly process zero. "
                      f"Output: {combined_output}")


if __name__ == "__main__":
    unittest.main()