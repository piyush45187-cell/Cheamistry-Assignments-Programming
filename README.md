# Chemistry Assignments in Python

A collection of 8 interactive, command-line Python programs covering core engineering and analytical chemistry concepts—including water analysis, boiler water softening, lubricants, polymers, atomic structure, and spectroscopy.

---

## Table of Contents

1. [Overview](#overview)
2. [Assignments Summary](#assignments-summary)
   * [Assignment 1: Water Analysis & Hardness Calculator](#assignment-1-water-analysis--hardness-calculator)
   * [Assignment 2: Boiler Water Softening (Lime-Soda & Methods)](#assignment-2-boiler-water-softening-lime-soda--methods)
   * [Assignment 3: Lubricant Property Calculator](#assignment-3-lubricant-property-calculator)
   * [Assignment 4: Polymer Classification & Identification System](#assignment-4-polymer-classification--identification-system)
   * [Assignment 5: Electronic Configuration & Periodic Properties](#assignment-5-electronic-configuration--periodic-properties)
   * [Assignment 6: Wavelength to Frequency & Wavenumber Conversion](#assignment-6-wavelength-to-frequency--wavenumber-conversion)
   * [Assignment 7: Beer-Lambert Law Calculator](#assignment-7-beer-lambert-law-calculator)
   * [Assignment 8: IR Functional Group Identification](#assignment-8-ir-functional-group-identification)
3. [Prerequisites & Usage](#prerequisites--usage)

---

## Overview

All scripts are built using **standard Python 3** with zero external dependencies. Simply run any file from your terminal to launch its interactive menu or prompt.

| File | Topic | Key Functionality |
| :--- | :--- | :--- |
| `chemistry Assignment 1.py` | Water Hardness | EDTA titration hardness calculation, classification & temp/perm % |
| `chemistry Assignment 2.py` | Water Softening | Lime-Soda chemical calculator + method explanations & comparison |
| `chemistry Assignment 3.py` | Lubricants | Viscosity Ratio, ASTM D2270 Viscosity Index (VI), Flash/Fire/Cloud/Pour points |
| `chemistry Assignment 4.py` | Polymers | Polymer database, category filter & biodegradable polymer check |
| `chemistry Assignment 5.py` | Atomic Structure | Aufbau configuration, period, block, valence $e^-$, first 20 elements DB |
| `chemistry Assignment 6.py` | IR Spectroscopy | Wavelength ($\mu\text{m}$) $\rightarrow$ Frequency ($\text{Hz}$) & Wavenumber ($\text{cm}^{-1}$) |
| `chemistry Assignment 7.py` | UV Spectroscopy | Beer-Lambert Law concentration calculator |
| `chemistry Assignment 8.py` | IR Spectroscopy | Menu-driven functional group identification from IR peak wavenumbers |

---

## Assignments Summary

### Assignment 1: Water Analysis & Hardness Calculator

* **File:** `chemistry Assignment 1.py`
* **Features:**
  * Calculates total water hardness (in mg/L or ppm as $\text{CaCO}_3$) using EDTA titration data.
  * Classifies water as **Soft** ($< 75$), **Moderately Hard** ($75\text{--}150$), **Hard** ($150\text{--}300$), or **Very Hard** ($> 300$).
  * Optionally calculates percentage contributions of temporary and permanent hardness.
* **Formula:**

  $$
  \text{Total Hardness} = \frac{V_{\text{EDTA}} \times M_{\text{EDTA}} \times 100000}{V_{\text{sample}}}
  $$

---

### Assignment 2: Boiler Water Softening (Lime-Soda & Methods)

* **File:** `chemistry Assignment 2.py`
* **Features:**
  * Menu-driven program to calculate theoretical **Lime** ($\text{Ca(OH)}_2$) and **Soda** ($\text{Na}_2\text{CO}_3$) requirements in mg, g, and kg.
  * Converts hardness-causing salts ($\text{Ca(HCO}_3)_2$, $\text{Mg(HCO}_3)_2$, $\text{CaSO}_4$, $\text{CaCl}_2$, $\text{MgSO}_4$, $\text{MgCl}_2$) into $\text{CaCO}_3$ equivalents.
  * Includes working principles, advantages, and a side-by-side comparison table for **Lime-Soda**, **Zeolite (Permutit)**, and **Ion Exchange** processes.
* **Formulas:**

  $$
  \text{Lime} = \frac{74}{100} \left[\text{Temp Ca} + 2(\text{Temp Mg}) + \text{Perm Mg}\right] \times V\text{ (L)}
  $$

  $$
  \text{Soda} = \frac{106}{100} \left[\text{Perm Ca} + \text{Perm Mg}\right] \times V\text{ (L)}
  $$

---

### Assignment 3: Lubricant Property Calculator

* **File:** `chemistry Assignment 3.py`
* **Features:**
  * Computes **Viscosity Ratio** ($\nu_{40} / \nu_{100}$) and **Viscosity Index (VI)** using ASTM D2270 reference tables (with linear interpolation) or custom $L$ and $H$ values.
  * Records **Flash Point**, **Fire Point** (with validation check), **Cloud Point**, and **Pour Point**.
  * Optionally compares two lubricants based on their Viscosity Index.
* **Formulas (ASTM D2270):**
  * If $\nu_{40} \ge H$ ($VI \le 100$):

    $$
    VI = \frac{L - \nu_{40}}{L - H} \times 100
    $$
  * If $\nu_{40} < H$ ($VI > 100$):

    $$
    N = \frac{\log_{10}(H) - \log_{10}(\nu_{40})}{\log_{10}(\nu_{100})}, \quad VI = \frac{10^N - 1}{0.00715} + 100
    $$

---

### Assignment 4: Polymer Classification & Identification System

* **File:** `chemistry Assignment 4.py`
* **Features:**
  * Identifies 10 major engineering polymers (PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Bakelite, Urea-Formaldehyde, Buna-N, Buna-S) with alias support.
  * Displays polymer category, monomers, key properties, and engineering applications.
  * Filters polymers by type (**Thermoplastics**, **Thermosetting**, **Elastomers**).
  * Includes a dedicated **Biodegradable Polymers Module** covering PLA, PHBV, PCL, and Thermoplastic Starch (TPS).

---

### Assignment 5: Electronic Configuration & Periodic Properties

* **File:** `chemistry Assignment 5.py`
* **Features:**
  * Generates the **Aufbau electronic configuration** for any atomic number ($Z = 1$ to $118$).
  * Determines **Period**, **Block** ($s$, $p$, $d$, or $f$), **Valence Electrons**, and **Element Classification** (Representative, Transition, or Inner-transition).
  * Includes a formatted reference table for the **first 20 elements**.

---

### Assignment 6: Wavelength to Frequency & Wavenumber Conversion

* **File:** `chemistry Assignment 6.py`
* **Features:**
  * Converts IR radiation wavelength ($\lambda$ in $\mu\text{m}$) to **Frequency** ($\nu$ in $\text{Hz}$) and **Wavenumber** ($\bar{\nu}$ in $\text{cm}^{-1}$).
* **Formulas:**

  $$
  \nu = \frac{c}{\lambda_{\text{m}}}, \quad \bar{\nu} = \frac{1}{\lambda_{\text{cm}}}
  $$

  where $c = 2.99792458 \times 10^8\text{ m/s}$.

---

### Assignment 7: Beer-Lambert Law Calculator

* **File:** `chemistry Assignment 7.py`
* **Features:**
  * Calculates solution concentration ($c$) from Absorbance ($A$), Molar Absorptivity ($\varepsilon$), and Path Length ($l$) with zero-division validation.
* **Formula:**

  $$
  A = \varepsilon \cdot c \cdot l \implies c = \frac{A}{\varepsilon \cdot l}
  $$

---

### Assignment 8: IR Functional Group Identification

* **File:** `chemistry Assignment 8.py`
* **Features:**
  * Menu-driven tool to identify probable organic functional groups from an input IR absorption peak wavenumber ($\text{cm}^{-1}$).
  * Includes a reference table for $\text{C=O}$ ($1700\text{ cm}^{-1}$), $\text{C-H}$ ($2850\text{--}3000\text{ cm}^{-1}$), and $\text{O-H}$ ($3200\text{--}3600\text{ cm}^{-1}$) stretches.

---

## Prerequisites & Usage

### Prerequisites

* **Python 3.10+** recommended (uses union type hints such as `str | None` in Assignment 4).
* No third-party packages required (uses only the built-in `math` module in Assignment 3).

### Running a Script

Wrap filenames containing spaces in quotes when running from the terminal:

```bash
python "chemistry Assignment 1.py"
python "chemistry Assignment 2.py"
python "chemistry Assignment 3.py"
python "chemistry Assignment 4.py"
python "chemistry Assignment 5.py"
python "chemistry Assignment 6.py"
python "chemistry Assignment 7.py"
python "chemistry Assignment 8.py"
```
