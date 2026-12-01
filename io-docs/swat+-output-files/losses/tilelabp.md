---
description: Soluble labile phosphorus exported in tile drainage flow (kg P/ha).
---

# tilelabp

**Code reference:** [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L60-L99), [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L162)

Soluble labile phosphorus lost from the tile-drained soil layer (`ly == hru(j)%lumv%ldrain`) into subsurface tile drainage during the reporting period.

**Unit:** `kg/ha` (`kg P/ha`).

In full HRUs, [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L60-L99) resets `hls_d(j)%tilelabp = 0.` and, for the drain layer `d` (`ly == ldrain`), calculates tile labile P loss directly into `hls_d(j)%tilelabp`:

$$
\text{tilelabp} = \min\!\left(0.001 \cdot \text{P}_{\text{lab},d} \cdot \left(1 - \exp\!\left(\frac{-\text{qtile}}{0.01 \cdot \text{st}_d + 0.1 \cdot \text{pperco} \cdot \text{bd}_d}\right)\right),\ \text{P}_{\text{lab},d}\right)
$$

where $\text{P}_{\text{lab},d}$, $\text{st}_{d}$, and $\text{bd}_{d}$ are the post-percolation labile P (`kg P/ha`), saturated water content (`mm`), and bulk density (`t/m^3`) of the drain layer $d$, $\text{qtile}$ is daily tile flow (`mm`), and $\text{pperco}$ is `hru(j)%nut%pperco`. If the septic layer index `i_sep(j)` equals `ldrain`, the layer is skipped and `tilelabp` remains `0.`. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877-L885) does not overwrite `hls_d(j)%tilelabp`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L393-L401) leaves `hltls_d(isd)%tilelabp` at its `0.` default ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L162)). Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
