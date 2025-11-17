

# ===== test_module.py =====
import unittest
import sea_level_predictor
import matplotlib as mpl


class SeaLevelPredictorTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected line plot title to be 'Rise in Sea Level'")

    def test_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected, "Expected line plot xlabel to be 'Year'")
        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(actual, expected, "Expected line plot ylabel to be 'Sea Level (inches)'")

    def test_plot_data_points(self):
        actual = len(self.ax.lines[0].get_ydata())
        expected = 171
        self.assertEqual(actual, expected, "Expected different number of data points in line plot 1.")
        actual = len(self.ax.lines[1].get_ydata())
        expected = 51
        self.assertEqual(actual, expected, "Expected different number of data points in line plot 2.")

    def test_plot_data_label(self):
        actual = round(self.ax.lines[0].get_ydata()[-1])
        expected = 15
        self.assertEqual(actual, expected, "Expected different final data point in line plot 1.")
        actual = round(self.ax.lines[1].get_ydata()[-1])
        expected = 14
        self.assertEqual(actual, expected, "Expected different final data point in line plot 2.")


if __name__ == "__main__":
    unittest.main()

