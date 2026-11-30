---
description: Soil loss estimated by the Universal Soil Loss Equation (t/ha).
---

# usle

**Code reference:** [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_ysed.f90#L51-L81), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L883), [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L462)

Potential soil loss estimated with the Universal Soil Loss Equation (USLE) for comparison against MUSLE sediment yield (`sedyld`).

**Unit:** `t/ha` (the shared units header prints `tons`, [`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L462)).

In full HRUs without a wetland (`ires == 0`), [`surface.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/surface.f90#L76-L79) calls [`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_cfactor.f90#L55-L80) and [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_ysed.f90#L51-L81) only when both daily surface runoff (`surfq`) and peak runoff rate (`qp_cms`) exceed `1.e-6`:

$$
\text{usle} = \frac{1.292 \cdot EI \cdot C_{\text{usle}} \cdot M_{\text{usle}}}{11.8}
$$

where $EI$ is the storm rainfall erosivity index `usle_ei` ([`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_eiusle.f90#L53-L60)), $C_{\text{usle}}$ is the daily residue and biomass cover factor `usle_cfac(j)` ([`ero_cfactor.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/ero_cfactor.f90#L71-L80)), and $M_{\text{usle}}$ is `hru(j)%lumv%usle_mult` (combining $K$, $LS$, $P$, and coarse-fragment factors). [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_control.f90#L883) copies `usle` directly to `hls_d(j)%usle`.

In HRU-LTE, [`hru_lte_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_lte_control.f90#L399) sets `hltls_d(isd)%usle = 0.`. Landscape unit and basin writers aggregate `hls_d` by area fraction (`ru_frac` and `bsn_frac`). Monthly and yearly files report sums, and average-annual files divide accumulated totals by `time%yrs_prt` ([`output_landscape_module.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/output_landscape_module.f90#L1002-L1303)).
