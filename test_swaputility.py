# test_swaputility.py
"""
Tests for SwapUtility module.
"""

import unittest
from swaputility import SwapUtility

class TestSwapUtility(unittest.TestCase):
    """Test cases for SwapUtility class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SwapUtility()
        self.assertIsInstance(instance, SwapUtility)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SwapUtility()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
