from __future__ import annotations

from functools import lru_cache

import ipywidgets as widgets
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

from ActivityPlotter import ActivityPlotter
from AwkwardArrayTools import AwkwardArrayTools
from EnergyAnnotations import EnergyAnnotations
from HistogramPlotter import HistogramPlotter


class InteractiveDashboard:
    """ipywidgets dashboard for comparing calorimeter activity by sample."""

    def __init__(
        self,
        arrays: AwkwardArrayTools,
        annotations: EnergyAnnotations,
        histograms: HistogramPlotter,
        activity: ActivityPlotter,
    ):
        self.arrays = arrays
        self.annotations = annotations
        self.histograms = histograms
        self.activity = activity

    def create(self, data):
        @lru_cache(maxsize=256)
        def sample_stats(sample_name):
            d = data[sample_name]
            return {
                "hits_per_event": d["calo_hits_per_event"],
                "energy_per_event": d["calo_energy_per_event"],
                "hit_edep": d["calo_edep"],
                "hit_time": d["calo_time"],
                "crystals_per_event": d["calo_crystals_per_event"],
                "crystal_edep": d["calo_crystal_edep"],
            }

        sample_selector = widgets.SelectMultiple(options=list(data), value=tuple(data), description="Samples", rows=min(8, max(4, len(data))), layout=widgets.Layout(width="360px"))
        clip_entry = widgets.BoundedFloatText(value=0.995, min=0.90, max=1.0, step=0.001, description="Clip q", layout=widgets.Layout(width="190px"))
        bins_entry = widgets.BoundedIntText(value=80, min=10, max=200, step=5, description="Bins", layout=widgets.Layout(width="170px"))
        log_checkbox = widgets.Checkbox(value=True, description="Log y")
        energy_line_checkboxes = {
            item["key"]: widgets.Checkbox(value=item.get("default", True), description=item["checkbox_label"], indent=False)
            for item in self.annotations.items
        }
        energy_line_box = widgets.VBox(
            list(energy_line_checkboxes.values()),
            layout=widgets.Layout(border="1px solid #ddd", padding="6px 8px", max_height="210px", overflow="auto", width="390px"),
        )
        controls = widgets.VBox(
            [
                widgets.HBox([sample_selector, widgets.VBox([widgets.HTML("<b>Energy annotations</b>"), energy_line_box])]),
                widgets.HBox([clip_entry, bins_entry, log_checkbox]),
            ]
        )
        out = widgets.Output()

        def selected_annotations():
            return [(item["energy"], item["plot_label"]) for item in self.annotations.items if energy_line_checkboxes[item["key"]].value]

        def redraw(_=None):
            with out:
                out.clear_output(wait=True)
                self.draw(
                    {
                        name: sample_stats(name)
                        for name in tuple(sample_selector.value)
                    },
                    tuple(sample_selector.value),
                    float(clip_entry.value),
                    int(bins_entry.value),
                    bool(log_checkbox.value),
                    selected_annotations(),
                )

        for control in [sample_selector, clip_entry, bins_entry, log_checkbox, *energy_line_checkboxes.values()]:
            control.observe(redraw, names="value")
        display(controls, out)
        redraw()
        return controls, out

    def draw(self, stats, sample_names, clip_quantile, bins, log_scale, annotations):
        if not sample_names:
            display(Markdown("**Select at least one sample.**"))
            return

        with plt.ioff():
            fig, axes = plt.subplots(3, 2, figsize=(14, 14.5))
        axes = axes.ravel()
        handles = self.histograms.draw_hist(axes[0], {n: s["hits_per_event"] for n, s in stats.items()}, bins=bins, xlabel="MC calo hits / event", integer_bins=True, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[1], {n: s["energy_per_event"] for n, s in stats.items()}, bins=bins, xlabel="sum calo Edep / event [MeV]", clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[2], {n: s["hit_edep"] for n, s in stats.items()}, bins=bins, xlabel="MC calo hit Edep [MeV]", clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.annotate_energies(axes[2], annotations)
        self.histograms.draw_hist(axes[3], {n: s["hit_time"] for n, s in stats.items()}, bins=bins, xlabel="MC calo hit time [ns]", clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[4], {n: s["crystals_per_event"] for n, s in stats.items()}, bins=bins, xlabel="lit calo crystals / event", integer_bins=True, clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.draw_hist(axes[5], {n: s["crystal_edep"] for n, s in stats.items()}, bins=bins, xlabel="summed calo Edep / crystal / event [MeV]", clip_quantile=clip_quantile, log_scale=log_scale)
        self.histograms.annotate_energies(axes[5], annotations)
        if handles:
            fig.legend(handles, sample_names, loc="upper center", bbox_to_anchor=(0.5, 1.01), ncol=min(len(sample_names), 3), frameon=False)
        fig.suptitle("Calo hit activity", y=1.035, fontsize=11)
        fig.subplots_adjust(hspace=0.54, wspace=0.28, top=0.92, bottom=0.07)
        display(fig)
        plt.close(fig)
