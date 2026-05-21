from __future__ import annotations

from collections import Counter

import numpy as np
import matplotlib.pyplot as plt

from HistogramPlotter import HistogramPlotter
from ParticleLabels import ParticleLabels


class ParticlePlotter:
    """Plots for generated and transported particle identifiers."""

    def __init__(self, labels: ParticleLabels, histograms: HistogramPlotter):
        self.labels = labels
        self.histograms = histograms

    def bar_counter(self, ax, counter, title, max_items=12, label_fn=str):
        items = counter.most_common(max_items)
        labels = [label_fn(k) for k, _ in items]
        values = [v for _, v in items]
        ax.bar(labels, values)
        ax.set_title(title)
        self.histograms.set_log_count_axis(ax)
        ax.set_ylabel("count")
        ax.tick_params(axis="x", rotation=45)

    def plot_particle_bars(self, data):
        fig, axes = plt.subplots(len(data), 3, figsize=(14, 3.5 * max(1, len(data))))
        if len(data) == 1:
            axes = np.asarray([axes])
        for row, (name, d) in zip(axes, data.items()):
            self.bar_counter(row[0], Counter(d.get("init_pdg", [])), f"{name}: init particles", label_fn=self.labels.plot_label)
            self.bar_counter(row[1], Counter(d.get("decay_mother_pdg", [])), f"{name}: decay mothers", label_fn=self.labels.plot_label)
            self.bar_counter(row[2], Counter(d.get("decay_daughter_pdg", [])), f"{name}: decay daughters", label_fn=self.labels.plot_label)
        plt.tight_layout()
        return fig, axes
