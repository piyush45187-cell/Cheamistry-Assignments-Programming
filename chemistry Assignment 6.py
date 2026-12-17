# Assignment 6: Wavelength to Frequency and Wavenumber Conversion (IR Spectroscopy)

def main():
    # Speed of light in vacuum (m/s)
    c = 2.99792458e8

    try:
        wavelength_um = float(input("Enter wavelength in micrometres (µm): "))

        if wavelength_um <= 0:
            print("Error: Wavelength must be a positive number.")
            return

        # Convert micrometres to metres (1 µm = 1e-6 m)
        wavelength_m = wavelength_um * 1e-6

        # Convert micrometres to centimetres (1 µm = 1e-4 cm) for standard IR wavenumber (cm^-1)
        wavelength_cm = wavelength_um * 1e-4

        # 1. Frequency: v = c / lambda (in Hz, i.e., s^-1)
        frequency_hz = c / wavelength_m

        # 2. Wavenumber: v_bar = 1 / lambda (in cm^-1, standard in IR spectroscopy)
        wavenumber_cm = 1.0 / wavelength_cm

        print("\n--- Results ---")
        print(f"Wavelength       : {wavelength_um} µm ({wavelength_m:.6e} m)")
        print(f"Frequency (ν)    : {frequency_hz:.6e} Hz (s⁻¹)")
        print(f"Wavenumber (ν̄)   : {wavenumber_cm:.4f} cm⁻¹")

    except ValueError:
        print("Error: Please enter a valid numeric value for wavelength.")

if __name__ == "__main__":
    main()
