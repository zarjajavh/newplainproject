#!/usr/bin/env python3
"""
Performance acceptance tests for the mediana.py application.
"""
import unittest
import subprocess
import sys
import os
import time


class PerformanceTests(unittest.TestCase):
    """Test cases for verifying the application's performance requirements."""

    def setUp(self):
        """Set up the test environment."""
        # Ensure the mediana.py script exists
        self.script_path = os.path.join(os.getcwd(), "mediana.py")
        self.assertTrue(os.path.exists(self.script_path), 
                        f"Script not found at {self.script_path}")

    def run_app_with_args_and_measure_time(self, args):
        """
        Run the mediana.py application with the given arguments and measure execution time.
        
        Args:
            args (list): List of command-line arguments to pass to the application
            
        Returns:
            tuple: (execution_time, return_code, stdout, stderr)
        """
        cmd = [sys.executable, self.script_path] + args
        start_time = time.time()
        result = subprocess.run(cmd, capture_output=True, text=True)
        end_time = time.time()
        execution_time = end_time - start_time
        
        return (execution_time, result.returncode, result.stdout, result.stderr)

    def test_execution_time_empty_array(self):
        """Test that the application completes in under 1 second for an empty array."""
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time([])
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process an empty array, "
                        f"which exceeds the 1 second requirement.")

    def test_execution_time_small_array(self):
        """Test that the application completes in under 1 second for a small array."""
        args = ["1", "3", "5", "7", "9"]
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time(args)
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process a small array {args}, "
                        f"which exceeds the 1 second requirement.")

    def test_execution_time_medium_array(self):
        """Test that the application completes in under 1 second for a medium-sized array."""
        # Create an array with 100 elements
        args = [str(i) for i in range(100)]
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time(args)
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process a medium array of 100 elements, "
                        f"which exceeds the 1 second requirement.")

    def test_execution_time_large_array(self):
        """Test that the application completes in under 1 second for a large array."""
        # Create an array with 1000 elements
        args = [str(i) for i in range(1000)]
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time(args)
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process a large array of 1000 elements, "
                        f"which exceeds the 1 second requirement.")

    def test_execution_time_with_duplicates(self):
        """Test that the application completes in under 1 second for an array with many duplicates."""
        # Create an array with 500 duplicate elements
        args = ["42"] * 500
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time(args)
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process an array with 500 duplicate elements, "
                        f"which exceeds the 1 second requirement.")

    def test_execution_time_with_mixed_values(self):
        """Test that the application completes in under 1 second for an array with mixed values."""
        # Create an array with mixed positive and negative values
        args = []
        for i in range(250):
            args.append(str(i))
            args.append(str(-i))
        
        execution_time, return_code, stdout, stderr = self.run_app_with_args_and_measure_time(args)
        self.assertLess(execution_time, 1.0, 
                        f"Application took {execution_time:.3f} seconds to process an array with 500 mixed values, "
                        f"which exceeds the 1 second requirement.")


if __name__ == "__main__":
    unittest.main()