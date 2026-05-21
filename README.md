# LYSO Radioactivity Comparison

Small playground for generating and comparing radioactivity-only Monte Carlo
samples in the PIONEER LYSO calorimeter.

The main use case is to compare several source models before deciding which one
to mix into detector-response and ML-production studies:

- `compact_lu176`: compact custom Lu-176 beta plus Hf-176 de-excitation model.
- `rdm_lu176`: Geant4 radioactive-decay machinery seeded with Lu-176 ions.
- `empirical_beta_gamma`: empirical beta/gamma proxy source.
- `am241_alpha`: compact Am-241 alpha model through the new radioactivity path.
- `emma_am241_source`: legacy Emma-style `/gen/select source` alpha path.

Generated ROOT files and rendered macros are written under `outputs/` and are
ignored by git.

## Environment

This repository is meant to run inside the PIONEER simulation environment. It
expects:

- a built `G4Pioneer` at `/simulation/docker/install/bin/G4Pioneer`;
- baseline geometry at `/workdir/baseline_geometry.gdml`;
- the LYSO RadSource tagger at `/workdir/radioactivity/tag_lyso_radsource.py`;
- Python packages for notebook analysis, listed in `requirements.txt`;
- ROOT/PyROOT from the PIONEER container, not from pip.

Typical setup inside the container:

```bash
cd /simulation
env MIDASSYS=/simulation/reco_testbeam/.artifacts/midas ./setup.sh -r
source /simulation/docker/setenv.sh
```

## Generate Samples

From this directory:

```bash
cd /workdir/playground/lyso_radioactivity_comparison
./scripts/generate_samples.sh --mode all --events 100000
```

Quick smoke test:

```bash
./scripts/generate_samples.sh --mode compact --events 10
```

Useful modes:

```bash
./scripts/generate_samples.sh --mode compact --events 1000
./scripts/generate_samples.sh --mode rdm --events 1000
./scripts/generate_samples.sh --mode empirical --events 1000
./scripts/generate_samples.sh --mode am241 --events 1000
./scripts/generate_samples.sh --mode emma-am241 --events 1000
./scripts/generate_samples.sh --dry-run --mode all
```

Run the script help for all options:

```bash
./scripts/generate_samples.sh --help
```

## Notebooks

Open the notebooks in `notebooks/`:

- `compare_lyso_radioactivity.ipynb`: static summary plots.
- `compare_lyso_radioactivity_interactive.ipynb`: widgets for clipping,
  binning, samples, and energy-line annotations.
- `lu176_rdm_energy_shift_visual.ipynb`: reads local Geant4 data tables and
  visualizes why RDM Lu-176 can show lower/split energy features compared with
  the compact source model.

The notebooks are intentionally thin wrappers around the Python modules in
`src/`.

## Code Layout

- `macros/*.mac.in`: macro templates rendered by the generation script.
- `scripts/generate_samples.sh`: tags the geometry and runs selected models.
- `src/LysoCompareConfig.py`: paths and loading defaults.
- `src/SampleLoader.py`: ROOT loading with `uproot`/`awkward`.
- `src/EnergyAnnotations.py`: energy-line annotations for plots.
- `src/ParticleLabels.py`: compact particle labels.
- `src/ActivityPlotter.py`: hit/crystal energy and multiplicity plots.
- `src/ParticlePlotter.py`: particle count plots.
- `src/GeometryLoader.py` and `src/GeometryPlotter.py`: crystal positions and
  occupancy projections.
- `src/InteractiveDashboard.py`: widget dashboard.
- `src/lyso_compare.py`: compatibility facade imported by notebooks.

## Notes

For RDM Lu-176, the Geant4 source creates a Lu-176 ion and lets
`G4RadioactiveDecayPhysics` handle the beta decay and Hf-176 de-excitation. The
calorimeter hit owner PDG can therefore be a parent/daughter ion, and gamma
energy may be deposited by secondary electrons after transport. The comparison
plots are intended for qualitative model checks, not per-step truth accounting.

Generated files can be large. Keep ROOT files, rendered macros, tagged GDML, and
notebook checkpoints out of commits.
