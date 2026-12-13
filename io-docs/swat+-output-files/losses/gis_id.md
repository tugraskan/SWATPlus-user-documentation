---
description: GIS object identifier in SWAT+ landscape losses output files.
---

# gis_id

**Code reference:** [`hru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L81), [`hru_lte_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_output.f90#L37), [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L45), [`basin_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L86)

GIS object identifier assigned to the reporting unit:

* **HRU (`hru_ls_*`) and HRU-LTE (`hru-lte_ls_*`):** `ob(iob)%gis_id` for the HRU or HRU-LTE spatial object ([`hru_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L81), [`hru_lte_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_lte_output.f90#L37)).
* **Landscape unit (`lsunit_ls_*`):** `ob(iob)%gis_id` with `iob = sp_ob1%ru + ilsu - 1`, assuming the LSU output list aligns sequentially with routing-unit objects ([`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L45), [`lsu_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L97)).
* **Basin (`basin_ls_*`):** Hardcoded string `"       1"` in all time-step files ([`basin_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L86)).
