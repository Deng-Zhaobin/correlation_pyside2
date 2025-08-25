import unittest
import os
import numpy as np
import sys

# Add the root directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import calculator

class TestCalculator(unittest.TestCase):

    def setUp(self):
        # Create dummy CSV files for testing
        self.test_data_dir = "tests/data"
        os.makedirs(self.test_data_dir, exist_ok=True)

        self.csv1_path = os.path.join(self.test_data_dir, "test1.csv")
        with open(self.csv1_path, "w") as f:
            f.write("header1\n1\n2\n3\n4\n5")

        self.csv2_path = os.path.join(self.test_data_dir, "test2.csv")
        with open(self.csv2_path, "w") as f:
            f.write("header1,header2\n10,20\n11,21\n12,22\n13,23\n14,24")

        self.csv3_path = os.path.join(self.test_data_dir, "test3.csv")
        with open(self.csv3_path, "w") as f:
            f.write("h1,h2,h3\n1,10,100\n2,20,200\n3,30,300")

    def tearDown(self):
        # Clean up dummy files
        os.remove(self.csv1_path)
        os.remove(self.csv2_path)
        os.remove(self.csv3_path)
        os.rmdir(self.test_data_dir)

    def test_get_data_from_csv(self):
        # Test 1-column case
        data1 = calculator.get_data_from_csv(self.csv1_path)
        self.assertEqual(len(data1), 1)
        np.testing.assert_array_equal(data1[0], np.array([1, 2, 3, 4, 5]))

        # Test 2-column case
        data2 = calculator.get_data_from_csv(self.csv2_path)
        self.assertEqual(len(data2), 1)
        np.testing.assert_array_equal(data2[0], np.array([20, 21, 22, 23, 24]))

        # Test multi-column case
        data3 = calculator.get_data_from_csv(self.csv3_path)
        self.assertEqual(len(data3), 2)
        np.testing.assert_array_equal(data3[0], np.array([10, 20, 30]))
        np.testing.assert_array_equal(data3[1], np.array([100, 200, 300]))

    def test_calculate_correlation(self):
        data1 = [np.array([1, 2, 3])]
        data2 = [np.array([2, 4, 6])]

        # Cosine Similarity
        result_cos = calculator.calculate_correlation(data1, data2, "Cosine Similarity")
        self.assertAlmostEqual(result_cos[0], 1.0)

        # Pearson
        result_pearson = calculator.calculate_correlation(data1, data2, "Pearson Correlation")
        self.assertAlmostEqual(result_pearson[0], 1.0)

        # SAM
        result_sam = calculator.calculate_correlation(data1, data2, "Spectral Angle Mapping")
        self.assertAlmostEqual(result_sam[0], 0.0, places=5)

if __name__ == '__main__':
    unittest.main()
