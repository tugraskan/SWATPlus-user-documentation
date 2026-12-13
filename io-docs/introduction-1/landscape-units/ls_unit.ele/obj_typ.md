---
description: Object type of the element
---

# obj\_typ

**Code reference:** `lsu_elem(i)%obtyp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/calibration_data_module.f90#L222), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_read_elements.f90#L127)).

3-character object type code (`character(len=3)`, default `""`). SWAT+ dev (`9ad57fee`) supports `"hru"` for a standard Hydrologic Response Unit and `"hlt"` for an HRU-LTE in [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L48-L59), [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L33-L49), and [`basin_sw_init.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_sw_init.f90#L39-L76), while carbon outputs, soil nutrient/carbon outputs, and HRU fraction updates check `"hru"` only ([`lsu_carbon_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_carbon_output.f90#L54), [`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/soil_nutcarb_write.f90#L251), [`hru_fr_change.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_fr_change.f90#L95)).
