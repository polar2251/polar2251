"""Curated minimal content for Polar's GitHub profile. Edit this, then run `uv run scripts/build_assets.py`."""

USER = "polar2251"

HEADER = {
    "name": "Polar",
    "real_name": "Huiyeol Lee",
    "affiliation": "Data Intelligence Lab, Pusan National University",
    "bio": "ML interatomic potentials, first-principles DFT, and atomistic visualization.",
}

# (file stem, label, icon in scripts/logos)
LINKS = [
    ("link-lab", "DI Lab", "icon-atom"),
    ("link-atmos", "ATMOS Studio", "icon-code"),
    ("link-pubs", "Publications", "icon-book"),
]

# (file stem, title, summary, meta)
WORKS = [
    ("work-atmos", "ATMOS Studio", "Atomic & crystal structure visualization studio", "Open Source"),
    ("work-dilab", "DI Lab Web", "Interactive 3D lab portal & member workspace", "Three.js"),
    ("work-natcommun", "Dry Thick Electrodes", "Fluorine-free Parafilm M binder for batteries", "Nat. Commun. 2025"),
    ("work-advsci", "Li Anode Stabilization", "Vibration-induced SEI & morphology control", "Adv. Sci. 2025"),
    ("work-jkaai", "Electrolyte Discovery", "AI-driven solid-state electrolyte screening", "JKAAI 2026"),
]

# (award, venue, year)
HONORS = [
    ("Grand Prize (MSIT)", "AI Co-Scientist Challenge Korea", "2026"),
    ("Best Poster Award", "KIM Computational Materials Symposium", "2026"),
]

# (label, icon in scripts/logos)
STACK = [
    ("Python", "python"),
    ("C++", "cplusplus"),
    ("PyTorch", "pytorch"),
    ("CUDA", "nvidia"),
    ("VASP", "vasp"),
    ("LAMMPS", "lammps"),
    ("MACE", "mace"),
    ("ASE", "ase"),
    ("PySide6", "qt"),
    ("OpenGL", "opengl"),
    ("Blender", "blender"),
    ("Three.js", "threedotjs"),
    ("Cloudflare", "cloudflare"),
]
