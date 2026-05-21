from __future__ import annotations

from ActivityPlotter import ActivityPlotter
from AwkwardArrayTools import AwkwardArrayTools
from EnergyAnnotations import EnergyAnnotations
from GeometryLoader import GeometryLoader
from GeometryPlotter import GeometryPlotter
from HistogramPlotter import HistogramPlotter
from InteractiveDashboard import InteractiveDashboard
from LysoCompareConfig import LysoCompareConfig
from ParticleLabels import ParticleLabels
from ParticlePlotter import ParticlePlotter
from SampleLoader import SampleLoader
from SummaryBuilder import SummaryBuilder


class LysoComparison:
    """Composition root for the radioactivity comparison helpers."""

    def __init__(self, config: LysoCompareConfig | None = None):
        self.config = config or LysoCompareConfig()
        self.arrays = AwkwardArrayTools()
        self.labels = ParticleLabels()
        self.annotations = EnergyAnnotations()
        self.histograms = HistogramPlotter(self.annotations)
        self.loader = SampleLoader(self.config, self.arrays)
        self.summary = SummaryBuilder(self.labels)
        self.particles = ParticlePlotter(self.labels, self.histograms)
        self.activity = ActivityPlotter(self.histograms, self.annotations)
        self.geometry_loader = GeometryLoader()
        self.geometry = GeometryPlotter(self.histograms, self.particles)
        self.dashboard = InteractiveDashboard(
            self.arrays,
            self.annotations,
            self.histograms,
            self.activity,
        )
