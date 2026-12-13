---
description: Plant uptake compensation factor
---

# epco

**Code reference:** `hyd_db(ithyd)%epco` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hydrology_data_module.f90#L12)).

Dimensionless plant water uptake compensation factor. [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/plant_init.f90#L365-L370) copies the HRU value to each crop. A larger value lets deeper layers make up more of the uptake that upper layers could not supply. For each soil layer, [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/pl_waterup.f90#L138-L150) computes (SWAT2012 method):

$$U = (U_{\mathrm{cum}} - U_{\mathrm{prev}}) + c\,(U_{\mathrm{prev}} - W_{\mathrm{prev}})$$

where $U$ is the layer potential water uptake (mm), $U_{\mathrm{cum}}$ is the cumulative potential uptake to the bottom of the current layer (mm), $U_{\mathrm{prev}}$ is the cumulative potential uptake to the bottom of the layer above (mm), $W_{\mathrm{prev}}$ is the uptake actually taken from the layers above (mm), and $c$ is `epco` (dimensionless). $U$ is then multiplied by $\exp\left(5\,(4\,\theta / \theta_{\mathrm{fc}} - 1)\right)$ when the layer's available water $\theta$ is below 25% of its available water at field capacity $\theta_{\mathrm{fc}}$, and soil water limits the result. SWAT+ dev before `dc5e2f7` (including `aa4179fe`) used $U = U_{\mathrm{cum}} - U_{\mathrm{prev}}(1 - c)$, set $c = 1$ for the second layer, and had no low-water reduction.
