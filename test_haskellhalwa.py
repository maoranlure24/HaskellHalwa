# test_haskellhalwa.py
"""
Tests for HaskellHalwa module.
"""

import unittest
from haskellhalwa import HaskellHalwa

class TestHaskellHalwa(unittest.TestCase):
    """Test cases for HaskellHalwa class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HaskellHalwa()
        self.assertIsInstance(instance, HaskellHalwa)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HaskellHalwa()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
