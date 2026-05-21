from __future__ import annotations

from collections import Counter

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

from HistogramPlotter import HistogramPlotter
from ParticlePlotter import ParticlePlotter


class GeometryPlotter:
    """Geometry-aware occupancy and source-position plots."""

    def __init__(self, histograms: HistogramPlotter, particles: ParticlePlotter):
        self.histograms = histograms
        self.particles = particles

    def crystal_index_map(self, crystals, data):
        seen = set(crystals["calo_id"].astype(int))
        for d in data.values():
            seen.update(int(v) for v in d["calo_id"])
        return {calo_id: index for index, calo_id in enumerate(sorted(seen))}

    def plot_crystal_index_histograms(self, data, crystals):
        id_to_index = self.crystal_index_map(crystals, data)
        fig, axes = plt.subplots(len(data), 2, figsize=(14, 3.6 * max(1, len(data))))
        if len(data) == 1:
            axes = np.asarray([axes])
        for row, (name, d) in zip(axes, data.items()):
            indices = np.asarray([id_to_index[int(calo_id)] for calo_id in d["calo_id"]], dtype=int)
            row[0].hist(indices, bins=np.arange(-0.5, len(id_to_index) + 0.5, 1.0), color="0.35", alpha=0.85)
            row[0].set_title(f"{name}: all lit crystals")
            row[0].set_xlabel("re-indexed LYSO crystal")
            row[0].set_ylabel("MC calo hits")
            row[0].set_xlim(-0.5, len(id_to_index) - 0.5)
            self.histograms.set_log_count_axis(row[0])
            self.particles.bar_counter(row[1], Counter(d["calo_pdg"]), f"{name}: calo hit owners", max_items=12, label_fn=self.particles.labels.plot_label)
            row[1].set_xlabel("calo hit owner")
        plt.tight_layout()
        return fig, axes

    def plot_source_vertices(self, data, max_points=20000):
        for d in data.values():
            if "init_phi" not in d and "init_x" in d:
                d["init_phi"] = np.arctan2(d["init_y"], d["init_x"])
        fig, axes = plt.subplots(len(data), 2, figsize=(13, 3.8 * max(1, len(data))))
        if len(data) == 1:
            axes = np.asarray([axes])
        for row, (name, d) in zip(axes, data.items()):
            for ax, x_col, y_col, title in [
                (row[0], "init_phi", "z", rf"{name}: source $\phi$ vs z"),
                (row[1], "x", "y", f"{name}: source x vs y"),
            ]:
                x = self.init_coord(d, x_col)
                y = self.init_coord(d, y_col)
                mask = np.isfinite(x) & np.isfinite(y)
                x, y = x[mask], y[mask]
                if len(x) > max_points:
                    idx = np.linspace(0, len(x) - 1, max_points).astype(int)
                    x, y = x[idx], y[idx]
                ax.hist2d(x, y, bins=80, norm=LogNorm(vmin=1), cmap="viridis")
                units = {"x": "cm", "y": "cm", "z": "cm", "init_phi": "rad"}
                ax.set_title(title)
                ax.set_xlabel(f"{x_col} [{units.get(x_col, '')}]".rstrip())
                ax.set_ylabel(f"{y_col} [{units.get(y_col, '')}]".rstrip())
                ax.set_aspect("equal" if x_col in {"x", "y"} and y_col in {"x", "y"} else "auto")
        plt.tight_layout()
        return fig, axes

    def plot_crystal_occupancy_projection(self, data, crystals):
        fig, axes = plt.subplots(len(data), 2, figsize=(13, 4 * max(1, len(data))))
        if len(data) == 1:
            axes = np.asarray([axes])
        for row, (name, d) in zip(axes, data.items()):
            for ax, x_col, y_col, title in [
                (row[0], "phi", "z", rf"{name}: $\phi$ vs z"),
                (row[1], "x", "y", f"{name}: x vs y"),
            ]:
                counts = Counter(d["calo_id"])
                plot_df = crystals.copy()
                plot_df["count"] = plot_df["calo_id"].map(counts).fillna(0).astype(float)
                ax.scatter(plot_df[x_col], plot_df[y_col], s=8, c="0.88", linewidths=0)
                hit_df = plot_df[plot_df["count"] > 0]
                if len(hit_df):
                    sc = ax.scatter(hit_df[x_col], hit_df[y_col], s=22, c=hit_df["count"], cmap="viridis", norm=LogNorm(vmin=1, vmax=max(1, hit_df["count"].max())), linewidths=0)
                    plt.colorbar(sc, ax=ax, label="MC calo hits")
                units = {"x": "cm", "y": "cm", "z": "cm", "phi": "rad"}
                ax.set_title(title)
                ax.set_xlabel(f"{x_col} [{units.get(x_col, '')}]".rstrip())
                ax.set_ylabel(f"{y_col} [{units.get(y_col, '')}]".rstrip())
                ax.set_aspect("equal" if x_col in {"x", "y"} and y_col in {"x", "y"} else "auto")
        plt.tight_layout()
        return fig, axes

    def init_coord(self, d, name):
        key = name if name.startswith("init_") else f"init_{name}"
        return np.asarray(d[key], dtype=float)
