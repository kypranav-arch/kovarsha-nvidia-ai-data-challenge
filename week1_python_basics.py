"""
Domain 1 — NVIDIA: AI / technology student programs
Week 1 Optional Practice (Days 3 & 4):
- Variables, data types, and input/output
- Five beginner conditional and loop exercises (EEE-themed)

Student: KOVARSHA YAALINI G.S (B.E. EEE, 2nd Year, Batch 2025-2029)
Note: Run this script after installing Python 3:
    python DOMAIN-1-NVIDIA-AI/exercises/week1_python_basics.py
"""


def demo_variables_and_types():
    """Day 3: Basic variables and data types using an EEE sensor example."""
    sensor_name = "Battery_Voltage_Sensor"   # str (text)
    voltage = 12.6                           # float (decimal number)
    sample_count = 5                         # int (whole number)
    is_normal = True                         # bool (True/False)

    print("=== Day 3: Variables & Data Types ===")
    print(f"Sensor: {sensor_name} (type: {type(sensor_name).__name__})")
    print(f"Voltage: {voltage} V (type: {type(voltage).__name__})")
    print(f"Samples: {sample_count} (type: {type(sample_count).__name__})")
    print(f"Status OK: {is_normal} (type: {type(is_normal).__name__})\n")


def exercise_1_voltage_status(voltage):
    """Exercise 1 (if/elif/else): Classify 12V lead-acid battery voltage."""
    if voltage < 11.8:
        return "LOW — Recharge needed"
    elif voltage <= 12.7:
        return "NORMAL — Healthy range"
    else:
        return "HIGH — Check charger/regulator"


def exercise_2_ohms_law_power(voltage, resistance):
    """Exercise 2 (condition & calculation): Safe division for I = V/R and P = V*I."""
    if resistance <= 0:
        return None, None
    current = voltage / resistance
    power = voltage * current
    return current, power


def exercise_3_average_readings(readings):
    """Exercise 3 (for loop): Compute average from a list of sensor readings."""
    if not readings:
        return 0.0
    total = 0.0
    for value in readings:
        total += value
    return total / len(readings)


def exercise_4_count_over_threshold(readings, threshold):
    """Exercise 4 (for loop + if): Count readings that exceed a safe threshold."""
    count = 0
    for value in readings:
        if value > threshold:
            count += 1
    return count


def exercise_5_battery_discharge_sim(soc_percent, step_drop):
    """Exercise 5 (while loop): Simple simulation until battery drops to <= 20%."""
    cycles = 0
    while soc_percent > 20:
        soc_percent -= step_drop
        cycles += 1
    return cycles, max(soc_percent, 0)


if __name__ == "__main__":
    demo_variables_and_types()

    print("=== Day 4: Five Conditional & Loop Exercises ===")
    print("1. Battery status at 12.4 V:", exercise_1_voltage_status(12.4))

    current, power = exercise_2_ohms_law_power(12.0, 6.0)
    print(f"2. Ohm's Law (12 V, 6 ohm): I = {current:.2f} A, P = {power:.2f} W")

    samples = [23.5, 24.1, 25.8, 22.9, 26.3]
    print(f"3. Average temperature reading: {exercise_3_average_readings(samples):.2f} C")

    over_count = exercise_4_count_over_threshold(samples, 25.0)
    print(f"4. Readings above 25.0 C: {over_count}")

    cycles, final_soc = exercise_5_battery_discharge_sim(100, 15)
    print(f"5. Discharge cycles until <=20% SOC: {cycles} (final SOC: {final_soc}%)")
