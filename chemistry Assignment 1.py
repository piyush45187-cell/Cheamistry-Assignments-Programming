def classify_hardness(hardness_ppm):
    """Classify water hardness in mg/L (ppm) as CaCO3."""
    if hardness_ppm < 75:
        return "Soft"
    elif hardness_ppm <= 150:
        return "Moderately Hard"
    elif hardness_ppm <= 300:
        return "Hard"
    else:
        return "Very Hard"


def calculate_total_hardness(edta_vol_ml, edta_molarity, sample_vol_ml):
    """Calculate total hardness (mg/L as CaCO3) using EDTA titration formula."""
    if sample_vol_ml <= 0:
        raise ValueError("Water sample volume (S) must be greater than zero.")
    return (edta_vol_ml * edta_molarity * 100000) / sample_vol_ml


def calculate_hardness_percentages(temporary_hardness, permanent_hardness):
    """Calculate percentage contribution of temporary and permanent hardness."""
    if temporary_hardness < 0 or permanent_hardness < 0:
        raise ValueError("Hardness values cannot be negative.")

    total = temporary_hardness + permanent_hardness
    if total == 0:
        return 0.0, 0.0

    temp_pct = (temporary_hardness / total) * 100
    perm_pct = (permanent_hardness / total) * 100
    return temp_pct, perm_pct


def main():
    print("=== Water Analysis and Hardness Calculation ===")

    # Tasks 1–3: Accept inputs
    sample_vol = float(input("Enter volume of water sample (S in mL): "))
    edta_vol = float(input("Enter volume of EDTA consumed (V in mL): "))
    edta_molarity = float(input("Enter molarity of EDTA (M): "))

    # Task 4: Calculate total hardness
    total_hardness = calculate_total_hardness(edta_vol, edta_molarity, sample_vol)

    # Task 5: Display hardness value and category
    category = classify_hardness(total_hardness)
    print(f"\nTotal Hardness: {total_hardness:.2f} mg/L (ppm) as CaCO3")
    print(f"Water Hardness Category: {category}")

    # Additional Task: Percentage contribution of temporary and permanent hardness
    choice = input("\nDo you want to calculate temporary & permanent hardness percentages? (y/n): ").strip().lower()
    if choice == "y":
        temp_h = float(input("Enter temporary hardness (mg/L as CaCO3): "))
        perm_h = float(input("Enter permanent hardness (mg/L as CaCO3): "))

        temp_pct, perm_pct = calculate_hardness_percentages(temp_h, perm_h)
        print(f"Temporary Hardness Contribution: {temp_pct:.2f}%")
        print(f"Permanent Hardness Contribution: {perm_pct:.2f}%")


if __name__ == "__main__":
    main()
