from __future__ import annotations

import numpy as np
import pandas as pd
import ROOT


class GeometryLoader:
    """Read calorimeter crystal positions from the ROOT GeoHeader."""

    def load_crystal_positions(self, path):
        f = ROOT.TFile.Open(str(path))
        geo = f.Get("GeoHeader")
        rows = []
        for item in geo.GetTranslationMap():
            vid = int(item.first)
            if str(geo.GetSensDetName(vid)) != "CALORIMETER":
                continue
            centre = geo.GetCentre(vid)
            x, y, z = float(centre.X()), float(centre.Y()), float(centre.Z())
            rows.append(
                {
                    "calo_id": vid,
                    "x": x,
                    "y": y,
                    "z": z,
                    "r": float(np.hypot(x, y)),
                    "phi": float(np.arctan2(y, x)),
                    "name": str(geo.GetVolumeName(vid)),
                }
            )
        f.Close()
        return pd.DataFrame(rows)
