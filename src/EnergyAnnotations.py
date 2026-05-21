from __future__ import annotations


class EnergyAnnotations:
    """Expected energy guide lines for LYSO radioactivity comparison plots."""

    def __init__(self):
        self.items = [
            {"key": "lu176_088", "checkbox_label": "Lu-176 88.3 keV", "plot_label": r"$88.3\,\mathrm{keV}$", "energy": 0.0883, "default": True},
            {"key": "lu176_202", "checkbox_label": "Lu-176 201.8 keV", "plot_label": r"$201.8\,\mathrm{keV}$", "energy": 0.2018, "default": True},
            {"key": "lu176_307", "checkbox_label": "Lu-176 306.8 keV", "plot_label": r"$306.8\,\mathrm{keV}$", "energy": 0.3068, "default": True},
            {"key": "lu176_088_202", "checkbox_label": "88.3 + 201.8 keV", "plot_label": r"$88.3+201.8$", "energy": 0.0883 + 0.2018, "default": True},
            {"key": "lu176_088_307", "checkbox_label": "88.3 + 306.8 keV", "plot_label": r"$88.3+306.8$", "energy": 0.0883 + 0.3068, "default": False},
            {"key": "lu176_202_307", "checkbox_label": "201.8 + 306.8 keV", "plot_label": r"$201.8+306.8$", "energy": 0.2018 + 0.3068, "default": True},
            {"key": "lu176_all", "checkbox_label": "88.3 + 201.8 + 306.8 keV", "plot_label": r"$88.3+201.8+306.8$", "energy": 0.0883 + 0.2018 + 0.3068, "default": True},
            {"key": "beta_endpoint", "checkbox_label": "beta endpoint 593 keV", "plot_label": r"$\beta\ endpoint$", "energy": 0.593, "default": True},
            {"key": "annihilation_511", "checkbox_label": "511 keV", "plot_label": r"$511\,\mathrm{keV}$", "energy": 0.511, "default": False},
        ]

    def default_plot_lines(self):
        return [(item["energy"], item["plot_label"]) for item in self.items if item.get("default", True)]
