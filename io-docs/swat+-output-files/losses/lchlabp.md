---
description: Soluble labile phosphorus leached below the bottom soil layer (kg P/ha).
---

# lchlabp

**Code reference:** [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L59-L91), [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L161)

Soluble labile phosphorus leached past the bottom layer of the soil profile during the reporting period.

**Unit:** `kg/ha` (`kg P/ha`).

In full HRUs, [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/nut_solp.f90#L59-L91) resets `hls_d(j)%lchlabp = 0.`, routes labile phosphorus percolation downward layer by layer, and assigns the bottom-layer leaching loss (`ly == soil(j)%nly`) directly to `hls_d(j)%lchlabp`:

$$
\text{lchlabp} = \min\!\left(0.001 \cdot \text{P}_{\text{lab},n} \cdot \left(1 - \exp\!\left(\frac{-\text{prk}_n}{0.01 \cdot \text{st}_n + 0.1 \cdot \text{pperco} \cdot \text{bd}_n}\right)\right),\ \text{P}_{\text{lab},n}\right)
$$

where $\text{P}_{\text{lab},n}$, $\text{prk}_{n}$, $\text{st}_{n}$, and $\text{bd}_{n}$ are the labile P (`kg P/ha`), percolation (`mm`), saturated water content (`mm`), and bulk density (`t/m^3`) of the bottom soil layer $n$, and $\text{pperco}$ is `hru(j)%nut%pperco`. If the septic layer index `i_sep(j)` equals the bottom layer, the loop skips leaching for that layer and `lchlabp` remains `0.`. [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L877-L885) does not overwrite `hls_d(j)%lchlabp`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L393-L401) leaves `hltls_d(isd)%lchlabp` at its `0.` default ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L161)). Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
