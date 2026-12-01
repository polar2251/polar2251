"""Content definition for Polar's GitHub profile README. Edit this, then run `uv run scripts/build_assets.py`."""

USER = "polar2251"

HERO = {
    "name": "Polar",
    "role": "Huiyeol Lee  ·  Computational Materials & AI Researcher",
    "intro": (
        "Integrated B.S./M.S. researcher at Data Intelligence Lab, Pusan National University. "
        "Exploring machine-learning interatomic potentials, first-principles DFT, and scientific visualization tools."
    ),
}

# (file stem, label, icon in scripts/logos, primary?)
BUTTONS = [
    ("btn-lab", "DI Lab @ PNU", "icon-atom", True),
    ("btn-atmos", "ATMOS Studio", "python", False),
    ("btn-software", "Lab Software", "icon-code", False),
    ("btn-pubs", "Publications", "icon-book", False),
]

# (file stem, label, icon)
FOOTER_LINKS = [
    ("link-github", "GitHub", "github"),
    ("link-lab", "DI Lab", "icon-globe"),
    ("link-atmos", "ATMOS", "icon-atom"),
]

# (file stem, label, icon, palette_key)
CHIPS = [
    ("chip-atmos", "Open Source · Python", "python", "glacier"),
    ("chip-dilab", "Three.js · Cloudflare", "icon-globe", "mint"),
    ("chip-natcommun", "Nat. Commun. · 2025", "icon-book", "aurora"),
    ("chip-advsci", "Adv. Sci. · 2025", "icon-book", "aurora"),
    ("chip-jkaai", "JKAAI · 2026", "icon-book", "aurora"),
]

# (file stem, title, description, shape_key, palette_key)
BANDS = [
    (
        "band-works",
        "Projects & Research",
        "Open-source scientific software, interactive lab platforms, and peer-reviewed materials studies.",
        "hex",
        "glacier",
    ),
    (
        "band-stack",
        "Stack & Toolkit",
        "First-principles simulation engines, GPU atomistic workflows, scientific graphics, and web tooling.",
        "octa",
        "mint",
    ),
]

# (bars, title, description, [(label, icon), ...])
STACK_ROWS = [
    (
        3,
        "Atomistic & HPC",
        "Daily engines for DFT, MLIP fine-tuning, and GPU molecular dynamics.",
        [
            ("VASP (DFT / D3)", "vasp"),
            ("LAMMPS (Kokkos)", "lammps"),
            ("MACE / MLIP", "mace"),
            ("ASE", "ase"),
            ("PyTorch", "pytorch"),
            ("CUDA", "nvidia"),
            ("SLURM / Linux", "linux"),
        ],
    ),
    (
        3,
        "Scientific & 3D Dev",
        "Desktop studios, headless raytracing pipelines, and numerical analysis.",
        [
            ("Python", "python"),
            ("PySide6 / Qt", "qt"),
            ("OpenGL", "opengl"),
            ("Blender Cycles", "blender"),
            ("NumPy / SciPy", "numpy"),
            ("Matplotlib", "matplotlib"),
            ("C / C++", "cplusplus"),
        ],
    ),
    (
        3,
        "Web & AI Agents",
        "Interactive 3D web platforms, edge backends, and agentic workflows.",
        [
            ("TypeScript / JS", "typescript"),
            ("Three.js", "threedotjs"),
            ("Cloudflare Workers", "cloudflare"),
            ("Cloudflare D1", "cloudflare"),
            ("Git / Actions", "git"),
            ("Claude Code", "anthropic"),
            ("Codex", "openai"),
        ],
    ),
]

HONORS_DESC = "National science AI agent competition and computational materials awards."
HONORS = [
    ("2026.04", "1st Place (MSIT Award) · AI Co-Scientist Korea"),
    ("2026.01", "Best Poster · KIM Comp. Materials Symposium"),
    ("2025.12", "Published in Nat. Commun. & Adv. Science"),
]

FOCUS_DESC = "Bridging quantum-level accuracy and autonomous materials discovery."
FOCUS = [
    ("MLIP", "Universal potential fine-tuning & active learning"),
    ("Battery", "Dry electrode binders & Li metal anode interfaces"),
    ("Studio", "Publication-grade 3D atomistic visualization"),
]
