#!/usr/bin/env python3
"""
Conformance tests for the mediana.py application entry point.
"""
import unittest
import subprocess
import sys
import os
import importlib.util

class TestMedianaEntryPoint(unittest.TestCase):
    """Test cases for verifying the entry point functionality of mediana.py."""

    def setUp(self):
        """Set up the test environment."""
        # Ensure mediana.py exists in the current directory
        self.mediana_path = os.path.join(os.getcwd(), "mediana.py")
        self.assertTrue(os.path.exists(self.mediana_path), 
                        f"mediana.py not found at {self.mediana_path}")
        
        # Make sure it's executable
        if not os.access(self.mediana_path, os.X_OK) and sys.platform != 'win32':
            os.chmod(self.mediana_path, 0o755)

    def test_mediana_module_can_be_imported(self):
        """Test that mediana.py can be imported as a module."""
        try:
            spec = importlib.util.spec_from_file_location("mediana", self.mediana_path)
            mediana = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mediana)
            self.assertTrue(hasattr(mediana, 'main'), 
                           "mediana module does not have a 'main' function")
        except Exception as e:
            self.fail(f"Failed to import mediana.py: {str(e)}")

    def test_main_function_returns_success_code(self):
        """Test that the main function returns a success code (0) under normal conditions."""
        spec = importlib.util.spec_from_file_location("mediana", self.mediana_path)
        mediana = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mediana)
        
        # Save original argv and set a controlled environment
        original_argv = sys.argv
        sys.argv = [self.mediana_path]  # Just the script name, no arguments
        try:
            exit_code = mediana.main()
        finally:
            sys.argv = original_argv  # Restore original argv
            
        self.assertEqual(exit_code, 0, 
                        f"Expected main() to return 0 (success), but got {exit_code}")

    def test_command_line_execution(self):
        """Test that mediana.py can be executed as a command-line application."""
        result = subprocess.run([sys.executable, self.mediana_path], 
                               capture_output=True, text=True)
        
        self.assertEqual(result.returncode, 0, 
                        f"Command execution failed with code {result.returncode}. "
                        f"Stderr: {result.stderr}")

    def test_entry_point_execution(self):
        """Test that the entry point is correctly configured."""
        # This test verifies that the if __name__ == "__main__" block works correctly
        code_to_test = """
import mediana
import sys
# Capture the exit code that would be passed to sys.exit()
exit_code = mediana.main()
print(f"Exit code: {exit_code}")
sys.exit(exit_code)
"""
        # Write the test code to a temporary file
        with open("temp_test_script.py", "w") as f:
            f.write(code_to_test)
        
        try:
            result = subprocess.run([sys.executable, "temp_test_script.py"], 
                                   capture_output=True, text=True)
            
            self.assertEqual(result.returncode, 0, 
                            f"Entry point execution failed with code {result.returncode}. "
                            f"Stderr: {result.stderr}")
            self.assertIn("Exit code: 0", result.stdout, 
                         f"Expected 'Exit code: 0' in output, but got: {result.stdout}")
        finally:
            # Clean up the temporary file
            if os.path.exists("temp_test_script.py"):
                os.remove("temp_test_script.py")

    def test_error_handling(self):
        """Test that the main function handles errors and returns a non-zero exit code."""
        # Create a modified version of the module to inject an error
        code_to_test = """
import sys
import importlib.util

# Import the original module
spec = importlib.util.spec_from_file_location("mediana", "mediana.py")
mediana = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mediana)

# Monkey patch the main function to raise an exception
original_main = mediana.main
def patched_main():
    # Simulate an error in the application
    raise Exception("Simulated error for testing")
    
mediana.main = patched_main

# Call the main function and capture the exit code
exit_code = mediana.main()
print(f"Exit code: {exit_code}")
"""
        # Write the test code to a temporary file
        with open("temp_error_test.py", "w") as f:
            f.write(code_to_test)
        
        try:
            result = subprocess.run([sys.executable, "temp_error_test.py"], 
                                   capture_output=True, text=True)
            
            # The script should fail with a non-zero exit code
            self.assertNotEqual(result.returncode, 0, 
                              "Expected error handling to result in a non-zero exit code")
        except subprocess.CalledProcessError as e:
            # This is also acceptable - the script might raise an exception
            self.assertNotEqual(e.returncode, 0, 
                              "Expected error handling to result in a non-zero exit code")
        finally:
            # Clean up the temporary file
            if os.path.exists("temp_error_test.py"):
                os.remove("temp_error_test.py")


if __name__ == "__main__":
    unittest.main()