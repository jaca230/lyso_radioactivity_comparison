from __future__ import annotations

import matplotlib.pyplot as plt

from EnergyAnnotations import EnergyAnnotations
from HistogramPlotter import HistogramPlotter


class ActivityPlotter:
    """Hit-level and crystal-level calorimeter activity plots."""

    def __init__(self, histograms: HistogramPlotter, annotations: EnergyAnnotations):
        self.histograms = histograms
        self.annotations = annotations

    def plot_hit_distributions(self, data, *, clip_quantile=0.995, bins=80, log_scale=True, annotations=None):
        annotations = self.annotations.default_plot_lines() if annotations is None else annotations
        fig, axes = plt.subplots(2, 2, figsize=(13, 9.5))
        axes = axes.ravel()
        handles = self.histograms.draw_hist(axes[0], {n: d["calo_hits_per_event"] for n, d in data.items()}, xlabel="MC calo hits / event", integer_bins=True, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[1], {n: d["calo_energy_per_event"] for n, d in data.items()}, xlabel="sum calo Edep / event [MeV]", bins=bins, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[2], {n: d["calo_edep"] for n, d in data.items()}, xlabel="MC calo hit Edep [MeV]", bins=bins, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.annotate_energies(axes[2], annotations)
        self.histograms.draw_hist(axes[3], {n: d["calo_time"] for n, d in data.items()}, xlabel="MC calo hit time [ns]", bins=bins, clip_quantile=clip_quantile, log_scale=log_scale)
        if handles:
            fig.legend(handles, list(data), loc="upper center", bbox_to_anchor=(0.5, 1.02), ncol=min(len(data), 3), frameon=False)
        fig.subplots_adjust(hspace=0.54, wspace=0.28, top=0.88, bottom=0.16)
        return fig, axes

    def plot_crystal_level(self, data, *, clip_quantile=0.995, bins=80, log_scale=True, annotations=None):
        annotations = self.annotations.default_plot_lines() if annotations is None else annotations
        fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
        handles = self.histograms.draw_hist(axes[0], {n: d["calo_crystals_per_event"] for n, d in data.items()}, xlabel="lit calo crystals / event", integer_bins=True, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[1], {n: d["calo_crystal_edep"] for n, d in data.items()}, xlabel="summed calo Edep / crystal / event [MeV]", bins=bins, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.annotate_energies(axes[1], annotations)
        if handles:
            fig.legend(handles, list(data), loc="upper center", bbox_to_anchor=(0.5, 1.05), ncol=min(len(data), 3), frameon=False)
        fig.subplots_adjust(wspace=0.28, top=0.80, bottom=0.30)
        return fig, axes
