from __future__ import annotations

import awkward as ak
import numpy as np


class AwkwardArrayTools:
    """Small awkward-array conversions used by loaders and plots."""

    def flat_numpy(self, array, dtype=None):
        out = ak.to_numpy(ak.flatten(array, axis=None))
        return out.astype(dtype) if dtype is not None else out

    def per_event_unique_count(self, ids_by_event):
        return np.asarray([len(set(int(v) for v in ids)) for ids in ak.to_list(ids_by_event)], dtype=float)

    def per_event_crystal_edep(self, ids_by_event, edep_by_event):
        out = []
        for ids, edeps in zip(ak.to_list(ids_by_event), ak.to_list(edep_by_event)):
            sums = {}
            for calo_id, edep in zip(ids, edeps):
                sums[int(calo_id)] = sums.get(int(calo_id), 0.0) + float(edep)
            out.extend(sums.values())
        return np.asarray(out, dtype=float)

    def selected_mask(self, pdg_array, selected_pdgs):
        selected_pdgs = tuple(int(p) for p in selected_pdgs)
        if not selected_pdgs:
            return ak.zeros_like(pdg_array, dtype=bool)
        mask = ak.zeros_like(pdg_array, dtype=bool)
        for pdg in selected_pdgs:
            mask = mask | (pdg_array == pdg)
        return mask
