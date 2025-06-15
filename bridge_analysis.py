# This is a new file for bridge analysis.

class Bridge:
    """
    Represents a bridge and its structural properties.
    """
    def __init__(self, length: float, width: float, depth: float, material_strength: float):
        """
        Initializes a Bridge object.

        Args:
            length: The length of the bridge in meters.
            width: The width of the bridge in meters.
            depth: The depth (or thickness) of the bridge deck/beam in meters.
            material_strength: The strength of the material in megapascals (MPa).
        """
        self.length = length
        self.width = width
        self.depth = depth
        self.material_strength = material_strength
        # Placeholder for other properties like design_type, traffic_load, etc.
        self.design_type = "beam"  # Example: "beam", "arch", "suspension"
        self.traffic_load = 100  # Example: Average vehicles per day

    def calculate_max_load(self) -> float:
        """
        Calculates the estimated maximum load the bridge can support.

        This is a simplified calculation and may not reflect real-world engineering complexities.
        The formula used here is a placeholder and should be replaced with an
        accurate engineering formula.

        Returns:
            The estimated maximum load in kilonewtons (kN).
        """
        safety_factor = 2.0  # Common safety factor for structural engineering

        if self.length <= 0 or self.width <= 0 or self.depth <= 0:
            return 0.0  # Dimensions must be positive

        # Simplified formula for a beam bridge's max load (illustrative):
        # Max Load is proportional to (material_strength * width * depth^2) / length
        # This formula is a common simplification for a rectangular beam's bending strength.
        # The actual formula would involve section modulus and allowable stress,
        # and units must be consistent.

        # Assuming material_strength is in MPa (which is N/mm^2).
        # To make units consistent for a result in kN, we need to be careful.
        # Let's assume:
        #   length, width, depth are in meters.
        #   material_strength is in MPa (N/mm^2).
        # Convert material_strength to kN/m^2:
        #   1 MPa = 1 N/mm^2 = 10^6 N/m^2 = 1000 kN/m^2.
        # So, material_strength_kn_m2 = self.material_strength * 1000.

        material_strength_kn_m2 = self.material_strength * 1000

        # The formula (width * depth^2) / length gives a term related to m^3/m = m^2.
        # So, (material_strength_kn_m2 * self.width * self.depth**2) / self.length
        # has units: (kN/m^2) * m * m^2 / m = kN * m. This is not load (kN).
        # This indicates the simplified formula needs a different interpretation or adjustment
        # for the units to work out directly to kN.

        # A common structural formula for max bending stress (sigma_max) in a rectangular beam is:
        # sigma_max = (M * c) / I
        # where M is max bending moment, c is distance from neutral axis to outer fiber (depth/2),
        # and I is moment of inertia (width * depth^3 / 12 for a rectangle).
        # For a simply supported beam with a uniformly distributed load (w), M = (w * L^2) / 8.
        # If max_load is a point load (P) at the center, M = (P * L) / 4.
        # Setting sigma_max = material_strength / safety_factor:
        # (material_strength / safety_factor) = ((P * L / 4) * (depth / 2)) / (width * depth^3 / 12)
        # (material_strength / safety_factor) = (P * L * depth / 8) / (width * depth^3 / 12)
        # (material_strength / safety_factor) = (P * L * depth * 12) / (8 * width * depth^3)
        # (material_strength / safety_factor) = (3 * P * L) / (2 * width * depth^2)
        # Solving for P (max point load):
        # P = (2 * material_strength * width * self.depth**2) / (3 * self.length * safety_factor)

        # Let's use this formula.
        # material_strength (MPa = N/mm^2) needs to be converted to kN/m^2 for consistency
        # if P is to be in kN and dimensions in m.
        # 1 N/mm^2 = 10^6 N/m^2 = 1000 kN/m^2
        strength_kn_per_m2 = self.material_strength * 1000

        if safety_factor <= 0: # Safety factor must be positive
            return 0.0

        # P = (2/3) * (strength_kn_per_m2 * self.width * self.depth**2) / (self.length * safety_factor)
        # This provides load in kN.

        # A constant factor 'k' can be introduced to account for load distribution, support conditions etc.
        # For simplicity, we'll use k = 2/3 as derived for a point load on a simply supported beam.
        # This is still a major simplification of real bridge engineering.
        form_factor = 2/3

        max_load = (form_factor * strength_kn_per_m2 * self.width * self.depth**2) / \
                   (self.length * safety_factor)

        return max_load


def calculate_shear_force(load_w: float, length: float, x: float) -> float:
    """
    Calculates the shear force at a point x along a simply supported beam
    subjected to a uniformly distributed load.

    Args:
        load_w: Uniformly distributed load (e.g., in kN/m).
        length: Total length of the beam (e.g., in m).
        x: Position along the beam where shear force is to be calculated (e.g., in m),
           measured from the left support.

    Returns:
        The shear force (V) at point x (e.g., in kN).

    Formula (simply supported beam with uniform load w):
        R_A = R_B = (w * L) / 2  (Reactions at supports A and B)
        V(x) = R_A - w * x
    """
    if length <= 0:
        raise ValueError("Length must be positive.")
    if x < 0 or x > length:
        raise ValueError("Position x must be within the beam length [0, L].")

    reaction_at_support = (load_w * length) / 2
    shear_force_at_x = reaction_at_support - (load_w * x)
    return shear_force_at_x


def calculate_bending_moment(load_w: float, length: float, x: float) -> float:
    """
    Calculates the bending moment at a point x along a simply supported beam
    subjected to a uniformly distributed load.

    Args:
        load_w: Uniformly distributed load (e.g., in kN/m).
        length: Total length of the beam (e.g., in m).
        x: Position along the beam where bending moment is to be calculated (e.g., in m),
           measured from the left support.

    Returns:
        The bending moment (M) at point x (e.g., in kN*m).

    Formula (simply supported beam with uniform load w):
        M(x) = (w * L / 2) * x - (w * x^2 / 2)
    """
    if length <= 0:
        raise ValueError("Length must be positive.")
    if x < 0 or x > length:
        raise ValueError("Position x must be within the beam length [0, L].")

    bending_moment_at_x = (load_w * length / 2) * x - (load_w * x**2 / 2)
    return bending_moment_at_x


if __name__ == "__main__":
    # Example usage:
    # Define bridge parameters
    bridge_length = 50.0  # meters
    bridge_width = 10.0  # meters
    bridge_depth = 1.5  # meters
    material_strength_concrete = 30.0  # MPa (typical for C30 concrete)

    # Create a Bridge object
    my_bridge = Bridge(length=bridge_length,
                       width=bridge_width,
                       depth=bridge_depth,
                       material_strength=material_strength_concrete)

    # Calculate the maximum load
    max_load = my_bridge.calculate_max_load()

    print(f"Bridge Specifications:")
    print(f"  Length: {my_bridge.length} m")
    print(f"  Width: {my_bridge.width} m")
    print(f"  Depth: {my_bridge.depth} m")
    print(f"  Material Strength: {my_bridge.material_strength} MPa")
    print(f"  Design Type: {my_bridge.design_type}") # Example property
    print(f"Calculated Maximum Load: {max_load:.2f} kN")

    # Example with different parameters
    short_strong_bridge = Bridge(length=20.0, width=8.0, depth=2.0, material_strength=40.0) # Stronger material
    max_load_short_strong = short_strong_bridge.calculate_max_load()
    print(f"\nShort Strong Bridge Example:")
    print(f"  Length: {short_strong_bridge.length} m, Width: {short_strong_bridge.width} m, Depth: {short_strong_bridge.depth} m, Strength: {short_strong_bridge.material_strength} MPa")
    print(f"Calculated Maximum Load: {max_load_short_strong:.2f} kN")

    # Example of a bridge with invalid dimension
    invalid_bridge = Bridge(length=0, width=5.0, depth=1.0, material_strength=30)
    max_load_invalid = invalid_bridge.calculate_max_load()
    print(f"\nInvalid Bridge Example (Length=0):")
    print(f"Calculated Maximum Load: {max_load_invalid:.2f} kN")

    print("\n--- Shear Force and Bending Moment Calculations ---")
    # Parameters for shear/moment calculations
    uniform_load = 10.0  # kN/m (example uniformly distributed load)
    beam_length = 10.0   # meters (example beam length)

    # Points along the beam to calculate shear and moment
    positions = [0, beam_length / 4, beam_length / 2, 3 * beam_length / 4, beam_length]

    print(f"\nCalculating for a beam of length {beam_length}m with uniform load {uniform_load} kN/m:")
    for pos in positions:
        try:
            shear = calculate_shear_force(uniform_load, beam_length, pos)
            moment = calculate_bending_moment(uniform_load, beam_length, pos)
            print(f"  At x = {pos:.2f}m: Shear Force = {shear:.2f} kN, Bending Moment = {moment:.2f} kN*m")
        except ValueError as e:
            print(f"  Error calculating at x = {pos:.2f}m: {e}")

    # Example of calculation outside beam length (should raise error)
    try:
        print("\nExample of calculation outside beam length (x=12m for 10m beam):")
        calculate_shear_force(uniform_load, beam_length, 12)
    except ValueError as e:
        print(f"  Error as expected: {e}")
