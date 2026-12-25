# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

A tag carries the version of the `d-SEAMS` release that the worked examples run against. `v2.20.2` is the first one.

## [Unreleased]

## [2.20.4] - 2026-12-24

### Changed

- The worked examples run against `seams-core` `2.20.4`. `pydseamslib` and `Dseams.jl` stay at `2.20.3`, and the Rust examples at `dseams` `2.20.1`.

## [2.20.3] - 2026-12-24

### Changed

- The worked examples run against `seams-core`, `pydseamslib`, and `Dseams.jl` `2.20.3`. The Rust examples use `dseams` `2.20.1`.

## [2.20.2] - 2026-12-23

### Added

- The arithmetic guide compares the CHILL+ census for five products and four reductions on the ice Ih example alongside the archived 2.19.0 benchmark provenance. The runner checks the linked rgsafemath version and uses the same Linux package for the CLI, Julia and Rust.
- Meerkat adoption statistics page, with a weekly workflow that refreshes the public metrics snapshot.
- A workflow compares the lockfile of the Rust examples with the published advisories, on each push and once a week.
- Open Graph, Twitter card, JSON-LD, `robots.txt`, and `llms.txt`.
- Worked ice-analysis examples, and a Diataxis layout for tutorials, how-to, explanation, and reference.
- seams-core 2.14.0 CLI and binding pages, including per-atom output, signature guests, shell rings, and IceFeaturizer columns in `feature_names` order.

### Fixed

- The arithmetic guide explains the timings with eight threads. Some calls in all three builds waited for a free core, so sums that contain these calls do not compare the builds.
- Shell examples keep their results under `examples/output` so separate checkouts can run without overwriting each other's files.
- The nanotube example compares the seven square prisms in the cutoff graph with the five in the mutual graph.
- Prism counts, PLUMED cage membership and triclinic bounds use the Python frame API. The cutoff sweep updates `Frame.cutoff` in place to invalidate and rebuild the neighbour list for each radius.
- The interface profile and gallery read per-atom labels from `Frame.ice_labels` and convert positions to an array for plotting.
- Fingerprint `--library` accepts one file and the earlier comma-separated list, and each library is read at the hop count it was built with.
- Lua cages pass type 2 through on the nucleation dump.
- Lychee checks the source Markdown, and the GNU FDL licenses URL is allowlisted.

### Changed

- The arithmetic guide states that every engine from 2.20.0 on links rgsafemath. The cutoff guide says which pairs a cutoff list holds, and the linkcell page says what the engine uses it for.
- Worked examples, CI, and the arithmetic guide target `seams-core` and `pydseamslib` 2.20.2, `dseams` and `Dseams.jl` 2.20.1, and `linkcell` 0.8.8 (using `pydseams.read` and the same engine archive as the CLI, Julia, and Rust), covering in-memory mutual prism counts (`Frame.prism_counts(graph="mutual")`), in-place `Frame.cutoff` sweeps, and the 2.19.1 ring-residual and C SOAP fixes.
- Antics analytics on the published site.
- Repository links point at the d-SEAMS organisation.
- Community pages moved out of the main learning path, and the 2020 SQM plan is archived as a course artifact.
- Documentation checks run on the uv lock, with a monthly dependency update for actions and the lockfile.

### Earlier history

The first commits created the MkDocs site, the license, the style guide, and the initial Lua, Python, and example pages. Those subjects used `<area>: <summary>` rather than Conventional Commits.
