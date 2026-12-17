# Assignment 5: Electronic Configuration and Periodic Properties Calculator

# Aufbau filling order: (subshell_name, principal_quantum_number_n, block, max_electrons)
AUFBAU_ORDER = [
    ("1s", 1, "s", 2),
    ("2s", 2, "s", 2),
    ("2p", 2, "p", 6),
    ("3s", 3, "s", 2),
    ("3p", 3, "p", 6),
    ("4s", 4, "s", 2),
    ("3d", 3, "d", 10),
    ("4p", 4, "p", 6),
    ("5s", 5, "s", 2),
    ("4d", 4, "d", 10),
    ("5p", 5, "p", 6),
    ("6s", 6, "s", 2),
    ("4f", 4, "f", 14),
    ("5d", 5, "d", 10),
    ("6p", 6, "p", 6),
    ("7s", 7, "s", 2),
    ("5f", 5, "f", 14),
    ("6d", 6, "d", 10),
    ("7p", 7, "p", 6),
]

# Database of the first 20 elements: atomic_number -> (symbol, name)
FIRST_20_ELEMENTS = {
    1: ("H", "Hydrogen"),
    2: ("He", "Helium"),
    3: ("Li", "Lithium"),
    4: ("Be", "Beryllium"),
    5: ("B", "Boron"),
    6: ("C", "Carbon"),
    7: ("N", "Nitrogen"),
    8: ("O", "Oxygen"),
    9: ("F", "Fluorine"),
    10: ("Ne", "Neon"),
    11: ("Na", "Sodium"),
    12: ("Mg", "Magnesium"),
    13: ("Al", "Aluminum"),
    14: ("Si", "Silicon"),
    15: ("P", "Phosphorus"),
    16: ("S", "Sulfur"),
    17: ("Cl", "Chlorine"),
    18: ("Ar", "Argon"),
    19: ("K", "Potassium"),
    20: ("Ca", "Calcium"),
}


def get_electronic_configuration(atomic_number: int):
    """Return (formatted_string, filled_subshells) using the Aufbau principle."""
    remaining = atomic_number
    filled = []

    for subshell, n, block, cap in AUFBAU_ORDER:
        if remaining <= 0:
            break
        electrons = min(remaining, cap)
        filled.append((subshell, n, block, electrons))
        remaining -= electrons

    config_str = " ".join(f"{subshell}^{electrons}" for subshell, _, _, electrons in filled)
    return config_str, filled


def get_period(atomic_number: int, filled_subshells) -> int:
    """Identify the period (highest principal quantum number n in Aufbau order)."""
    return max(n for _, n, _, _ in filled_subshells)


def get_block(atomic_number: int, filled_subshells) -> str:
    """Identify the block of the last electron added (Helium is an s-block exception)."""
    if atomic_number == 2:
        return "s"
    return filled_subshells[-1][2]


def get_valence_electrons(atomic_number: int, block: str, filled_subshells) -> int:
    """Calculate valence electrons based on block/shell rules."""
    highest_n = max(n for _, n, _, _ in filled_subshells)
    outer_shell_electrons = sum(e for _, n, _, e in filled_subshells if n == highest_n)

    if block in ("s", "p"):
        return outer_shell_electrons
    elif block == "d":
        # ns electrons + (n-1)d electrons
        ns_electrons = sum(e for _, n, b, e in filled_subshells if n == highest_n and b == "s")
        nd_electrons = sum(e for _, n, b, e in filled_subshells if n == highest_n - 1 and b == "d")
        return ns_electrons + nd_electrons
    else:  # f-block
        return outer_shell_electrons


def classify_element(atomic_number: int, block: str) -> str:
    """Classify as representative (main-group), transition, or inner-transition element."""
    if block == "f":
        return "Inner-transition element"
    elif block == "d":
        return "Transition element"
    else:
        # s-block and p-block (excluding noble gases if desired, though main-group includes s & p)
        if atomic_number in (2, 10, 18, 36, 54, 86, 118):
            return "Representative element (Noble gas)"
        return "Representative element"


def analyze_element(atomic_number: int):
    """Compute and display all properties for a given atomic number (1 to 118)."""
    config_str, filled = get_electronic_configuration(atomic_number)
    period = get_period(atomic_number, filled)
    block = get_block(atomic_number, filled)
    valence = get_valence_electrons(atomic_number, block, filled)
    classification = classify_element(atomic_number, block)

    element_label = f"Z = {atomic_number}"
    if atomic_number in FIRST_20_ELEMENTS:
        symbol, name = FIRST_20_ELEMENTS[atomic_number]
        element_label = f"{name} ({symbol}), Z = {atomic_number}"

    print("\n--- Element Analysis ---")
    print(f"Element                : {element_label}")
    print(f"Electronic Config.     : {config_str}")
    print(f"Period                 : {period}")
    print(f"Block                  : {block}-block")
    print(f"Valence Electrons      : {valence}")
    print(f"Classification         : {classification}")


def display_first_20_database():
    """Additional task: display database of first 20 elements."""
    print("\n=== Database of First 20 Elements ===")
    print(f"{'Z':<4} {'Symbol':<8} {'Name':<12} {'Valence e-':<12} {'Electronic Configuration'}")
    print("-" * 75)
    for z in range(1, 21):
        symbol, name = FIRST_20_ELEMENTS[z]
        config_str, filled = get_electronic_configuration(z)
        block = get_block(z, filled)
        valence = get_valence_electrons(z, block, filled)
        print(f"{z:<4} {symbol:<8} {name:<12} {valence:<12} {config_str}")


def main():
    while True:
        print("\n1. Analyze an element by Atomic Number (1-118)")
        print("2. Display database of first 20 elements")
        print("3. Exit")
        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            try:
                z = int(input("Enter atomic number (1 to 118): ").strip())
                if 1 <= z <= 118:
                    analyze_element(z)
                else:
                    print("Please enter a valid atomic number between 1 and 118.")
            except ValueError:
                print("Invalid input. Please enter an integer.")
        elif choice == "2":
            display_first_20_database()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
