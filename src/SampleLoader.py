from __future__ import annotations

from pathlib import Path

import awkward as ak
from tqdm.auto import tqdm
import uproot

from AwkwardArrayTools import AwkwardArrayTools
from LysoCompareConfig import LysoCompareConfig


class SampleLoader:
    """Load generated ROOT samples into arrays shaped for the comparison plots."""

    def __init__(
        self,
        config: LysoCompareConfig,
        arrays: AwkwardArrayTools,
    ):
        self.config = config
        self.arrays = arrays

    def is_probably_root_file(self, path: Path) -> bool:
        try:
            with Path(path).open("rb") as handle:
                return handle.read(4) == b"root"
        except OSError:
            return False

    def load_sample(self, path: Path, name: str | None = None, chunk_size: int | None = None, *, include_truth: bool = True):
        chunk_size = chunk_size or self.config.load_chunk_size
        ntuple = uproot.open(path)["sim"]
        total_entries = int(ntuple.num_entries)
        chunks = []
        filters = self.config.uproot_filters if include_truth else ["calo.*"]
        desc = f"Loading {name or Path(path).stem}"

        with tqdm(total=total_entries, desc=desc, unit="event", leave=False) as progress:
            for start in range(0, total_entries, chunk_size):
                stop = min(start + chunk_size, total_entries)
                chunks.append(
                    ntuple.arrays(
                        filter_name=filters,
                        entry_start=start,
                        entry_stop=stop,
                        library="ak",
                    )
                )
                progress.update(stop - start)

        arrays = ak.concatenate(chunks) if chunks else ntuple.arrays(filter_name=filters, entry_stop=0, library="ak")
        calo = arrays["calo"]

        result = {
            "entries": total_entries,
            "calo_id_events": calo["caloID"],
            "calo_pdg_events": calo["pdgid"],
            "calo_trackid_events": calo["trackid"],
            "calo_edep_events": calo["Edep"],
            "calo_eion_events": calo["Eion"],
            "calo_time_events": calo["time"],
            "calo_id": self.arrays.flat_numpy(calo["caloID"], int),
            "calo_pdg": self.arrays.flat_numpy(calo["pdgid"], int),
            "calo_edep": self.arrays.flat_numpy(calo["Edep"], float),
            "calo_time": self.arrays.flat_numpy(calo["time"], float),
            "calo_hits_per_event": ak.to_numpy(ak.num(calo["caloID"], axis=1)).astype(float),
            "calo_energy_per_event": ak.to_numpy(ak.sum(calo["Edep"], axis=1)).astype(float),
            "calo_crystals_per_event": self.arrays.per_event_unique_count(calo["caloID"]),
            "calo_crystal_edep": self.arrays.per_event_crystal_edep(calo["caloID"], calo["Edep"]),
        }

        if include_truth:
            init = arrays["init"]
            decay = arrays["decay"]
            result.update(
                {
                    "init_pdg": self.arrays.flat_numpy(init["pdgid"], int),
                    "init_time": self.arrays.flat_numpy(init["time"], float),
                    "init_x": self.arrays.flat_numpy(init["vtx_x"], float),
                    "init_y": self.arrays.flat_numpy(init["vtx_y"], float),
                    "init_z": self.arrays.flat_numpy(init["vtx_z"], float),
                    "decay_mother_pdg": self.arrays.flat_numpy(decay["motherPDGID"], int),
                    "decay_daughter_pdg": self.arrays.flat_numpy(decay["daughterPDGID"], int),
                }
            )
        return result

    def load_samples(self, samples=None, *, include_truth: bool = True, chunk_size: int | None = None):
        samples = self.config.samples if samples is None else samples
        data = {}
        for name, path in tqdm(samples.items(), desc="Loading ROOT files", unit="file"):
            if not path.exists():
                print(f"Skipping missing sample: {name} ({path})")
                continue
            if not self.is_probably_root_file(path):
                print(f"Skipping unreadable/non-ROOT sample: {name} ({path})")
                continue
            try:
                data[name] = self.load_sample(path, name=name, chunk_size=chunk_size, include_truth=include_truth)
            except Exception as exc:
                print(f"Skipping sample {name}: {type(exc).__name__}: {exc}")
        return data
