from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from EnergyAnnotations import EnergyAnnotations


class HistogramPlotter:
    """Shared histogram drawing used by static and interactive comparisons."""

    def __init__(self, annotations: EnergyAnnotations):
        self.annotations = annotations

    def set_log_count_axis(self, ax):
        ax.set_yscale("log")
        ax.set_ylim(bottom=0.8)

    def clipped_range(self, arrays_by_name, clip_quantile):
        finite_parts = [np.asarray(v, dtype=float)[np.isfinite(v)] for v in arrays_by_name.values() if len(v)]
        if not finite_parts:
            return None, None, {}
        finite = np.concatenate(finite_parts)
        low = float(np.min(finite))
        high = float(np.quantile(finite, clip_quantile))
        if high <= low:
            high = float(np.max(finite))
        if high <= low:
            high = low + 1.0
        omissions = {}
        for name, values in arrays_by_name.items():
            values = np.asarray(values, dtype=float)
            shown = values[np.isfinite(values) & (values >= low) & (values <= high)]
            omissions[name] = int(np.sum(np.isfinite(values)) - len(shown))
        return low, high, omissions

    def draw_hist(self, ax, arrays_by_name, *, bins=80, xlabel="", integer_bins=False, clip_quantile=0.995, log_scale=True):
        low, high, omissions = self.clipped_range(arrays_by_name, clip_quantile)
        if low is None:
            ax.set_title(f"{xlabel}: no entries")
            return []
        hist_bins = np.arange(np.floor(low) - 0.5, np.ceil(high) + 1.5, 1.0) if integer_bins else bins
        colors = plt.rcParams["axes.prop_cycle"].by_key()["color"]
        handles = []
        for index, (name, values) in enumerate(arrays_by_name.items()):
            values = np.asarray(values, dtype=float)
            shown = values[np.isfinite(values) & (values >= low) & (values <= high)]
            color = colors[index % len(colors)]
            hist_range = None if integer_bins else (low, high)
            ax.hist(shown, bins=hist_bins, range=hist_range, histtype="stepfilled", color=color, alpha=0.22, edgecolor="none")
            hist = ax.hist(shown, bins=hist_bins, range=hist_range, histtype="step", color=color, alpha=1.0, linewidth=1.7, label=name)
            handles.append(hist[2][0])
        ax.set_xlabel(xlabel)
        ax.set_ylabel("count")
        if log_scale:
            self.set_log_count_axis(ax)
        else:
            ax.set_ylim(bottom=0)
        self.add_clip_note(ax, clip_quantile, omissions)
        return handles

    def add_clip_note(self, ax, clip_quantile, omissions):
        note = f"q≤{clip_quantile:.3f}"
        omitted_total = sum(omissions.values())
        if omitted_total:
            note += f" | out {omitted_total}"
        ax.text(
            0.0,
            -0.20,
            note,
            transform=ax.transAxes,
            va="top",
            ha="left",
            fontsize=7,
            bbox={"boxstyle": "round,pad=0.12", "facecolor": "white", "edgecolor": "0.85", "alpha": 0.92},
            clip_on=False,
        )

    def annotate_energies(self, ax, annotations, *, color="0.25"):
        ymin, ymax = ax.get_ylim()
        for energy, label in annotations:
            ax.axvline(energy, color=color, linestyle=":", linewidth=1.2, alpha=0.9)
            ax.text(
                energy,
                ymax,
                label,
                rotation=90,
                va="top",
                ha="right",
                fontsize=8,
                color=color,
                bbox={"boxstyle": "round,pad=0.15", "facecolor": "white", "edgecolor": "none", "alpha": 0.75},
                clip_on=True,
            )
        ax.set_ylim(ymin, ymax)
