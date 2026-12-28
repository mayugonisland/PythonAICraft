# test_pythonaicraft.py
"""
Tests for PythonAICraft module.
"""

import unittest
from pythonaicraft import PythonAICraft

class TestPythonAICraft(unittest.TestCase):
    """Test cases for PythonAICraft class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = PythonAICraft()
        self.assertIsInstance(instance, PythonAICraft)
        
    def test_run_method(self):
        """Test the run method."""
        instance = PythonAICraft()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
