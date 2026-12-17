def calculate_concentration(absorbance: float, molar_absorptivity: float, path_length: float) -> float:
    """Calculate concentration (c) using Beer-Lambert Law: A = ε * c * l."""
    denominator = molar_absorptivity * path_length
    if denominator == 0:
        raise ValueError("Molar absorptivity and path length must be non-zero.")
    return absorbance / denominator


def main():
    print("Beer-Lambert Law Calculator (UV Spectroscopy)")
    print("-" * 45)

    try:
        absorbance = float(input("Enter absorbance (A): "))
        molar_absorptivity = float(input("Enter molar absorptivity (ε): "))
        path_length = float(input("Enter path length (l): "))

        concentration = calculate_concentration(absorbance, molar_absorptivity, path_length)
        print(f"\nCalculated Concentration (c): {concentration:.6g}")
    except ValueError as err:
        print(f"Error: {err}")


if __name__ == "__main__":
    main()
