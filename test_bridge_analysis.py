import unittest
from bridge_analysis import Bridge, calculate_shear_force, calculate_bending_moment, calculate_deflection

class TestBridgeAnalysis(unittest.TestCase):
    def setUp(self):
        """Set up common parameters for tests."""
        self.length = 50.0
        self.width = 10.0
        self.depth = 1.5
        self.material_strength = 30.0
        self.modulus_of_elasticity = 30.0  # GPa, typical for concrete
        self.bridge = Bridge(
            length=self.length,
            width=self.width,
            depth=self.depth,
            material_strength=self.material_strength,
            modulus_of_elasticity=self.modulus_of_elasticity
        )

    def test_calculate_max_load_valid_inputs(self):
        """Test Bridge.calculate_max_load with typical valid inputs."""
        # Expected calculation based on formula in bridge_analysis.py:
        # P = (2/3) * (strength_kn_per_m2 * width * depth^2) / (length * safety_factor)
        strength_kn_per_m2 = self.material_strength * 1000
        safety_factor = 2.0
        form_factor = 2/3
        expected_max_load = (form_factor * strength_kn_per_m2 * self.width * self.depth**2) / \
                            (self.length * safety_factor)
        calculated_max_load = self.bridge.calculate_max_load()
        self.assertIsInstance(calculated_max_load, float)
        self.assertGreater(calculated_max_load, 0)
        self.assertAlmostEqual(calculated_max_load, expected_max_load, places=5)

    def test_calculate_max_load_zero_dimension(self):
        """Test Bridge.calculate_max_load with zero dimensions."""
        bridge_zero_len = Bridge(0, self.width, self.depth, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_zero_len.calculate_max_load(), 0.0)
        bridge_zero_width = Bridge(self.length, 0, self.depth, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_zero_width.calculate_max_load(), 0.0)
        bridge_zero_depth = Bridge(self.length, self.width, 0, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_zero_depth.calculate_max_load(), 0.0)

    def test_calculate_max_load_negative_dimension(self):
        """Test Bridge.calculate_max_load with a negative dimension."""
        bridge_neg_len = Bridge(-50.0, self.width, self.depth, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_neg_len.calculate_max_load(), 0.0)

    def test_calculate_max_load_zero_material_strength(self):
        """Test Bridge.calculate_max_load with zero material strength."""
        bridge = Bridge(self.length, self.width, self.depth, 0, self.modulus_of_elasticity)
        self.assertEqual(bridge.calculate_max_load(), 0.0)

    def test_calculate_moment_of_inertia(self):
        """Test the calculate_moment_of_inertia method."""
        # I = (width * depth^3) / 12
        expected_inertia = (self.width * self.depth**3) / 12
        self.assertAlmostEqual(self.bridge.calculate_moment_of_inertia(), expected_inertia, places=5)

        # Test edge cases
        bridge_zero_width = Bridge(self.length, 0, self.depth, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_zero_width.calculate_moment_of_inertia(), 0.0)
        bridge_zero_depth = Bridge(self.length, self.width, 0, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_zero_depth.calculate_moment_of_inertia(), 0.0)
        bridge_neg_dims = Bridge(self.length, -10, -1.5, self.material_strength, self.modulus_of_elasticity)
        self.assertEqual(bridge_neg_dims.calculate_moment_of_inertia(), 0.0)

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

    # --- Tests for calculate_deflection ---
    def test_calculate_deflection_valid_inputs(self):
        """Test calculate_deflection with typical valid inputs."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        x = 2.5  # m
        E = 30.0  # GPa
        I = self.bridge.calculate_moment_of_inertia()
        if self.bridge.length != length or self.bridge.width != 10.0 or self.bridge.depth != 1.5:
             # Need a specific bridge for this test
             temp_bridge = Bridge(length=length, width=10.0, depth=1.5, material_strength=30, modulus_of_elasticity=E)
             I = temp_bridge.calculate_moment_of_inertia()

        E_in_kPa = E * 1e6
        # delta(x) = (w*x / (24*E*I)) * (L^3 - 2*L*x^2 + x^3)
        expected_deflection = (load_w * x / (24 * E_in_kPa * I)) * (length**3 - 2 * length * x**2 + x**3)
        calculated_deflection = calculate_deflection(load_w, length, x, E, I)
        self.assertAlmostEqual(calculated_deflection, expected_deflection, places=8)

    def test_calculate_deflection_at_supports(self):
        """Test deflection at supports (should be zero)."""
        load_w = 10.0
        length = 10.0
        E = 30.0
        I = 0.02 # Dummy I
        # Deflection at x=0 should be 0
        self.assertAlmostEqual(calculate_deflection(load_w, length, 0, E, I), 0.0, places=8)
        # Deflection at x=L should be 0
        self.assertAlmostEqual(calculate_deflection(load_w, length, length, E, I), 0.0, places=8)

    def test_calculate_deflection_at_midpoint(self):
        """Test deflection at the midpoint (maximum deflection)."""
        load_w = 10.0  # kN/m
        length = 10.0  # m
        E = 30.0  # GPa
        # Use a bridge with these dimensions to get I
        temp_bridge = Bridge(length=length, width=2.0, depth=0.5, material_strength=30, modulus_of_elasticity=E)
        I = temp_bridge.calculate_moment_of_inertia()

        E_in_kPa = E * 1e6
        # Max deflection formula: delta_max = (5 * w * L^4) / (384 * E * I)
        expected_max_deflection = (5 * load_w * length**4) / (384 * E_in_kPa * I)
        calculated_deflection = calculate_deflection(load_w, length, length / 2, E, I)
        self.assertAlmostEqual(calculated_deflection, expected_max_deflection, places=8)

    def test_calculate_deflection_invalid_inputs(self):
        """Test calculate_deflection with various invalid inputs."""
        load_w = 10.0; length = 10.0; x = 5.0; E = 30.0; I = 0.02;
        with self.assertRaisesRegex(ValueError, "Length must be positive"):
            calculate_deflection(load_w, 0, x, E, I)
        with self.assertRaisesRegex(ValueError, "Position x must be within the beam length"):
            calculate_deflection(load_w, length, -1, E, I)
        with self.assertRaisesRegex(ValueError, "Modulus of Elasticity must be positive"):
            calculate_deflection(load_w, length, x, 0, I)
        with self.assertRaisesRegex(ValueError, "Moment of Inertia must be positive"):
            calculate_deflection(load_w, length, x, E, 0)

if __name__ == '__main__':
    unittest.main()
