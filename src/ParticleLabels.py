from __future__ import annotations


class ParticleLabels:
    """Render Geant4/PDG particle identifiers for plots and widgets."""

    def __init__(self):
        self.mathtext = {
            11: r"$e^-$",
            -11: r"$e^+$",
            12: r"$\nu_e$",
            -12: r"$\bar{\nu}_e$",
            22: r"$\gamma$",
            1221: r"PDG 1221",
            2112: r"$n$",
            2212: r"$p$",
            1000020040: r"$\alpha$",
            1000080160: r"$^{16}\mathrm{O}$ ion",
            1000711750: r"$^{175}\mathrm{Lu}$ ion",
            1000711760: r"$^{176}\mathrm{Lu}$ ion",
            1000721760: r"$^{176}\mathrm{Hf}$ ion",
            1000721769: r"$^{176}\mathrm{Hf}^{*}$ ion",
        }
        self.plain = {
            11: "e-",
            -11: "e+",
            12: "nu_e",
            -12: "anti-nu_e",
            22: "gamma",
            1221: "PDG 1221",
            2112: "neutron",
            2212: "proton",
            1000020040: "alpha",
            1000080160: "O-16 ion",
            1000711750: "Lu-175 ion",
            1000711760: "Lu-176 ion",
            1000721760: "Hf-176 ion",
            1000721769: "Hf-176* ion",
        }

    def plot_label(self, label) -> str:
        pdg = int(label)
        return self.mathtext.get(pdg, f"unknown ({pdg})")

    def widget_label(self, label) -> str:
        pdg = int(label)
        return self.plain.get(pdg, f"unknown ({pdg})")
