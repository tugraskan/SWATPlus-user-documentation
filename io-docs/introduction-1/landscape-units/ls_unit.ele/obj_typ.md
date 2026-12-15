---
description: Object type of the element
---

# obj\_typ

**Code reference:** `lsu_elem(i)%obtyp` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/calibration_data_module.f90#L222), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_read_elements.f90#L127)).

3-character object type code (`character(len=3)`, default `""`). SWAT+ dev (`5d5a7a53`) supports `"hru"` for a standard Hydrologic Response Unit and `"hlt"` for an HRU-LTE in [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_output.f90#L58-L71), [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_output.f90#L33-L49), and [`basin_sw_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_sw_init.f90#L39-L76), while carbon outputs, soil nutrient/carbon outputs, and HRU fraction updates check `"hru"` only ([`lsu_carbon_output.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/lsu_carbon_output.f90#L63), [`soil_nutcarb_write.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/soil_nutcarb_write.f90#L251), [`hru_fr_change.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_fr_change.f90#L95)).
