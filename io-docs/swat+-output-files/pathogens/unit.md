---
description: "Sequential HRU identifier"
---

# unit

**Code reference:** `j` (`ihru`) ([`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L16-L23); [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L35-L94)).

Sequential HRU index (`1` to `sp_ob%hru`) passed into [`hru_pathogen_output.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_pathogen_output.f90#L1). When multiple pathogens are configured (`cs_db%num_paths > 1`), each HRU prints one consecutive row per pathogen with identical `unit`, `gis_id`, and `name` values and no pathogen name or index column.

**Unit:** n/a (object identifier).

[Back to the output table](README.md).
