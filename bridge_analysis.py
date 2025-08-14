# This is a new file for bridge analysis.

class Bridge:
    """
    Represents a bridge and its structural properties.
    """
    def __init__(self, length: float, width: float, depth: float, material_strength: float, modulus_of_elasticity: float):
        """
        Initializes a Bridge object.

        Args:
            length: The length of the bridge in meters.
            width: The width of the bridge in meters.
            depth: The depth (or thickness) of the bridge deck/beam in meters.
            material_strength: The strength of the material in megapascals (MPa).
            modulus_of_elasticity: The Modulus of Elasticity (E) of the material in GigaPascals (GPa).
        """
        self.length = length
        self.width = width
        self.depth = depth
        self.material_strength = material_strength
        self.modulus_of_elasticity = modulus_of_elasticity
        # Placeholder for other properties like design_type, traffic_load, etc.
        self.design_type = "beam"  # Example: "beam", "arch", "suspension"
        self.traffic_load = 100  # Example: Average vehicles per day

    def calculate_moment_of_inertia(self) -> float:
        """
        Calculates the moment of inertia (I) for the rectangular cross-section of the beam.

        Moment of inertia is a measure of a beam's resistance to bending.
        Formula for a rectangular section: I = (width * depth^3) / 12.

        Returns:
            The moment of inertia in meters^4.
        """
        if self.width <= 0 or self.depth <= 0:
            return 0.0
        return (self.width * self.depth**3) / 12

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


def calculate_deflection(load_w: float, length: float, x: float, modulus_of_elasticity: float, moment_of_inertia: float) -> float:
    """
    Calculates the deflection at a point x along a simply supported beam
    subjected to a uniformly distributed load.

    Args:
        load_w: Uniformly distributed load (in kN/m).
        length: Total length of the beam (in m).
        x: Position along the beam where deflection is to be calculated (in m).
        modulus_of_elasticity: The Modulus of Elasticity (E) of the beam material (in GPa).
        moment_of_inertia: The moment of inertia (I) of the beam's cross-section (in m^4).

    Returns:
        The deflection (delta) at point x (in meters).

    Formula for deflection (simply supported beam, uniform load w):
        delta(x) = (w*x / (24*E*I)) * (L^3 - 2*L*x^2 + x^3)
    """
    if length <= 0:
        raise ValueError("Length must be positive.")
    if x < 0 or x > length:
        raise ValueError("Position x must be within the beam length [0, L].")
    if modulus_of_elasticity <= 0:
        raise ValueError("Modulus of Elasticity must be positive.")
    if moment_of_inertia <= 0:
        raise ValueError("Moment of Inertia must be positive.")

    # Convert Modulus of Elasticity from GPa to kPa (kN/m^2) for unit consistency.
    # 1 GPa = 10^9 Pa = 10^6 kPa
    E_in_kPa = modulus_of_elasticity * 1e6

    # Numerator: w*x * (L^3 - 2*L*x^2 + x^3)
    numerator = (load_w * x) * (length**3 - 2 * length * x**2 + x**3)
    # Denominator: 24 * E * I
    denominator = 24 * E_in_kPa * moment_of_inertia

    if denominator == 0:
        # This case should be caught by the checks above, but as a safeguard:
        return 0.0

    deflection = numerator / denominator
    return deflection


if __name__ == "__main__":
    # Example usage:
    # Define bridge parameters
    bridge_length = 50.0  # meters
    bridge_width = 10.0  # meters
    bridge_depth = 1.5  # meters
    material_strength_concrete = 30.0  # MPa (typical for C30 concrete)
    modulus_of_elasticity_concrete = 30.0 # GPa (typical for concrete)

    # Create a Bridge object
    my_bridge = Bridge(length=bridge_length,
                       width=bridge_width,
                       depth=bridge_depth,
                       material_strength=material_strength_concrete,
                       modulus_of_elasticity=modulus_of_elasticity_concrete)

    # Calculate the maximum load
    max_load = my_bridge.calculate_max_load()
    moment_of_inertia = my_bridge.calculate_moment_of_inertia()

    print(f"Bridge Specifications:")
    print(f"  Length: {my_bridge.length} m")
    print(f"  Width: {my_bridge.width} m")
    print(f"  Depth: {my_bridge.depth} m")
    print(f"  Material Strength: {my_bridge.material_strength} MPa")
    print(f"  Modulus of Elasticity: {my_bridge.modulus_of_elasticity} GPa")
    print(f"  Calculated Moment of Inertia: {moment_of_inertia:.4f} m^4")
    print(f"  Calculated Maximum Point Load: {max_load:.2f} kN")


    print("\n--- Analysis for a Simply Supported Beam Example ---")
    # Parameters for analysis
    uniform_load = 10.0  # kN/m (example uniformly distributed load)
    beam_length = 20.0   # meters (example beam length)
    beam_width = 0.5     # meters
    beam_depth = 1.0     # meters
    beam_E = 25.0        # GPa

    analysis_bridge = Bridge(length=beam_length, width=beam_width, depth=beam_depth, material_strength=30, modulus_of_elasticity=beam_E)
    beam_I = analysis_bridge.calculate_moment_of_inertia()

    print(f"\nAnalyzing a beam of {beam_length}m length, {beam_width}m width, {beam_depth}m depth.")
    print(f"Load: {uniform_load} kN/m, E: {beam_E} GPa, I: {beam_I:.4f} m^4")

    # Points along the beam to analyze
    positions = [0, beam_length / 4, beam_length / 2, 3 * beam_length / 4, beam_length]

    print("\n| Position (m) | Shear Force (kN) | Bending Moment (kNm) | Deflection (mm) |")
    print("|--------------|--------------------|------------------------|-----------------|")
    for pos in positions:
        try:
            shear = calculate_shear_force(uniform_load, beam_length, pos)
            moment = calculate_bending_moment(uniform_load, beam_length, pos)
            deflection_m = calculate_deflection(uniform_load, beam_length, pos, beam_E, beam_I)
            deflection_mm = deflection_m * 1000  # Convert meters to millimeters
            print(f"| {pos:<12.2f} | {shear:<18.2f} | {moment:<22.2f} | {deflection_mm:<15.4f} |")
        except ValueError as e:
            print(f"  Error calculating at x = {pos:.2f}m: {e}")

    # Example of calculation outside beam length (should raise error)
    try:
        print("\nAttempting calculation outside beam length (x > L):")
        calculate_shear_force(uniform_load, beam_length, beam_length + 1)
    except ValueError as e:
        print(f"  Caught expected error: {e}")
