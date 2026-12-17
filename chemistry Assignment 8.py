# IR Functional Group Identification (Menu-Driven Program)

# Stored ranges and reference wavenumbers (cm^-1)
IR_DATA = [
    {"min": 1700, "max": 1700, "group": "C=O (Carbonyl stretch)", "label": "1700"},
    {"min": 2850, "max": 3000, "group": "C-H (Alkane stretch)", "label": "2850 - 3000"},
    {"min": 3200, "max": 3600, "group": "O-H (Hydroxyl / Alcohol stretch)", "label": "3200 - 3600"},
]


def identify_functional_group(wavenumber):
    """Return a list of matching functional groups for a given wavenumber in cm^-1."""
    matches = []
    for item in IR_DATA:
        if item["min"] <= wavenumber <= item["max"]:
            matches.append(item["group"])
    return matches


def display_reference_table():
    """Display stored wavenumber entries."""
    print("\n--- Reference IR Absorption Data ---")
    print(f"{'Wavenumber (cm^-1)':<22} | {'Functional Group'}")
    print("-" * 55)
    for item in IR_DATA:
        print(f"{item['label']:<22} | {item['group']}")


def main():
    while True:
        print("\n=== IR Functional Group Identification Menu ===")
        print("1. Identify functional group from IR peak (cm^-1)")
        print("2. View reference wavenumber data")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            try:
                peak = float(input("Enter IR peak wavenumber (in cm^-1): "))
                matches = identify_functional_group(peak)
                if matches:
                    print("Probable functional group(s):")
                    for group in matches:
                        print(f"  - {group}")
                else:
                    print("No matching functional group found in the stored reference ranges.")
            except ValueError:
                print("Invalid input. Please enter a numeric value.")

        elif choice == "2":
            display_reference_table()

        elif choice == "3":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
