"""Keep sharing summaries for hand-written and generated pages together."""

SUMMARIES = {
    "community/code-of-conduct.md": (
        "Read the d-SEAMS community guidelines, including how to report a problem and "
        "what contributors can expect from maintainers."
    ),
    "community/contributing.md": (
        "Find the contribution guidelines for d-SEAMS and the steps for submitting a "
        "change to the project."
    ),
    "community/license.md": (
        "Check which licence covers the d-SEAMS engine, language bindings and "
        "documentation before distributing a copy."
    ),
    "community/writing.md": (
        "Correct a page in the d-SEAMS wiki or build the manual locally to check a longer "
        "edit before submission."
    ),
    "examples/bulkTopologicalCriterion.md": (
        "Find the bulk ice example that counts hexagonal cages and double-diamond cages "
        "in the supplied crystal structures."
    ),
    "examples/chillPlus.md": (
        "Follow the CHILL+ example from a cubic ice lattice to a frame that contains both "
        "water and ice."
    ),
    "examples/cli.md": (
        "Find the seams command reference, its output fields and worked examples for the "
        "ice interface and structure fingerprints."
    ),
    "examples/features.md": (
        "Locate the per-frame cage counts, largest cluster size and ion shell "
        "measurements used to describe ice formation."
    ),
    "examples/fingerprint.md": (
        "Start with the supplied ice cells and follow the worked example for comparing "
        "their topology fingerprints."
    ),
    "examples/iceNanotube.md": (
        "Find the example that counts prism blocks in a nanotube made from stacked square "
        "rings of water molecules."
    ),
    "examples/ions.md": (
        "See the example that assigns first-shell environments to ions at the boundary "
        "between ice and brine."
    ),
    "examples/monolayer.md": (
        "Find the square ice example and its count of rings in a single sheet of water "
        "molecules."
    ),
    "examples/plumed.md": (
        "Locate the PLUMED input for running DSEAMS_CAGES on a hexagonal ice cell and "
        "reading the resulting counts."
    ),
    "examples/rdf2d.md": (
        "Find the worked examples for a three-dimensional radial distribution and a pair "
        "histogram in the plane of a monolayer."
    ),
    "examples/visualise.md": (
        "Find the export example that adds a label column to a LAMMPS dump for colouring "
        "the atoms in OVITO or VMD."
    ),
    "explanation/cages.md": (
        "See how two stacked primitive rings form a prism and how d-SEAMS recognises "
        "cages in the hydrogen-bond network."
    ),
    "explanation/criteria.md": (
        "Compare the label that CHILL+ assigns to an oxygen atom with the cage score "
        "computed on the same water molecules."
    ),
    "explanation/linkcell.md": (
        "See how linkcell finds neighbours in a periodic simulation box and where that "
        "search enters a d-SEAMS calculation."
    ),
    "explanation/other-tools.md": (
        "Compare the structural quantities reported by different water analysis tools "
        "before comparing their results on the same frame."
    ),
    "explanation/rgsafemath.md": (
        "Follow the sum over neighbouring oxygens in a CHILL+ calculation and choose how "
        "rgsafemath evaluates that sum."
    ),
    "explanation/rings.md": (
        "Trace closed walks through the hydrogen-bond network and see which of them "
        "qualify as primitive rings."
    ),
    "howto/cutoff.md": (
        "Choose the oxygen neighbour cutoff in angstroms and check its effect on CHILL+, "
        "ring counts and cage assignments."
    ),
    "howto/export.md": (
        "Write an ice label for each atom and colour the resulting LAMMPS trajectory in a "
        "molecular viewer."
    ),
    "howto/fingerprint.md": (
        "Build a topology fingerprint from a bonded graph and test whether two ice cells "
        "agree under a change in atom numbering."
    ),
    "howto/paper.md": (
        "Locate the inputs and calculations behind the figures in the d-SEAMS paper on "
        "incremental ring and cage algorithms."
    ),
    "howto/readers.md": (
        "Read a molecular trajectory with its simulation cell and check which box "
        "information each file format supplies."
    ),
    "howto/threading.md": (
        "Set the number of frame workers with --jobs and plan how d-SEAMS reads a "
        "trajectory on a large system."
    ),
    "howto/triclinic.md": (
        "Follow distances across the boundaries of a tilted simulation cell and see how "
        "the cell enters a ring or cage calculation."
    ),
    "reference/gallery.md": (
        "Compare labelled molecular structures from the d-SEAMS tutorials with the input "
        "coordinates used to draw them."
    ),
    "reference/glossary.md": (
        "Look up the terms used in d-SEAMS for ice interfaces, local environments, "
        "hydrogen-bond networks, rings and cages."
    ),
    "reference/publications.md": (
        "Find the papers that describe d-SEAMS and the methods behind the water and ice "
        "examples in this manual."
    ),
    "stats.md": (
        "Check public package downloads, software citations and archive use for d-SEAMS, "
        "with links to the sources of each count."
    ),
    "tutorials/bulk-ice.md": (
        "Distinguish hexagonal ice from cubic ice by counting hexagonal and "
        "double-diamond cages in the supplied cells."
    ),
    "tutorials/interface.md": (
        "Label the ice and liquid regions in a single frame containing a slab of ice in "
        "contact with water."
    ),
    "tutorials/ions.md": (
        "Classify the first shell of water around an ion while keeping the ion outside "
        "the hydrogen-bond network."
    ),
    "tutorials/monolayer.md": (
        "Count primitive rings in a sheet of water molecules and identify the "
        "four-membered rings of square ice."
    ),
    "tutorials/nanotubes.md": (
        "Identify the stacked rings of water molecules in an ice nanotube and count the "
        "prisms they form."
    ),
    "tutorials/nucleation.md": (
        "Track the largest cluster of ice-like molecules across a trajectory and follow "
        "the growth of an ice nucleus."
    ),
    "tutorials/order-parameters.md": (
        "Compute a CHILL+ label and a q6 value for the same oxygen atom and compare what "
        "each quantity measures."
    ),
    "tutorials/plumed.md": (
        "Run DSEAMS_CAGES during a PLUMED calculation and read the counts for a hexagonal "
        "ice cell at each step."
    ),
    "tutorials/rdf.md": (
        "Calculate a radial distribution from pair counts and compare the normalisation "
        "in bulk water and in a two-dimensional sheet."
    ),
}


def on_page_markdown(markdown, page, **kwargs):
    """Keep any description given by the author in the page header."""
    summary = SUMMARIES.get(page.file.src_uri)
    if summary:
        page.meta.setdefault("description", summary)
    return markdown


def on_post_build(config, **kwargs):
    """Copy Netlify _headers and /.well-known discovery assets into site_dir."""
    import shutil
    from pathlib import Path

    repo_root = Path(__file__).resolve().parents[1]
    static_root = repo_root / "static_root"
    site_dir = Path(config["site_dir"])
    if not static_root.is_dir():
        return
    for src in static_root.rglob("*"):
        if src.is_file():
            dst = site_dir / src.relative_to(static_root)
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
