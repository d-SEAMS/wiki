# Choosing arithmetic with rgsafemath

A CHILL+ calculation adds spherical harmonics over the neighbours of each
oxygen and takes a dot product between neighbouring oxygens. The two
rounding steps have separate controls. Set them in the environment before
starting `seams` or loading a language binding. The engine reads each
setting on first use.

## Check the engine

From the
[d-SEAMS 2.20.0 release](https://github.com/d-SEAMS/seams-core/releases/tag/v2.20.0)
on, every build links [rgsafemath](https://rgsafemath.rgoswami.me/).
Versions 2.19.0 and 2.19.1 linked it by default and could be built without
it. The Meson fallback pins 0.9.0. Run `seams --features` to check the
executable. For a system library,
`pkg-config --variable=rgsafemath_version seams` reports the version. A
wheel can carry a different engine from the one on your shell path.

The same settings apply to Python, Julia, Rust, R, Lua and Fortran through
the shared engine. Installing the standalone Python package alone cannot
change the arithmetic compiled into a binding.

| Calculation | Setting | Choices |
| --- | --- | --- |
| Dot products of harmonic components | `SEAMS_PRODUCT` | `fp64` (default), `dot2`, `repro`, `ozaki-i`, `ozaki-ii` |
| Sums over neighbours | `SEAMS_SUM` | `left` (default), `pairwise`, `neumaier`, `repro` |

- Choose `dot2` with `neumaier` to compensate products and sums. Dot2
  tracks the rounding error in each product and addition
  ([Ogita, Rump and Oishi](https://doi.org/10.1137/030601818)).
- Choose `repro` for both settings to compare a fixed graph across
  traversal orders. The
  [reproducible sum](https://doi.org/10.1109/TC.2014.2345391) cannot
  reconcile different neighbour lists at a geometric cutoff. From 2.20.0
  on, one frame has one cutoff graph for any atom order, box origin and
  thread count, because a pair
  [at the cutoff](../howto/cutoff.md#pairs-at-the-cutoff) is settled
  exactly.
- `ozaki-i` splits operands into slices. [Ozaki Scheme II](https://doi.org/10.1177/10943420261467787)
  uses modular arithmetic. Performance depends on the kernel and the
  length of the dot product.

## Compare an ice census

Use the 128-oxygen ice Ih frame in the wiki checkout. At a cutoff of
3.5 Å the reference census includes `hexagonal 128`. These commands check
the entire printed census against that reference in separate processes.

```bash
# example
set -euo pipefail
export DSEAMS_NO_CITE=1
features=$(seams --features)
printf '%s\n' "$features"
grep -Fxq 'rgsafemath version: 0.9.0' <<< "$features"
ice=examples/inputs/ice1h.lammpstrj
census() {
    seams chill-plus "$ice" --type 1 --cutoff 3.5
}
reference=$(SEAMS_PRODUCT=fp64 SEAMS_SUM=left census)
printf '%s\n' "$reference"
grep -q 'hexagonal 128' <<< "$reference"
compensated=$(SEAMS_PRODUCT=dot2 SEAMS_SUM=neumaier census)
reproducible=$(SEAMS_PRODUCT=repro SEAMS_SUM=repro census)
sliced=$(SEAMS_PRODUCT=ozaki-i SEAMS_SUM=pairwise census)
modular=$(SEAMS_PRODUCT=ozaki-ii SEAMS_SUM=repro census)
test "$reference" = "$compensated"
test "$reference" = "$reproducible"
test "$reference" = "$sliced"
test "$reference" = "$modular"
```

A matching census checks the number of oxygens in each class. To detect
two particles swapping labels, compare the label vectors in atom order.
The [reproducibility workflow](https://github.com/d-SEAMS/dseams2_repro)
checks labels as well as counts. For timing comparisons, hold the input,
neighbour rule and [thread count](../howto/threading.md) fixed.

The engine also uses the library for compensated ring weights and scaled
lengths in absolute orientation. The [engine book](https://docs.dseams.info/)
describes the build settings and the [rgsafemath book](https://rgsafemath.rgoswami.me/)
gives the error bounds for individual kernels.

## Interpreting the timings

### What changes when the backend is enabled?

The [three-build comparison](https://github.com/d-SEAMS/dseams2_repro/blob/a394c26ac88da5bd3f9a7f287b6a18ae3a52c8a7/results/reference/zen5-rgsafemath-v090/README.org)
holds d-SEAMS at 2.19.0 and changes only the backend. The control
disables rgsafemath. The other builds use 0.6.0 and 0.9.0. On one
Zen 5 core, CHILL+ Dot2 took 11.56 ms in the control, 9.98 ms with
0.6.0 and 5.76 ms with 0.9.0. Ozaki-II took 142.56 ms in the control
and 10.37 ms with 0.9.0. FP64 and Ozaki-I took about the same time in
all three builds.

With eight threads, some calls in every build waited several whole
milliseconds for a free core on that shared machine. Sums that contain
these waits do not compare the builds. The record
[counts the waits](https://github.com/d-SEAMS/dseams2_repro/blob/a394c26ac88da5bd3f9a7f287b6a18ae3a52c8a7/results/reference/zen5-rgsafemath-v090/README.org#with-eight-threads)
and repeats the comparison without them. The control and 0.9.0 then take
about the same time for FP64 and Ozaki-I, and 0.9.0 is 2.1 times faster
for Dot2 and 12 times faster for Ozaki-II. From 2.19.1 on, CHILL+ starts
no thread team to classify a frame with fewer than 16,384 atoms.

### Do the labels depend on the reduction?

The archived binding runs used `SEAMS_SUM=repro`. A separate
[check of all twenty combinations](https://github.com/d-SEAMS/dseams2_repro/blob/53cc12a51a0756aeda0f6c15216cdfeae0cbfe33/README.org#L131-L149)
compares five products and four sums with that reference. The CLI and
all six bindings agreed on the ordered CHILL+ labels of all 4,096
oxygens in each of three frames. PLUMED matched its own reference on
its separate fixture. To inspect a particular setting in a new run,
look up `sum_checks.dot2.neumaier.published_chill_plus.frame_sha256`
in the binding report for the Dot2 product and Neumaier sum.

The [cancellation tests](https://github.com/d-SEAMS/dseams2_repro/blob/v2.10.0/results/reference/zen5-rgsafemath-v090/repro_stress.csv)
check a different property. In two sums with large cancelling terms,
both rgsafemath versions recovered the residuals of `8.192e-9` and
`1.25e-7`. The control returned zero for both.

### What changes between engine revisions?

The [paired 2.19.0 measurements](https://github.com/d-SEAMS/dseams2_repro/blob/v2.10.0/results/reference/zen5-rgsafemath-v090/paired/README.org)
compare two engine revisions at each product setting on one Zen 5 core.
For example, Dot2 took 17.48 ms at `c8bfae8b8` and 6.19 ms at
`v2.19.0` for the same CHILL+ workload. FP64 took 5.15 ms at
`v2.19.0`. The 2.82× speedup compares Dot2 with itself across
revisions. All four comparable products agreed on the labels for
315,659 particle observations. Four-neighbour search took 33.84 ms
against 31.20 ms at the baseline. Measure the stages your analysis uses.

### What changes for a binding?

The [binding measurements](https://github.com/d-SEAMS/dseams2_repro/blob/5313da12f86c71ab078067585d1877d3d415c4e2/results/reference/zen5-binding-revisions-219/README.org)
compare the 2.18.8 and 2.19.0 sources for the engine and each binding
together. For Julia, the 2.19.0 source is the
[release commit](https://github.com/d-SEAMS/Dseams.jl/commit/23dad764fcb8bae30fb878df4fbb8d9b1fe5713b).
Each cell gives the time for 2.18.8 divided by the time for 2.19.0 on
one Zen 5 core. Both run orders favoured 2.19.0 in each comparison.

| Interface | FP64 | Dot2 | Ozaki-I | Ozaki-II |
|-----------|-----:|-----:|--------:|---------:|
| CLI | 1.326 | 1.312 | 2.662 | 1.222 |
| Fortran | 1.418 | 1.356 | 2.789 | 1.402 |
| Julia | 1.474 | 1.648 | 2.734 | 1.476 |
| Lua | 1.031 | 1.044 | 2.122 | 1.370 |
| Python | 2.400 | 2.301 | 4.034 | 2.064 |
| R | 1.421 | 1.395 | 2.687 | 1.443 |
| Rust | 1.413 | 1.455 | 2.875 | 1.413 |

Compare versions within each row. For example, Python took 79.16 ms
and 19.62 ms for OVITO CHILL+ with Ozaki-I. R timed the same classifier.
Lua timed published CHILL+, and the CLI included process launch and
input from two files. Fortran, Julia and Rust timed CHILL. All seven
also computed published CHILL+ on three common frames outside the timer.
The ordered labels for those frames matched in all 224 processes.

A [repeat with the portable runner](https://github.com/d-SEAMS/dseams2_repro/blob/5313da12f86c71ab078067585d1877d3d415c4e2/results/reference/zen5-binding-revisions-219/replay/summary.csv)
checked the loaded libraries and ran 224 fresh processes. The speedups
ranged from 1.21× for Lua FP64 to 4.71× for Python Ozaki-I. Both run
orders again favoured 2.19.0 across all 28 comparisons.

## Checking nearly planar rings

A small out-of-plane displacement can disappear when the shape
calculation subtracts two nearly equal squared lengths. In 2.19.0 a
regular hexagon of radius 2.75 gave the same shape measure for
alternating heights of `±1e-8` and `±1e-10`. If the difference matters
to your analysis, use 2.19.1 or later, which ships the
[direct residual calculation](https://github.com/d-SEAMS/seams-core/commit/2c3d1922a3dec075843724eaea1624a29475da42).
For radius `r` and small alternating heights `±h`, the reference value
is `100 h² / (r² + h²)`. Changing the product alone cannot recover
a residual lost in the subtraction.

## Recomputing built-in C SOAP spectra from 2.19.0

If you called `seams_soap_spectrum` with the built-in C implementation
in 2.19.0, recompute your spectra with 2.19.1 or later, which ships the
[radial pair correction](https://github.com/d-SEAMS/seams-core/commit/8bea7f7b50518193bc94e6595d94c82191becf88).
2.19.0 ignores the requested Gaussian width and copies the start
of the full square into the packed output. For two radial functions
it returns pair (1,0) in place of (1,1). Changing the arithmetic
settings cannot correct the radial pairs. Python and Lua use the full
square. The optional rgdesc backend computes its own spectra.
