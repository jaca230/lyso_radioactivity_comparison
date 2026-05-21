from __future__ import annotations

from LysoComparison import LysoComparison


COMPARE = LysoComparison()

WORKSPACE = COMPARE.config.workspace
SAMPLES = COMPARE.config.samples
PARTICLE_NAMES = COMPARE.labels.mathtext
PLAIN_PARTICLE_NAMES = COMPARE.labels.plain
ENERGY_ANNOTATIONS = COMPARE.annotations.items
UPROOT_FILTERS = COMPARE.config.uproot_filters
LOAD_CHUNK_SIZE = COMPARE.config.load_chunk_size


def particle_label(pdg: int) -> str:
    return COMPARE.labels.plot_label(pdg)


def particle_widget_label(pdg: int) -> str:
    return COMPARE.labels.widget_label(pdg)


def is_probably_root_file(path) -> bool:
    return COMPARE.loader.is_probably_root_file(path)


def ak_flat_numpy(array, dtype=None):
    return COMPARE.arrays.flat_numpy(array, dtype)


def per_event_unique_count(ids_by_event):
    return COMPARE.arrays.per_event_unique_count(ids_by_event)


def per_event_crystal_edep(ids_by_event, edep_by_event):
    return COMPARE.arrays.per_event_crystal_edep(ids_by_event, edep_by_event)


def selected_mask(pdg_array, selected_pdgs):
    return COMPARE.arrays.selected_mask(pdg_array, selected_pdgs)


def load_sample(path, name=None, chunk_size=LOAD_CHUNK_SIZE, *, include_truth=True):
    return COMPARE.loader.load_sample(path, name=name, chunk_size=chunk_size, include_truth=include_truth)


def load_samples(samples=SAMPLES, *, include_truth=True, chunk_size=LOAD_CHUNK_SIZE):
    return COMPARE.loader.load_samples(samples, include_truth=include_truth, chunk_size=chunk_size)


def named_counter(values):
    return COMPARE.summary.named_counter(values)


def make_summary(data):
    return COMPARE.summary.make_summary(data)


def set_log_count_axis(ax):
    return COMPARE.histograms.set_log_count_axis(ax)


def bar_counter(ax, counter, title, max_items=12, label_fn=str):
    return COMPARE.particles.bar_counter(ax, counter, title, max_items=max_items, label_fn=label_fn)


def plot_particle_bars(data):
    return COMPARE.particles.plot_particle_bars(data)


def clipped_range(arrays_by_name, clip_quantile):
    return COMPARE.histograms.clipped_range(arrays_by_name, clip_quantile)


def draw_hist(ax, arrays_by_name, *, bins=80, xlabel="", integer_bins=False, clip_quantile=0.995, log_scale=True):
    return COMPARE.histograms.draw_hist(ax, arrays_by_name, bins=bins, xlabel=xlabel, integer_bins=integer_bins, clip_quantile=clip_quantile, log_scale=log_scale)


def annotate_energies(ax, annotations, *, color="0.25"):
    return COMPARE.histograms.annotate_energies(ax, annotations, color=color)


def default_annotations():
    return COMPARE.annotations.default_plot_lines()


def plot_hit_distributions(data, *, clip_quantile=0.995, bins=80, log_scale=True, annotations=None):
    return COMPARE.activity.plot_hit_distributions(data, clip_quantile=clip_quantile, bins=bins, log_scale=log_scale, annotations=annotations)


def plot_crystal_level(data, *, clip_quantile=0.995, bins=80, log_scale=True, annotations=None):
    return COMPARE.activity.plot_crystal_level(data, clip_quantile=clip_quantile, bins=bins, log_scale=log_scale, annotations=annotations)


def load_crystal_positions(path):
    return COMPARE.geometry_loader.load_crystal_positions(path)


def crystal_index_map(crystals, data):
    return COMPARE.geometry.crystal_index_map(crystals, data)


def plot_crystal_index_histograms(data, crystals):
    return COMPARE.geometry.plot_crystal_index_histograms(data, crystals)


def plot_source_vertices(data, max_points=20000):
    return COMPARE.geometry.plot_source_vertices(data, max_points=max_points)


def plot_crystal_occupancy_projection(data, crystals):
    return COMPARE.geometry.plot_crystal_occupancy_projection(data, crystals)


def create_interactive_dashboard(data):
    return COMPARE.dashboard.create(data)
