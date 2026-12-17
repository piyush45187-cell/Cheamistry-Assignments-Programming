def calculate_lime_soda_requirement():
    """Calculates theoretical lime and soda requirements in mg, g, and kg."""
    print("\n--- Lime-Soda Process Chemical Requirement Calculator ---")

    # Task 1: Accept volume of water to be treated (in litres)
    volume_litres = float(input("Enter volume of water to be treated (in litres): "))

    print("\nEnter concentrations of hardness-causing salts in mg/L (ppm):")
    print("(Enter 0 if a salt is not present)")

    # Task 2: Accept quantities of calcium and magnesium salts causing hardness
    # Temporary (bicarbonate) hardness salts
    ca_hco3_2 = float(input("Ca(HCO3)2 (mg/L) [Temporary Ca]: "))
    mg_hco3_2 = float(input("Mg(HCO3)2 (mg/L) [Temporary Mg]: "))

    # Permanent (non-carbonate) hardness salts
    ca_so4 = float(input("CaSO4 (mg/L) [Permanent Ca]: "))
    ca_cl2 = float(input("CaCl2 (mg/L) [Permanent Ca]: "))
    mg_so4 = float(input("MgSO4 (mg/L) [Permanent Mg]: "))
    mg_cl2 = float(input("MgCl2 (mg/L) [Permanent Mg]: "))

    # Convert each salt concentration to CaCO3 equivalents (mg/L as CaCO3):
    # CaCO3 eq = (salt_mg_per_L * 100) / molecular_weight_of_salt
    temp_ca_eq = (ca_hco3_2 * 100.0) / 162.0
    temp_mg_eq = (mg_hco3_2 * 100.0) / 146.0

    perm_ca_eq = ((ca_so4 * 100.0) / 136.0) + ((ca_cl2 * 100.0) / 111.0)
    perm_mg_eq = ((mg_so4 * 100.0) / 120.0) + ((mg_cl2 * 100.0) / 95.0)

    # Task 3: Theoretical Lime [Ca(OH)2, eq. wt. 37 vs CaCO3 eq. wt. 50 -> 74/100] requirement
    # Lime = (74 / 100) * [Temp Ca + 2*(Temp Mg) + Perm Mg] * Volume (L)
    lime_mg = (74.0 / 100.0) * (temp_ca_eq + 2.0 * temp_mg_eq + perm_mg_eq) * volume_litres

    # Task 4: Theoretical Soda [Na2CO3, eq. wt. 53 vs CaCO3 eq. wt. 50 -> 106/100] requirement
    # Soda = (106 / 100) * [Perm Ca + Perm Mg] * Volume (L)
    soda_mg = (106.0 / 100.0) * (perm_ca_eq + perm_mg_eq) * volume_litres

    # Task 5: Display theoretical and total chemical requirements
    total_mg = lime_mg + soda_mg

    lime_g = lime_mg / 1000.0
    soda_g = soda_mg / 1000.0
    total_g = total_mg / 1000.0

    lime_kg = lime_g / 1000.0
    soda_kg = soda_g / 1000.0
    total_kg = total_g / 1000.0

    print("\n--- Results ---")
    print(f"Water Volume Treated : {volume_litres:,.2f} L")
    print(f"Temporary Ca (as CaCO3): {temp_ca_eq:.2f} mg/L")
    print(f"Temporary Mg (as CaCO3): {temp_mg_eq:.2f} mg/L")
    print(f"Permanent Ca (as CaCO3): {perm_ca_eq:.2f} mg/L")
    print(f"Permanent Mg (as CaCO3): {perm_mg_eq:.2f} mg/L")
    print("-" * 40)
    print(f"Theoretical Lime Requirement : {lime_mg:,.2f} mg  |  {lime_g:,.2f} g  |  {lime_kg:,.4f} kg")
    print(f"Theoretical Soda Requirement : {soda_mg:,.2f} mg  |  {soda_g:,.2f} g  |  {soda_kg:,.4f} kg")
    print(f"Total Chemical Requirement   : {total_mg:,.2f} mg  |  {total_g:,.2f} g  |  {total_kg:,.4f} kg")


def display_method_details(choice):
    """Displays working principle and major advantages for each softening method."""
    if choice == "2":
        print("\n--- Lime-Soda Process ---")
        print("Working Principle:")
        print("  Calculated amounts of slaked lime [Ca(OH)2] and soda ash [Na2CO3] are added")
        print("  to hard water to convert soluble calcium and magnesium salts into insoluble")
        print("  precipitates (CaCO3 and Mg(OH)2), which are removed by settling and filtration.")
        print("Major Advantages:")
        print("  - Economical for treating large volumes of water.")
        print("  - Reduces total mineral content and increases pH, helping lower pipe corrosion.")
        print("  - Partially removes iron and manganese and lowers pathogenic bacteria due to alkalinity.")

    elif choice == "3":
        print("\n--- Zeolite (Permutit) Process ---")
        print("Working Principle:")
        print("  Hard water passes through a bed of hydrated sodium alumino-silicate (zeolite, Na2Z).")
        print("  Calcium and magnesium ions exchange with sodium ions on the zeolite matrix,")
        print("  retaining Ca2+ and Mg2+ and releasing equivalent Na+ ions; the bed is regenerated")
        print("  using a concentrated NaCl (brine) solution.")
        print("Major Advantages:")
        print("  - Compact plant size, simple operation, and no sludge disposal problem.")
        print("  - Produces very soft water (residual hardness around 0–15 ppm).")
        print("  - Automatically adjusts to variations in incoming water hardness.")

    elif choice == "4":
        print("\n--- Ion Exchange (Demineralization) Process ---")
        print("Working Principle:")
        print("  Water passes sequentially through a cation exchange resin (H+ form) to replace")
        print("  cations (Ca2+, Mg2+, Na+) with H+, and an anion exchange resin (OH- form) to")
        print("  replace anions (Cl-, SO4^2-, HCO3-) with OH-; H+ and OH- combine to form water.")
        print("  Resins are regenerated with dilute acid (HCl/H2SO4) and dilute alkali (NaOH).")
        print("Major Advantages:")
        print("  - Removes virtually all cations and anions, yielding water suitable for high-pressure boilers.")
        print("  - Works effectively across a wide range of water temperatures and pH levels.")
        print("  - Produces extremely low residual hardness and low total dissolved solids (TDS).")

    elif choice == "5":
        print("\n--- Comparison of Water-Softening Methods ---")
        print(f"{'Feature':<22} | {'Lime-Soda':<22} | {'Zeolite':<22} | {'Ion Exchange':<22}")
        print("-" * 96)
        print(f"{'Chemicals Used':<22} | {'Ca(OH)2 & Na2CO3':<22} | {'NaCl (regeneration)':<22} | {'Acid & Alkali':<22}")
        print(f"{'Sludge Formation':<22} | {'Yes (CaCO3, Mg(OH)2)':<22} | {'No':<22} | {'No':<22}")
        print(f"{'Residual Hardness':<22} | {'~15–50 ppm':<22} | {'~0–15 ppm':<22} | {'~0–2 ppm':<22}")
        print(f"{'Ions Removed':<22} | {'Ca2+, Mg2+ (ppt)':<22} | {'Ca2+, Mg2+ only':<22} | {'All cations & anions':<22}")


def main():
    while True:
        print("\n========================================================")
        print("   BOILER WATER SOFTENING PROGRAM (LIME-SODA & METHODS)")
        print("========================================================")
        print("1. Calculate Lime & Soda Requirements (Lime-Soda Process)")
        print("2. Explain Lime-Soda Process")
        print("3. Explain Zeolite Process")
        print("4. Explain Ion Exchange Process")
        print("5. Compare All Three Methods")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            calculate_lime_soda_requirement()
        elif choice in {"2", "3", "4", "5"}:
            display_method_details(choice)
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
