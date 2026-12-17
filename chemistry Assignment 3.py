import math

# Sample ASTM D2270 reference pairs (Y at 100°C in cSt/mm²/s: (L, H) at 40°C)
# For Y values between table entries, linear interpolation is used.
ASTM_D2270_REF = {
    2.0: (7.994, 7.994),
    3.0: (14.15, 13.70),
    4.0: (21.90, 20.05),
    5.0: (31.23, 27.14),
    6.0: (42.03, 34.89),
    7.0: (54.32, 43.31),
    8.0: (68.09, 52.40),
    9.0: (83.34, 62.13),
    10.0: (100.1, 72.50),
    12.0: (138.0, 95.10),
    15.0: (203.4, 133.2),
    20.0: (333.2, 205.2),
    25.0: (490.0, 288.0),
    30.0: (675.0, 380.0),
    40.0: (1130.0, 595.0),
    50.0: (1690.0, 845.0),
    70.0: (3050.0, 1410.0),
}


def get_lh_values(v100: float):
    """Return (L, H) for kinematic viscosity at 100°C using linear interpolation."""
    keys = sorted(ASTM_D2270_REF.keys())

    if v100 <= keys[0]:
        return ASTM_D2270_REF[keys[0]]
    if v100 >= keys[-1]:
        return ASTM_D2270_REF[keys[-1]]

    for i in range(len(keys) - 1):
        y1, y2 = keys[i], keys[i + 1]
        if y1 <= v100 <= y2:
            l1, h1 = ASTM_D2270_REF[y1]
            l2, h2 = ASTM_D2270_REF[y2]
            ratio = (v100 - y1) / (y2 - y1)
            L = l1 + ratio * (l2 - l1)
            H = h1 + ratio * (h2 - h1)
            return L, H

    return ASTM_D2270_REF[keys[-1]]


def calculate_vi(v40: float, v100: float, L: float = None, H: float = None) -> float:
    """
    Calculate Viscosity Index (VI) per ASTM D2270:
    - If v40 >= H: VI = ((L - v40) / (L - H)) * 100  (VI <= 100)
    - If v40 <  H: N = (log10(H) - log10(v40)) / log10(v100)
                   VI = ((10**N - 1) / 0.00715) + 100  (VI > 100)
    """
    if L is None or H is None:
        L, H = get_lh_values(v100)

    if L == H:
        return 100.0

    if v40 >= H:
        return ((L - v40) / (L - H)) * 100.0
    else:
        if v100 <= 1.0 or v40 <= 0.0 or H <= 0.0:
            raise ValueError("Invalid viscosity values for VI > 100 calculation.")
        n_val = (math.log10(H) - math.log10(v40)) / math.log10(v100)
        return ((10.0 ** n_val - 1.0) / 0.00715) + 100.0


def get_float(prompt: str) -> float:
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def analyze_lubricant(name: str) -> dict:
    print(f"\n--- Enter Properties for {name} ---")
    v40 = get_float("Kinematic viscosity at 40°C (cSt / mm²/s): ")
    v100 = get_float("Kinematic viscosity at 100°C (cSt / mm²/s): ")

    if v100 == 0:
        raise ZeroDivisionError("Kinematic viscosity at 100°C cannot be zero.")

    # Task 2: Viscosity ratio
    viscosity_ratio = v40 / v100

    # Task 3: Viscosity Index (VI)
    choice = input("Use tabulated ASTM D2270 reference? (y/n, default y): ").strip().lower()
    if choice == "n":
        L = get_float("Enter reference L value (at 40°C, VI = 0): ")
        H = get_float("Enter reference H value (at 40°C, VI = 100): ")
        vi = calculate_vi(v40, v100, L, H)
    else:
        vi = calculate_vi(v40, v100)

    # Task 4 & 5: Flash point and fire point
    flash_point = get_float("Flash point (°C): ")
    fire_point = get_float("Fire point (°C): ")
    fire_higher_than_flash = fire_point > flash_point

    # Task 6: Cloud point and pour point
    cloud_point = get_float("Cloud point (°C): ")
    pour_point = get_float("Pour point (°C): ")

    record = {
        "name": name,
        "v40": v40,
        "v100": v100,
        "viscosity_ratio": viscosity_ratio,
        "vi": vi,
        "flash_point": flash_point,
        "fire_point": fire_point,
        "fire_higher_than_flash": fire_higher_than_flash,
        "cloud_point": cloud_point,
        "pour_point": pour_point,
    }

    print(f"\n=== Summary for {name} ===")
    print(f"Kinematic Viscosity @ 40°C  : {v40:.2f} cSt")
    print(f"Kinematic Viscosity @ 100°C : {v100:.2f} cSt")
    print(f"Viscosity Ratio (40°C/100°C): {viscosity_ratio:.4f}")
    print(f"Viscosity Index (VI)        : {vi:.2f} (Rounded: {round(vi)})")
    print(f"Flash Point                 : {flash_point:.2f} °C")
    print(f"Fire Point                  : {fire_point:.2f} °C")
    if fire_higher_than_flash:
        print("Fire Point Check            : Yes, fire point is higher than flash point.")
    else:
        print("Fire Point Check            : No, fire point is NOT higher than flash point.")
    print(f"Cloud Point                 : {cloud_point:.2f} °C")
    print(f"Pour Point                  : {pour_point:.2f} °C")

    return record


def main():
    print("=== Lubricant Property Calculator ===")
    lub1 = analyze_lubricant("Lubricant 1")

    # Additional Task: Compare two lubricants based on VI
    compare = input("\nCompare with a second lubricant based on VI? (y/n): ").strip().lower()
    if compare == "y":
        lub2 = analyze_lubricant("Lubricant 2")
        print("\n=== Viscosity Index Comparison ===")
        print(f"{lub1['name']} VI: {lub1['vi']:.2f}")
        print(f"{lub2['name']} VI: {lub2['vi']:.2f}")

        if lub1["vi"] > lub2["vi"]:
            diff = lub1["vi"] - lub2["vi"]
            print(f"Result: {lub1['name']} has a HIGHER Viscosity Index (by {diff:.2f} points).")
        elif lub2["vi"] > lub1["vi"]:
            diff = lub2["vi"] - lub1["vi"]
            print(f"Result: {lub2['name']} has a HIGHER Viscosity Index (by {diff:.2f} points).")
        else:
            print("Result: Both lubricants have an EQUAL Viscosity Index.")


if __name__ == "__main__":
    main()
