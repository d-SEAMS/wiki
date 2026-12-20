# Ice nanotubes

Quasi-one-dimensional ice is a stack of rings. When two rings of the same size sit on a common axis and the bonds between them close a prism, d-SEAMS counts a prism block. Squares give tetragonal prisms, the block inside a square ice nanotube.

The input `examples/inputs/nanotube.lammpstrj` is eight squares of side 2.75 angstrom, stacked every 2.80 angstrom: 32 oxygens. The search reports perfect and imperfect prisms of size 3, 4, 5, and 6.

The graph matters at the ends of the tube. The 2.19.0 Python wheel's `prism_counts` uses the frame's bond graph. A 3.5 angstrom cutoff gives seven perfect square prisms. The CLI, Julia and Rust use the mutual four-nearest-neighbour graph and find five. The Python example runs both counts and plots the mutual count. Put the 2.19.0 `seams` executable on `PATH` for the comparison.

=== "Python"

    ```python
    # example
    import subprocess
    from pathlib import Path

    from pydseams import read

    from examples.render import panel, save

    path = "examples/inputs/nanotube.lammpstrj"
    frame = read(path, atom_type=1, cutoff=3.5, bonded="cutoff")
    cutoff = frame.prism_counts(max_depth=6)
    assert cutoff == {3: (0, 0), 4: (7, 0), 5: (0, 0), 6: (0, 0)}
    print("cutoff", cutoff)

    rows = subprocess.check_output(
        ["seams", "prisms", path, "--type", "1", "--cutoff", "3.5"], text=True
    )
    by_size = {}
    for line in rows.splitlines():
        if line.startswith("size "):
            _, size, _, perfect, _, imperfect = line.split()
            by_size[int(size)] = int(perfect)
            assert int(imperfect) == 0
    assert by_size[4] == 5
    assert by_size[3] == by_size[5] == by_size[6] == 0
    print(rows)

    chart, ax = panel()
    ax.bar(["3", "4", "5", "6"], [by_size[n] for n in (3, 4, 5, 6)], color="#0e4da4")
    ax.set_xlabel("ring size")
    ax.set_ylabel("perfect prisms")
    ax.set_title("Stacked squares")
    save(chart, Path("docs/images/figures/prisms.png"))
    ```

=== "Julia"

    ```julia
    # example
    using Dseams

    sys = System()
    seams_system_read(sys, "examples/inputs/nanotube.lammpstrj", 1, 1)
    perfect = seams_prisms(sys)
    # Index 5 is size 4. Index 7 is size 6.
    @assert perfect[5] == 5
    @assert perfect[4] == 0 && perfect[6] == 0 && perfect[7] == 0
    println(perfect)
    ```

=== "Rust"

    ```rust
    // example
    fn main() {
        let mut system = seams::System::new().expect("system");
        system
            .read("examples/inputs/nanotube.lammpstrj", 1, 1)
            .expect("read");
        let prisms = system
            .prisms(&seams::PrismOptions::default())
            .expect("prisms");
        assert_eq!(prisms.perfect[4], 5);
        assert_eq!(prisms.perfect[3], 0);
        assert_eq!(prisms.perfect[5], 0);
        assert_eq!(prisms.perfect[6], 0);
        println!("tetragonal {}", prisms.perfect[4]);
    }
    ```

=== "CLI"

    ```bash
    # example
    set -euo pipefail
    mkdir -p examples/output
    seams prisms examples/inputs/nanotube.lammpstrj --type 1 --cutoff 3.5 | tee examples/output/prisms.txt
    grep -q "size 4 perfect 5 imperfect 0" examples/output/prisms.txt
    grep -q "perfect 5 imperfect 0" examples/output/prisms.txt
    ```

![Perfect prisms in the stacked squares](../images/figures/prisms.png)

The mutual graph keeps five perfect tetragonal prisms. Both graphs give zero for all other sizes and find no imperfect blocks. A render of the stack is in the [gallery](../reference/gallery.md). Why a prism is the one-dimensional ice unit is in [Prisms and cages](../explanation/cages.md).
