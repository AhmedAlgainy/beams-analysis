# Concrete Bridge Analysis Tools (أدوات تحليل الجسور الخرسانية)

This Python module provides basic tools for analyzing concrete bridge structures.
(توفر وحدة بايثون هذه أدوات أساسية لتحليل الهياكل الخرسانية للجسور.)

## Features (الميزات)

*   **Bridge Class (`Bridge`)**:
    *   Represents a bridge with properties like length, width, depth, and material strength.
    *   `calculate_max_load()`: Estimates the maximum point load a simply supported beam bridge can withstand at its center.
        *   **Assumption (افتراض)**: This calculation is based on the formula `P = (2/3) * (strength_kn_per_m2 * width * depth^2) / (length * safety_factor)`, assuming a simply supported rectangular beam with a point load at the center. It uses a safety factor of 2.0. Material strength is converted from MPa to kN/m^2. This is a simplified model for illustrative purposes.
        *   (يمثل جسرًا بخصائص مثل الطول والعرض والعمق وقوة المادة.)
        *   (`calculate_max_load()`: تقدر أقصى حمل نقطي يمكن أن يتحمله جسر ذو كمرة بسيطة الإسناد في منتصفه.)
        *   (**افتراض**: يعتمد هذا الحساب على الصيغة `P = (2/3) * (strength_kn_per_m2 * width * depth^2) / (length * safety_factor)`، مع افتراض كمرة مستطيلة بسيطة الإسناد تتعرض لحمل نقطي في المنتصف. يستخدم معامل أمان قدره 2.0. يتم تحويل قوة المادة من ميجاباسكال إلى كيلونيوتن/متر مربع. هذا نموذج مبسط لأغراض توضيحية.)

*   **Shear Force Calculation (`calculate_shear_force`)**:
    *   `calculate_shear_force(load_w, length, x)`: Calculates the shear force at a point `x` along a simply supported beam subjected to a uniformly distributed load `load_w`.
    *   **Formula (الصيغة)**: `V(x) = (load_w * length / 2) - load_w * x`
    *   (`calculate_shear_force(load_w, length, x)`: تحسب قوة القص عند النقطة `x` على طول كمرة بسيطة الإسناد معرضة لحمل موزع بانتظام `load_w`.)

*   **Bending Moment Calculation (`calculate_bending_moment`)**:
    *   `calculate_bending_moment(load_w, length, x)`: Calculates the bending moment at a point `x` along a simply supported beam subjected to a uniformly distributed load `load_w`.
    *   **Formula (الصيغة)**: `M(x) = (load_w * length / 2) * x - (load_w * x^2 / 2)`
    *   (`calculate_bending_moment(load_w, length, x)`: تحسب عزم الانحناء عند النقطة `x` على طول كمرة بسيطة الإسناد معرضة لحمل موزع بانتظام `load_w`.)


## Usage (الاستخدام)

```python
from bridge_analysis import Bridge, calculate_shear_force, calculate_bending_moment

# Example for Bridge class
my_bridge = Bridge(length=50.0, width=10.0, depth=1.5, material_strength=30.0)
max_load = my_bridge.calculate_max_load()
print(f"Bridge max point load: {max_load:.2f} kN")

# Example for shear force and bending moment
uniform_load = 10  # kN/m
beam_length = 20  # m
position_x = 5    # m

shear = calculate_shear_force(uniform_load, beam_length, position_x)
moment = calculate_bending_moment(uniform_load, beam_length, position_x)
print(f"At x={position_x}m: Shear Force = {shear:.2f} kN, Bending Moment = {moment:.2f} kNm")

# At mid-span (x = L/2)
position_mid_span = beam_length / 2
shear_mid = calculate_shear_force(uniform_load, beam_length, position_mid_span)
moment_mid = calculate_bending_moment(uniform_load, beam_length, position_mid_span)
print(f"At x={position_mid_span}m (mid-span): Shear Force = {shear_mid:.2f} kN, Bending Moment = {moment_mid:.2f} kNm")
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
