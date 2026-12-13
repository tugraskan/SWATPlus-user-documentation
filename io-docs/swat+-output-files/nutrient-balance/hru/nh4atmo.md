---
description: "Ammonia added to the soil from atmospheric deposition"
---

# nh4atmo

**Code reference:** `hnb_d(j)%nh4atmo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L98), [writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L73)).

**Printed header value:** `nh4atmo` ([header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L382)).

This is the 15th of the 19 values of the nutrient-balance record. `nut_nrain` computes wet (`0.01 * conc * precip`) plus dry (`dry / const` in `mo` mode or `dry / 365.` in `yr` and `aa` modes) atmospheric ammonium added to the top soil layer. Notice that the `aa` timestep branch sits outside the `ist` array-bounds guard (`ist > 0 .and. ist <= atmodep_cont%num`). [Deposition calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/nut_nrain.f90#L46-L66).

**Type:** real (declared `real`, format `f17.3`). **Unit:** kg N/ha (`_day`, `_mon`, `_yr`); kg N/ha/year (`_aa`, units line prints `kgha`).

[Back to the output table](../hru.md).
