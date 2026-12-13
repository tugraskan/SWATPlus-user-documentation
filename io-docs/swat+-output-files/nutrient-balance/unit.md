---
description: "ID of the object"
---

# unit

**Code reference:** `"        1"` / `"       1"` in `basin_output` ([daily write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L80), [monthly write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_output.f90#L120)), `ilsu` in `lsu_output` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/lsu_output.f90#L90)), `j` in `hru_output` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_output.f90#L73)).

Sequential object index within the reporting level: `1` for basin files (`basin_output` passes a 9-character `"        1"` on daily TXT rows and an 8-character `"       1"` on CSV and monthly/yearly/average-annual rows), `ilsu` (`1` to `db_mx%lsu_out`) for landscape-unit files, and `j` (`1` to `sp_ob%hru`) for HRU files.

**Unit:** n/a (identifier).

[Back to the output table](README.md).
