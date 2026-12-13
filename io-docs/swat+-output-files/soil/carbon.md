---
description: "Beginning carbon percentage; ending layer carbon mass"
---

# carbon

**Code reference:** beginning output writes `soil(j)%phys(ly)%cbn` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_module.f90#L39), [write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write_historical.f90#L85)); ending output writes `soil1(j)%tot(ly)%c` ([component declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/organic_mineral_mass_module.f90#L11), [write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write_historical.f90#L104)).

The beginning report writes the layer carbon percentage (`soil(j)%phys(ly)%cbn`; note that its source declaration comment erroneously reads `mm/hr`) before the `0.001%` minimum applied during pool initialization ([`soil_nutcarb_init`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_init.f90#L46-L48)). The ending report writes the stored total layer organic carbon mass per hectare (`soil1(j)%tot(ly)%c`), updated from structural litter, metabolic litter, slow humus, passive humus, and microbial biomass ([`cbn_zhang2`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cbn_zhang2.f90#L1021), [`nut_orgnc2`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/nut_orgnc2.f90#L146-L178)). Both TXT and CSV retain the same `carbon` heading despite the unit change; reconstructing the initialized stock requires the bulk density and unrounded layer thickness used by the model. [Carbon initialization and reporting](README.md#why-the-carbon-values-differ)

**Unit:** percent (`%`) in `hru_begsim_soil_prop`; `kg C/ha` in `hru_endsim_soil_prop`. The files print no units row.

[Back to the output table](README.md).
