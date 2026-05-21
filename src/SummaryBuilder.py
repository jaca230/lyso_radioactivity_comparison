from __future__ import annotations

from collections import Counter

import numpy as np
import pandas as pd

from ParticleLabels import ParticleLabels


class SummaryBuilder:
    """Build compact pandas summaries for loaded comparison samples."""

    def __init__(self, labels: ParticleLabels):
        self.labels = labels

    def named_counter(self, values):
        return {self.labels.plot_label(k): v for k, v in Counter(values).items()}

    def make_summary(self, data):
        rows = []
        for name, d in data.items():
            rows.append(
                {
                    "sample": name,
                    "events": d["entries"],
                    "init_particles": len(d.get("init_pdg", [])),
                    "unique_init_pdgs": self.named_counter(d.get("init_pdg", [])),
                    "calo_hits": len(d["calo_id"]),
                    "hit_crystals": len(set(d["calo_id"])),
                    "mean_hits_per_event": np.mean(d["calo_hits_per_event"]) if len(d["calo_hits_per_event"]) else 0.0,
                    "mean_crystals_per_event": np.mean(d["calo_crystals_per_event"]) if len(d["calo_crystals_per_event"]) else 0.0,
                    "mean_calo_E_per_event": np.mean(d["calo_energy_per_event"]) if len(d["calo_energy_per_event"]) else 0.0,
                    "unique_calo_hit_owner_pdgs": self.named_counter(d["calo_pdg"]),
                    "decay_mothers": self.named_counter(d.get("decay_mother_pdg", [])),
                    "decay_daughters": self.named_counter(d.get("decay_daughter_pdg", [])),
                }
            )
        return pd.DataFrame(rows)
