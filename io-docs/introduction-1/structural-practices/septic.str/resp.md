---
description: Respiration rate coefficient
---

# resp

**Code reference:** `sep(isep)%rsp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/septic_data_module.f90#L41)).

Daily bacterial respiration rate coefficient in the biozone (dimensionless; [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sep_biozone.f90#L208)):

$$R_{\text{resp}} = c_T \cdot k_r \cdot B$$

where $R_{\text{resp}}$ is daily biomass respiration loss (kg/ha), $k_r$ is `resp` (dimensionless), $B$ is live biomass (kg/ha), and $c_T$ is the temperature factor (`1.0` in SWAT+ dev (`5d5a7a53`)).
