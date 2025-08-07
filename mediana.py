#!/usr/bin/env python3
"""
Entry point for the console application.
"""
import argparse
import sys
import logging


def setup_logging():
    """Configure logging for the application."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[logging.StreamHandler(sys.stdout),
                  logging.StreamHandler(sys.stderr)]
    )
    return logging.getLogger(__name__)


def parse_arguments(args=None):
    """
    Parse command line arguments.
    
    Returns:
        argparse.Namespace: Parsed command line arguments
    """
    parser = argparse.ArgumentParser(description='Process an array of integers.')
    parser.add_argument('integers', metavar='N', type=int, nargs='*',
                        help='an array of integers')
    parser.add_argument('--file', '-f', type=str,
                        help='path to a file containing integers (one per line)')
    
    return parser.parse_args(args)


def validate_array(array):
    """
    Validate that the input is a non-empty array of integers.
    
    Args:
        array (list): The array to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not array:
        return False
    
    return True


def sort_array(array):
    """
    Sort an array of integers in ascending order.
    
    Args:
        array (list): The array of integers to sort
        
    Returns:
        list: The sorted array
    """
    try:
        return sorted(array)
    except Exception as e:
        raise ValueError(f"Error sorting array: {e}")

def display_array(array):
    """
    Display an array of integers in a formatted way.
    
    Args:
        array (list): The array of integers to display
        
    Returns:
        None
    """
    try:
        print(f"Array: {array}")
    except Exception as e:
        raise ValueError(f"Error displaying array: {e}")

def calculate_median(array):
    """
    Calculate the median value of an array of integers.
    
    Args:
        array (list): The array of integers
        
    Returns:
        float: The median value
    """
    try:
        sorted_arr = sorted(array)
        n = len(sorted_arr)
        if n == 0:
            raise ValueError("Cannot calculate median of an empty array")
        if n % 2 == 1:
            return sorted_arr[n // 2]
        else:
            return (sorted_arr[n // 2 - 1] + sorted_arr[n // 2]) / 2
    except Exception as e:
        raise ValueError(f"Error calculating median: {e}")

def main():
    """
    Main entry point for the application.
    
    Returns:
        int: Exit code (0 for success, non-zero for errors)
    """
    try:
        logger = setup_logging()
        logger.debug("Application started")
        
        # Parse command line arguments
        args = parse_arguments(None)
        
        # Get integers from command line or file
        integers = args.integers
        if args.file:
            try:
                with open(args.file, 'r') as f:
                    file_integers = [int(line.strip()) for line in f if line.strip()]
                    integers.extend(file_integers)
            except (IOError, ValueError) as e:
                logger.error(f"Error reading integers from file: {e}")
                print(f"Error reading integers from file: {e}", file=sys.stderr)
                return 1
        
        if not validate_array(integers):
            logger.error("Error: Please provide at least one integer.")
            print("Error: Please provide at least one integer.", file=sys.stderr)
            return 1
        
        # Display the array
        try:
            display_array(integers)
            logger.info(f"Displayed array: {integers}")
        except ValueError as e:
            logger.error(f"Error: {e}")
            print(f"Error: {e}", file=sys.stderr)
            return 1
        
        # Sort the array
        try:
            sorted_integers = sort_array(integers)
            logger.info(f"Sorted array: {sorted_integers}")
        except ValueError as e:
            logger.error(f"Error: {e}")
            print(f"Error: {e}", file=sys.stderr)
            return 1
        
        # Calculate and display the median
        try:
            median = calculate_median(sorted_integers)
            logger.info(f"Median value: {median}")
        except ValueError as e:
            logger.error(f"Error: {e}")
            print(f"Error: {e}", file=sys.stderr)
            return 1
        
        # Print to stdout for test visibility and log the message
        print(f"Received array of integers: {integers}\nSorted array: {sorted_integers}\nMedian value: {median}")
        logger.debug("Application completed successfully")
        return 0
    except Exception as e:
        # If logger is not defined (e.g., setup_logging failed), use root logger
        print(f"An error occurred: {e}", file=sys.stderr)
        try:
            logger.error(f"An error occurred: {e}", exc_info=True)
        except UnboundLocalError:
            # Fallback to root logger if logger is not defined
            logging.error(f"An error occurred during application startup: {e}", exc_info=True)
        
        return 1


if __name__ == "__main__":
    sys.exit(main())