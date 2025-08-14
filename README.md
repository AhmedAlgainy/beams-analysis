# Concrete Bridge Analysis Tools (أدوات تحليل الجسور الخرسانية)

This Python module provides basic tools for analyzing concrete bridge structures, focusing on simply supported beams.
(توفر وحدة بايثون هذه أدوات أساسية لتحليل الهياكل الخرسانية للجسور، مع التركيز على الكمرات بسيطة الإسناد.)

## Features (الميزات)

*   **Bridge Class (`Bridge`)**:
    *   Represents a bridge with properties like `length`, `width`, `depth`, `material_strength`, and `modulus_of_elasticity`.
    *   `calculate_moment_of_inertia()`: Calculates the moment of inertia (`I`) for the beam's rectangular cross-section.
    *   `calculate_max_load()`: Estimates the maximum point load a simply supported beam bridge can withstand at its center.
        *   **Assumption (افتراض)**: This calculation is based on the formula `P = (2/3) * (strength_kn_per_m2 * width * depth^2) / (length * safety_factor)`, assuming a simply supported rectangular beam with a point load at the center. It uses a safety factor of 2.0. This is a simplified model.
        *   (يمثل جسرًا بخصائص مثل `length`، `width`، `depth`، `material_strength`، و `modulus_of_elasticity`.)
        *   (`calculate_moment_of_inertia()`: تحسب عزم القصور الذاتي (`I`) للمقطع العرضي المستطيل للكمرة.)
        *   (`calculate_max_load()`: تقدر أقصى حمل نقطي يمكن أن يتحمله جسر ذو كمرة بسيطة الإسناد في منتصفه.)

*   **Shear Force Calculation (`calculate_shear_force`)**:
    *   Calculates the shear force at a point `x` along a simply supported beam subjected to a uniformly distributed load `load_w`.
    *   **Formula (الصيغة)**: `V(x) = (load_w * length / 2) - load_w * x`
    *   (تحسب قوة القص عند النقطة `x` على طول كمرة بسيطة الإسناد معرضة لحمل موزع بانتظام `load_w`.)

*   **Bending Moment Calculation (`calculate_bending_moment`)**:
    *   Calculates the bending moment at a point `x` along a simply supported beam subjected to a uniformly distributed load `load_w`.
    *   **Formula (الصيغة)**: `M(x) = (load_w * length / 2) * x - (load_w * x^2 / 2)`
    *   (تحسب عزم الانحناء عند النقطة `x` على طول كمرة بسيطة الإسناد معرضة لحمل موزع بانتظام `load_w`.)

*   **Deflection Calculation (`calculate_deflection`)**:
    *   Calculates the deflection (bending) at a point `x` along a simply supported beam subjected to a uniformly distributed load `load_w`.
    *   **Formula (الصيغة)**: `delta(x) = (w*x / (24*E*I)) * (L^3 - 2*L*x^2 + x^3)`
    *   (تحسب الانحراف (الانثناء) عند النقطة `x` على طول كمرة بسيطة الإسناد معرضة لحمل موزع بانتظام `load_w`.)


## Usage (الاستخدام)

```python
from bridge_analysis import Bridge, calculate_shear_force, calculate_bending_moment, calculate_deflection

# --- Bridge Class Example ---
# Define bridge parameters
bridge_length = 50.0  # meters
bridge_width = 10.0  # meters
bridge_depth = 1.5  # meters
concrete_strength = 30.0  # MPa
concrete_E = 30.0 # GPa (Modulus of Elasticity)

# Create a Bridge object
my_bridge = Bridge(
    length=bridge_length,
    width=bridge_width,
    depth=bridge_depth,
    material_strength=concrete_strength,
    modulus_of_elasticity=concrete_E
)

# Get bridge properties
moment_of_inertia = my_bridge.calculate_moment_of_inertia()
max_load = my_bridge.calculate_max_load()

print(f"Bridge Moment of Inertia: {moment_of_inertia:.4f} m^4")
print(f"Bridge max point load: {max_load:.2f} kN")


# --- Beam Analysis Example ---
uniform_load = 10  # kN/m
beam_length = 20  # m
position_x = 5    # m
beam_E = 25.0     # GPa
beam_I = 0.0417   # m^4 (for a 0.5m x 1.0m beam)

# Calculate shear, moment, and deflection
shear = calculate_shear_force(uniform_load, beam_length, position_x)
moment = calculate_bending_moment(uniform_load, beam_length, position_x)
deflection = calculate_deflection(uniform_load, beam_length, position_x, beam_E, beam_I)

print(f"\n--- Analysis at x={position_x}m ---")
print(f"Shear Force: {shear:.2f} kN")
print(f"Bending Moment: {moment:.2f} kNm")
print(f"Deflection: {deflection * 1000:.4f} mm") # Convert to mm
```

## Running Tests (تشغيل الاختبارات)

To run the unit tests, navigate to the root directory of this module and execute:
(لتشغيل اختبارات الوحدة، انتقل إلى الدليل الجذر لهذه الوحدة وقم بتنفيذ:)

```bash
python -m unittest test_bridge_analysis.py
```

## Disclaimer (إخلاء مسؤولية)

This code is for educational and illustrative purposes only. It uses simplified models and does not account for the many complex factors involved in real-world bridge engineering. Always consult with qualified structural engineers for professional applications.
(هذا الكود مخصص للأغراض التعليمية والتوضيحية فقط. إنه يستخدم نماذج مبسطة ولا يأخذ في الاعتبار العديد من العوامل المعقدة التي تنطوي عليها هندسة الجسور في العالم الحقيقي. استشر دائمًا مهندسي إنشائيين مؤهلين للتطبيقات المهنية.)
