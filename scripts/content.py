"""Content definition for Polar's academic GitHub profile. Edit this, then run `uv run scripts/build_assets.py`."""

USER = "polar2251"

HEADER = {
    "eyebrow_l": "PUSAN NATIONAL UNIVERSITY  ·  DATA INTELLIGENCE LAB",
    "eyebrow_r": "COMPUTATIONAL MATERIALS & AI",
    "name": "Polar",
    "real_name": "Huiyeol Lee",
    "role": "Integrated B.S./M.S. Researcher, Dept. of Nano Fusion Technology",
    "bio": (
        "Developing machine-learning interatomic potentials, first-principles DFT workflows, "
        "and publication-grade atomistic visualization software for energy materials."
    ),
}

# (file stem, label, icon in scripts/logos, primary?)
NAV_TABS = [
    ("nav-lab", "DI Lab Portal", "icon-atom", True),
    ("nav-atmos", "ATMOS Studio", "python", False),
    ("nav-pubs", "Publications", "icon-book", False),
    ("nav-github", "GitHub @polar2251", "github", False),
]

PILLARS = [
    (
        "I",
        "Universal MLIP & Active Learning",
        "Fine-tuning equivariant potentials with first-principles DFT for large-scale MD.",
    ),
    (
        "II",
        "Battery & Interfacial Chemistry",
        "Dry thick electrode binders, lithium metal anode stabilization, and electrolyte discovery.",
    ),
    (
        "III",
        "Atomistic Visualization Systems",
        "Real-time OpenGL 3.3 viewports, Blender Cycles pipelines, and 3D web platforms.",
    ),
]

HONORS = [
    (
        "2026.04",
        "Grand Prize (1st Place, MSIT Award)",
        "AI Co-Scientist Challenge Korea  ·  Data Intelligence Lab",
    ),
    (
        "2026.01",
        "Best Poster Presentation Award",
        "KIM Computational Materials Science Winter Symposium",
    ),
    (
        "2025.12",
        "Peer-Reviewed Publications (2025–2026)",
        "Nature Communications, Advanced Science, and JKAAI",
    ),
]

# (file stem, label, is_software)
TAGS = [
    ("tag-atmos", "OPEN SOURCE · PYTHON", True),
    ("tag-dilab", "THREE.JS · CLOUDFLARE", True),
    ("tag-natcommun", "NAT. COMMUN. 2025", False),
    ("tag-advsci", "ADV. SCI. 2025", False),
    ("tag-jkaai", "JKAAI 2026", False),
]

STACK_DOMAINS = [
    (
        "04.1",
        "Atomistic & HPC",
        "First-principles DFT, MLIP training, and GPU molecular dynamics.",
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
        "04.2",
        "Scientific & 3D Studio",
        "Desktop visualization tools, raytracing engines, and numerical analysis.",
        [
            ("Python", "python"),
            ("PySide6 / Qt", "qt"),
            ("OpenGL 3.3", "opengl"),
            ("Blender Cycles", "blender"),
            ("NumPy / SciPy", "numpy"),
            ("Matplotlib", "matplotlib"),
            ("C / C++", "cplusplus"),
        ],
    ),
    (
        "04.3",
        "Web, Edge & Agents",
        "Interactive 3D lab portals, edge services, and automated workflows.",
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

COLOPHON = (
    "POLAR2251  ·  DATA INTELLIGENCE LAB, PUSAN NATIONAL UNIVERSITY",
    "BUSAN, KR",
)
