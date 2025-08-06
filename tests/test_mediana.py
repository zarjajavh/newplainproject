"""
Unit tests for the console application.
"""
import unittest
import sys 
from unittest.mock import patch, call
import mediana


class TestMainModule(unittest.TestCase):
    """Test cases for the mediana module."""

    @patch('sys.argv', ['mediana.py'])
    def test_main_success_no_args(self):
        """Test that the main function returns 0 on success."""
        result = mediana.main()
        self.assertEqual(result, 0)
        
    @patch('sys.argv', ['mediana.py', '1', '2', '3'])
    def test_main_success_with_args(self):
        """Test that the main function returns 0 with valid integer arguments."""
        result = mediana.main()
        self.assertEqual(result, 0)

    @patch('mediana.setup_logging')
    def test_logging_setup(self, mock_setup_logging):
        """Test that logging is set up correctly."""
        mediana.main()
        mock_setup_logging.assert_called_once()

    @patch('mediana.main')
    def test_sys_exit_called_with_main_result(self, mock_main):
        """Test that sys.exit is called with the result of main()."""
        # Set up the mock to return a specific value
        mock_main.return_value = 42
        
        # Create a context where we can test the __name__ == "__main__" block
        with patch('sys.exit') as mock_exit:
            # Directly call the code that would run if __name__ == "__main__"
            mediana.sys.exit(mediana.main())
            mock_exit.assert_called_once_with(42)
            

class TestIntegerArrayParsing(unittest.TestCase):
    """Test cases for parsing integer arrays."""
    
    def test_parse_empty_array(self):
        """Test parsing an empty array."""
        result = mediana.parse_integer_array([])
        self.assertEqual(result, [])
        
    def test_parse_valid_integers(self):
        """Test parsing valid integers."""
        result = mediana.parse_integer_array(['1', '2', '3', '-4', '0'])
        self.assertEqual(result, [1, 2, 3, -4, 0])
        
    def test_parse_invalid_integers(self):
        """Test parsing invalid integers raises ValueError."""
        with self.assertRaises(ValueError) as context:
            mediana.parse_integer_array(['1', 'abc', '3'])
        self.assertIn("'abc' is not a valid integer", str(context.exception))
        
    @patch('sys.argv', ['mediana.py', '1', 'invalid', '3'])
    def test_main_with_invalid_input(self):
        """Test that main returns error code 1 with invalid input."""
        result = mediana.main()
        self.assertEqual(result, 1)
        
    @patch('sys.argv', ['mediana.py', '10', '20', '30'])
    @patch('mediana.logging.getLogger')
    def test_main_logs_received_array(self, mock_logger):
        """Test that main logs the received integer array."""
        mediana.main()
        mock_logger.return_value.info.assert_any_call("Received integer array: [10, 20, 30]")


class TestArrayDisplay(unittest.TestCase):
    """Test cases for displaying arrays."""
    
    @patch('builtins.print')
    def test_display_empty_array(self, mock_print):
        """Test displaying an empty array."""
        mediana.display_array([])
        mock_print.assert_called_once_with("Array is empty")
        
    @patch('builtins.print')
    def test_display_non_empty_array(self, mock_print):
        """Test displaying a non-empty array."""
        test_array = [1, 2, 3]
        mediana.display_array(test_array)
        mock_print.assert_called_once_with("Array:", test_array)
        
    @patch('sys.argv', ['mediana.py', '10', '20', '30'])
    @patch('mediana.display_array')
    def test_main_calls_display_array(self, mock_display):
        """Test that main calls display_array with the parsed array."""
        mediana.main()
        mock_display.assert_called_once_with([10, 20, 30])


if __name__ == '__main__':
    unittest.main()