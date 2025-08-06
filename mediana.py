#!/usr/bin/env python3
"""
Entry point for the console application.
"""
import sys
import logging


def setup_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler()]
    )
    return logging.getLogger(__name__)


def parse_integer_array(args):
    """
    Parse command line arguments into an array of integers.
    
    Args:
        args (list): Command line arguments to parse
        
    Returns:
        list: List of integers parsed from arguments
        
    Raises:
        ValueError: If any argument cannot be converted to an integer
    """
    integers = []
    
    if not args:
        return integers
    
    for arg in args:
        try:
            value = int(arg)
            integers.append(value)
        except ValueError:
            raise ValueError(f"Invalid input: '{arg}' is not a valid integer")
    
    return integers


def display_array(array):
    """
    Display the array to the console.
    
    Args:
        array (list): The array to display
    """
    if not array:
        print("Array is empty")
    else:
        print("Array:", array)


def main():
    """
    Main entry point for the application.
    
    Returns:
        int: Exit code (0 for success, non-zero for errors)
    """
    try:
        logger = setup_logging()

        logger.info("Application started")
        
        # Get integer array from command line arguments
        try:
            integers = parse_integer_array(sys.argv[1:])
            logger.info(f"Received integer array: {integers}")
            
            # Display the array
            display_array(integers)
            
        except ValueError as e:
            logger.error(f"Error parsing input: {e}")
            return 1
        
        logger.debug("Application completed successfully")
        return 0
    except Exception as e:
        # If logger is not defined (e.g., setup_logging failed), use root logger
        try:
            logger.error(f"An error occurred: {e}", exc_info=True)
        except UnboundLocalError:
            # Fallback to root logger if logger is not defined
            logging.error(f"An error occurred during application startup: {e}", exc_info=True)
        
        return 1


if __name__ == "__main__":
    sys.exit(main())