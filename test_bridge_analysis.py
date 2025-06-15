import unittest
from bridge_analysis import Bridge, calculate_shear_force, calculate_bending_moment

class TestBridgeAnalysis(unittest.TestCase):
    def test_calculate_max_load_valid_inputs(self):
        """Test Bridge.calculate_max_load with typical valid inputs."""
        # Parameters from bridge_analysis.py example
        length = 50.0  # m
        width = 10.0  # m
        depth = 1.5  # m
        material_strength_mpa = 30.0  # MPa

        bridge = Bridge(length=length, width=width, depth=depth, material_strength=material_strength_mpa)

        # Expected calculation based on formula in bridge_analysis.py:
        # P = (2/3) * (strength_kn_per_m2 * width * depth^2) / (length * safety_factor)
        # strength_kn_per_m2 = material_strength_mpa * 1000
        # safety_factor = 2.0
        strength_kn_per_m2 = material_strength_mpa * 1000
        safety_factor = 2.0
        form_factor = 2/3

        expected_max_load = (form_factor * strength_kn_per_m2 * width * depth**2) / \
                            (length * safety_factor)

        calculated_max_load = bridge.calculate_max_load()
        self.assertIsInstance(calculated_max_load, float)
        self.assertGreater(calculated_max_load, 0)
        self.assertAlmostEqual(calculated_max_load, expected_max_load, places=5)

    def test_calculate_max_load_zero_length(self):
        """Test Bridge.calculate_max_load with zero length."""
        bridge = Bridge(length=0, width=10.0, depth=1.5, material_strength=30.0)
        self.assertEqual(bridge.calculate_max_load(), 0.0)

    def test_calculate_max_load_zero_width(self):
        """Test Bridge.calculate_max_load with zero width."""
        bridge = Bridge(length=50.0, width=0, depth=1.5, material_strength=30.0)
        self.assertEqual(bridge.calculate_max_load(), 0.0)

    def test_calculate_max_load_zero_depth(self):
        """Test Bridge.calculate_max_load with zero depth."""
        bridge = Bridge(length=50.0, width=10.0, depth=0, material_strength=30.0)
        self.assertEqual(bridge.calculate_max_load(), 0.0)

    def test_calculate_max_load_negative_dimension(self):
        """Test Bridge.calculate_max_load with a negative dimension (e.g., length)."""
        bridge_neg_length = Bridge(length=-50.0, width=10.0, depth=1.5, material_strength=30.0)
        self.assertEqual(bridge_neg_length.calculate_max_load(), 0.0)

        bridge_neg_width = Bridge(length=50.0, width=-10.0, depth=1.5, material_strength=30.0)
        self.assertEqual(bridge_neg_width.calculate_max_load(), 0.0)

        bridge_neg_depth = Bridge(length=50.0, width=10.0, depth=-1.5, material_strength=30.0)
        self.assertEqual(bridge_neg_depth.calculate_max_load(), 0.0)

    def test_calculate_max_load_zero_material_strength(self):
        """Test Bridge.calculate_max_load with zero material strength."""
        bridge = Bridge(length=50.0, width=10.0, depth=1.5, material_strength=0)
        self.assertEqual(bridge.calculate_max_load(), 0.0)

    # --- Tests for calculate_shear_force ---
    def test_calculate_shear_force_valid_inputs(self):
        """Test calculate_shear_force with typical valid inputs."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        x = 2.5  # m
        # Expected: R_A - load_w * x = (10*10)/2 - 10*2.5 = 50 - 25 = 25.0
        expected_shear = 25.0
        self.assertAlmostEqual(calculate_shear_force(load_w, length, x), expected_shear, places=5)

    def test_calculate_shear_force_at_supports(self):
        """Test calculate_shear_force at the supports."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        # At x = 0 (left support), V(x) = R_A = (w*L)/2
        expected_shear_at_left = (load_w * length) / 2
        self.assertAlmostEqual(calculate_shear_force(load_w, length, 0), expected_shear_at_left, places=5)
        # At x = L (right support), V(x) = R_A - w*L = (w*L)/2 - w*L = -(w*L)/2
        expected_shear_at_right = - (load_w * length) / 2
        self.assertAlmostEqual(calculate_shear_force(load_w, length, length), expected_shear_at_right, places=5)

    def test_calculate_shear_force_at_midpoint(self):
        """Test calculate_shear_force at the midpoint of the beam."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        # At x = L/2, V(x) = (w*L)/2 - w*(L/2) = 0
        expected_shear_at_midpoint = 0.0
        self.assertAlmostEqual(calculate_shear_force(load_w, length, length / 2), expected_shear_at_midpoint, places=5)

    def test_calculate_shear_force_invalid_length(self):
        """Test calculate_shear_force with invalid length."""
        with self.assertRaisesRegex(ValueError, "Length must be positive."):
            calculate_shear_force(load_w=10.0, length=0, x=1.0)
        with self.assertRaisesRegex(ValueError, "Length must be positive."):
            calculate_shear_force(load_w=10.0, length=-5.0, x=1.0)

    def test_calculate_shear_force_invalid_x(self):
        """Test calculate_shear_force with x outside the beam's span."""
        load_w = 10.0
        length = 10.0
        with self.assertRaisesRegex(ValueError, "Position x must be within the beam length"):
            calculate_shear_force(load_w, length, -1.0) # x < 0
        with self.assertRaisesRegex(ValueError, "Position x must be within the beam length"):
            calculate_shear_force(load_w, length, length + 1.0) # x > L

    # --- Tests for calculate_bending_moment ---
    def test_calculate_bending_moment_valid_inputs(self):
        """Test calculate_bending_moment with typical valid inputs."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        x = 2.5  # m
        # Expected: (w*L/2)*x - (w*x^2)/2 = (10*10/2)*2.5 - (10*2.5^2)/2
        # = 50 * 2.5 - (10 * 6.25) / 2 = 125 - 31.25 = 93.75
        expected_moment = 93.75
        self.assertAlmostEqual(calculate_bending_moment(load_w, length, x), expected_moment, places=5)

    def test_calculate_bending_moment_at_supports(self):
        """Test calculate_bending_moment at the supports (should be zero)."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        # At x = 0, M(x) = 0
        self.assertAlmostEqual(calculate_bending_moment(load_w, length, 0), 0.0, places=5)
        # At x = L, M(x) = (w*L/2)*L - (w*L^2)/2 = (w*L^2)/2 - (w*L^2)/2 = 0
        self.assertAlmostEqual(calculate_bending_moment(load_w, length, length), 0.0, places=5)

    def test_calculate_bending_moment_at_midpoint(self):
        """Test calculate_bending_moment at the midpoint (max moment for UDL)."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        x_mid = length / 2
        # Max Moment M(L/2) = (w*L^2)/8
        expected_max_moment = (load_w * length**2) / 8
        self.assertAlmostEqual(calculate_bending_moment(load_w, length, x_mid), expected_max_moment, places=5)

    def test_calculate_bending_moment_invalid_length(self):
        """Test calculate_bending_moment with invalid length."""
        with self.assertRaisesRegex(ValueError, "Length must be positive."):
            calculate_bending_moment(load_w=10.0, length=0, x=1.0)
        with self.assertRaisesRegex(ValueError, "Length must be positive."):
            calculate_bending_moment(load_w=10.0, length=-5.0, x=1.0)

    def test_calculate_bending_moment_invalid_x(self):
        """Test calculate_bending_moment with x outside the beam's span."""
        load_w = 10.0
        length = 10.0
        with self.assertRaisesRegex(ValueError, "Position x must be within the beam length"):
            calculate_bending_moment(load_w, length, -1.0) # x < 0
        with self.assertRaisesRegex(ValueError, "Position x must be within the beam length"):
            calculate_bending_moment(load_w, length, length + 1.0) # x > L

if __name__ == '__main__':
    unittest.main()
