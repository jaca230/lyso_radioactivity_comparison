from __future__ import annotations

from pathlib import Path


class LysoCompareConfig:
    """Central paths and loading defaults for the LYSO comparison workspace."""

    def __init__(self, workspace: Path | str = "/workdir/playground/lyso_radioactivity_comparison"):
        self.workspace = Path(workspace)
        self.load_chunk_size = 20000
        self.uproot_filters = ["init.*", "calo.*", "decay.*"]
        self.samples = {
            "compact_lu176": self.workspace / "outputs/compact_lu176.root",
            "rdm_lu176": self.workspace / "outputs/rdm_lu176.root",
            "empirical_beta_gamma": self.workspace / "outputs/empirical_beta_gamma.root",
            "am241_alpha": self.workspace / "outputs/am241_alpha.root",
            "emma_am241_source": self.workspace / "outputs/emma_am241_source.root",
        }
