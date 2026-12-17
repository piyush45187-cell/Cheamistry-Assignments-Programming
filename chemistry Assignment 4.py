# Polymer Classification and Identification System
# Covers required polymers + separate biodegradable polymer identification

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "category": "Thermoplastic",
        "monomers": ["Vinyl chloride"],
        "properties": [
            "Tough, rigid (unplasticized) or flexible (plasticized)",
            "Good chemical and weather resistance",
            "Good electrical insulation properties",
        ],
        "applications": [
            "Water and sewage pipes, fittings, and vinyl flooring",
            "Electrical cable insulation",
            "Window frames, doors, and profiles",
        ],
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate)",
        "category": "Thermoplastic",
        "monomers": ["Methyl methacrylate"],
        "properties": [
            "High optical clarity and light transmission (glass-like)",
            "Good weather and UV resistance",
            "Lightweight and rigid, though harder/less impact-resistant than polycarbonate",
        ],
        "applications": [
            "Aircraft canopies, skylights, and transparent panels",
            "Optical lenses, light guides, and display signs",
            "Aquarium walls and protective barriers",
        ],
    },
    "teflon": {
        "name": "Teflon (PTFE - Polytetrafluoroethylene)",
        "category": "Thermoplastic",
        "monomers": ["Tetrafluoroethylene"],
        "properties": [
            "Very low friction coefficient and non-stick surface",
            "High thermal stability and chemical inertness",
            "Excellent electrical insulation",
        ],
        "applications": [
            "Non-stick cookware coatings",
            "Chemical-resistant seals, gaskets, and valve linings",
            "High-frequency wire and cable insulation",
        ],
    },
    "nylon-6": {
        "name": "Nylon-6",
        "category": "Thermoplastic (Polyamide)",
        "monomers": ["Caprolactam"],
        "properties": [
            "High tensile strength, toughness, and abrasion resistance",
            "Good elasticity and impact resistance",
            "Absorbs moisture, which slightly affects dimensional stability",
        ],
        "applications": [
            "Gears, bearings, and mechanical bushings",
            "Ropes, fishing nets, and industrial filaments",
            "Textile fibers and bristles",
        ],
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "category": "Thermoplastic (Polyamide)",
        "monomers": ["Hexamethylenediamine", "Adipic acid"],
        "properties": [
            "High melting point, strength, and stiffness",
            "Excellent wear, fatigue, and abrasion resistance",
            "Good dimensional stability and low friction",
        ],
        "applications": [
            "Tire cord, conveyor belts, and airbags",
            "Automotive engine/under-the-hood components and gears",
            "High-strength engineering moldings and textiles",
        ],
    },
    "polyester": {
        "name": "Polyester (e.g., PET / Dacron)",
        "category": "Thermoplastic",
        "monomers": ["Ethylene glycol", "Terephthalic acid"],
        "properties": [
            "High tensile strength and crease/shrink resistance",
            "Good chemical resistance and low moisture absorption",
            "Can be spun into fibers or blow-molded into bottles/films",
        ],
        "applications": [
            "Beverage bottles, food containers, and packaging films",
            "Textile fibers, tire reinforcement, and industrial belts",
            "Electrical insulating films and tapes",
        ],
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "category": "Thermosetting polymer",
        "monomers": ["Phenol", "Formaldehyde"],
        "properties": [
            "Rigid, hard, and cross-linked network (cannot be remelted)",
            "Good heat resistance and dimensional stability",
            "Good electrical insulation properties",
        ],
        "applications": [
            "Electrical switches, plugs, sockets, and circuit boards",
            "Heat-resistant appliance handles and knobs",
            "Molded engineering parts and laminates",
        ],
    },
    "urea-formaldehyde resin": {
        "name": "Urea-Formaldehyde Resin",
        "category": "Thermosetting polymer",
        "monomers": ["Urea", "Formaldehyde"],
        "properties": [
            "Hard, rigid cross-linked structure with good surface hardness",
            "Can be produced in light/pastel colors (unlike dark phenolic resins)",
            "Good resistance to organic solvents and abrasion",
        ],
        "applications": [
            "Wood adhesives and particleboard/plywood bonding",
            "Decorative laminates and moldings",
            "Electrical housings and tableware/containers",
        ],
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Butadiene Rubber / NBR)",
        "category": "Elastomer (Synthetic rubber)",
        "monomers": ["1,3-Butadiene", "Acrylonitrile"],
        "properties": [
            "High resistance to oils, fuels, and greases",
            "Good heat and abrasion resistance",
            "High elasticity and resilience",
        ],
        "applications": [
            "Fuel hoses, oil seals, and O-rings in automotive/aerospace",
            "Chemical and oil-resistant gloves and gaskets",
            "Conveyor belts and tank linings",
        ],
    },
    "buna-s": {
        "name": "Buna-S (Styrene-Butadiene Rubber / SBR)",
        "category": "Elastomer (Synthetic rubber)",
        "monomers": ["1,3-Butadiene", "Styrene"],
        "properties": [
            "Tough, flexible, and high abrasion resistance",
            "Good load-bearing capacity and resilience",
            "More susceptible to oxidation/ozone and hydrocarbon oils than Buna-N",
        ],
        "applications": [
            "Automobile and truck tires",
            "Footwear soles, floor tiles, and cable insulation",
            "Mechanical rubber goods and adhesives/coatings",
        ],
    },
}

# Common alternative names/spellings mapped to canonical keys
ALIASES = {
    "polyvinyl chloride": "pvc",
    "pmma": "pmma",
    "polymethyl methacrylate": "pmma",
    "acrylic": "pmma",
    "ptfe": "teflon",
    "polytetrafluoroethylene": "teflon",
    "nylon 6": "nylon-6",
    "nylon6": "nylon-6",
    "nylon 6,6": "nylon-6,6",
    "nylon 66": "nylon-6,6",
    "nylon6,6": "nylon-6,6",
    "nylon66": "nylon-6,6",
    "pet": "polyester",
    "dacron": "polyester",
    "phenol formaldehyde": "phenol-formaldehyde resin",
    "phenol-formaldehyde": "phenol-formaldehyde resin",
    "bakelite": "phenol-formaldehyde resin",
    "urea formaldehyde": "urea-formaldehyde resin",
    "urea-formaldehyde": "urea-formaldehyde resin",
    "buna n": "buna-n",
    "nitrile rubber": "buna-n",
    "nbr": "buna-n",
    "buna s": "buna-s",
    "sbr": "buna-s",
    "styrene butadiene rubber": "buna-s",
}

# Separate dataset for biodegradable polymers (Additional Task)
BIODEGRADABLE_POLYMERS = {
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "origin": "Synthetic / Bio-derived aliphatic polyester",
        "monomers": ["Lactic acid (or lactide)"],
        "degradation": "Biodegradable under industrial composting conditions (and slowly in moist environments) via hydrolysis and microbial action.",
        "applications": ["Biomedical sutures/implants", "Food packaging and disposable cutlery", "3D printing filaments"],
    },
    "phbv": {
        "name": "PHBV (Poly(3-hydroxybutyrate-co-3-hydroxyvalerate))",
        "origin": "Microbial / Bacterial polyester (PHA family)",
        "monomers": ["3-Hydroxybutanoic acid", "3-Hydroxypentanoic acid"],
        "degradation": "Biodegradable by microorganisms in soil, compost, and marine environments.",
        "applications": ["Controlled drug-release carriers", "Surgical sutures and scaffolds", "Eco-friendly packaging films"],
    },
    "pcl": {
        "name": "PCL (Polycaprolactone)",
        "origin": "Synthetic aliphatic polyester",
        "monomers": ["epsilon-Caprolactone"],
        "degradation": "Biodegradable via hydrolytic and microbial degradation (typically slower than PLA).",
        "applications": ["Long-term drug delivery systems", "Tissue engineering scaffolds", "Compostable packaging blends"],
    },
    "starch": {
        "name": "Thermoplastic Starch (TPS)",
        "origin": "Natural polysaccharide polymer",
        "monomers": ["D-Glucose (linked as amylose and amylopectin)"],
        "degradation": "Readily biodegradable by enzymes and microorganisms in soil and compost.",
        "applications": ["Loose-fill packaging and biodegradable bags", "Agricultural mulch films", "Dissolvable capsules/films"],
    },
}


def resolve_polymer_key(user_input: str) -> str | None:
    cleaned = " ".join(user_input.strip().lower().split())
    if cleaned in POLYMERS:
        return cleaned
    if cleaned in ALIASES:
        return ALIASES[cleaned]
    return None


def display_polymer_details(key: str) -> None:
    data = POLYMERS[key]
    print("\n" + "-" * 55)
    print(f"Polymer Name           : {data['name']}")
    print(f"Classification / Type  : {data['category']}")
    print(f"Monomer(s)             : {', '.join(data['monomers'])}")
    print("Important Properties     :")
    for prop in data["properties"]:
        print(f"  - {prop}")
    print("Engineering Applications :")
    for app in data["applications"]:
        print(f"  - {app}")
    print("-" * 55)


def identify_polymer() -> None:
    print("\nAvailable polymers in system:")
    for idx, key in enumerate(POLYMERS, start=1):
        print(f"  {idx:2d}. {POLYMERS[key]['name']}")

    raw = input("\nEnter polymer name (or number 1-10): ").strip()
    if raw.isdigit():
        num = int(raw)
        keys = list(POLYMERS.keys())
        if 1 <= num <= len(keys):
            display_polymer_details(keys[num - 1])
            return

    key = resolve_polymer_key(raw)
    if key:
        display_polymer_details(key)
    else:
        print("\nPolymer not found in the main list.")
        bio_key = raw.lower().replace("-", "").replace(" ", "")
        if bio_key in BIODEGRADABLE_POLYMERS:
            print("Tip: That matches a biodegradable polymer. Use Option 3 to inspect biodegradable polymers.")


def filter_by_category() -> None:
    print("\nFilter by category:")
    print("  1. Thermoplastics")
    print("  2. Thermosetting polymers")
    print("  3. Elastomers (Synthetic rubbers)")
    choice = input("Enter choice (1-3): ").strip()

    target = {
        "1": "Thermoplastic",
        "2": "Thermosetting",
        "3": "Elastomer",
    }.get(choice)

    if not target:
        print("Invalid category choice.")
        return

    matches = [p["name"] for p in POLYMERS.values() if p["category"].startswith(target)]
    print(f"\nPolymers matching '{target}':")
    for name in matches:
        print(f"  - {name}")


def biodegradable_module() -> None:
    print("\n--- Biodegradable Polymers Module ---")
    print("1. List all biodegradable polymers")
    print("2. Check if a polymer is biodegradable (PLA, PHBV, PCL, Starch, or main list)")
    choice = input("Enter choice (1-2): ").strip()

    if choice == "1":
        for key, info in BIODEGRADABLE_POLYMERS.items():
            print("\n" + "-" * 50)
            print(f"Name          : {info['name']}")
            print(f"Origin        : {info['origin']}")
            print(f"Monomer(s)    : {', '.join(info['monomers'])}")
            print(f"Degradation   : {info['degradation']}")
            print(f"Applications  : {', '.join(info['applications'])}")
        print("-" * 50)
    elif choice == "2":
        name_in = input("Enter polymer name or abbreviation (e.g., PLA, PHBV, PCL, Starch, PVC): ").strip()
        norm = name_in.lower().replace("-", "").replace(" ", "")
        aliases_bio = {
            "polylacticacid": "pla",
            "polycaprolactone": "pcl",
            "thermoplasticstarch": "starch",
            "tps": "starch",
        }
        b_key = norm if norm in BIODEGRADABLE_POLYMERS else aliases_bio.get(norm)
        if b_key:
            info = BIODEGRADABLE_POLYMERS[b_key]
            print(f"\nRESULT: '{info['name']}' IS classified as a BIODEGRADABLE polymer.")
            print(f"Monomer(s)   : {', '.join(info['monomers'])}")
            print(f"Degradation  : {info['degradation']}")
        elif resolve_polymer_key(name_in):
            p_info = POLYMERS[resolve_polymer_key(name_in)]
            print(f"\nRESULT: '{p_info['name']}' ({p_info['category']}) is NOT in the biodegradable set (conventional synthetic polymer).")
        else:
            print(f"\n'{name_in}' is not recognized in the database.")
    else:
        print("Invalid choice.")


def main() -> None:
    while True:
        print("\n=== POLYMER IDENTIFICATION SYSTEM ===")
        print("1. Identify a polymer (Type, Monomers, Properties, Applications)")
        print("2. View polymers by thermal/mechanical category")
        print("3. Biodegradable polymers (Separate check & list)")
        print("4. Exit")

        choice = input("Select an option (1-4): ").strip()
        if choice == "1":
            identify_polymer()
        elif choice == "2":
            filter_by_category()
        elif choice == "3":
            biodegradable_module()
        elif choice == "4":
            print("Exiting Polymer Identification System. Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
