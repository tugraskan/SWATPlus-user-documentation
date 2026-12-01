---
description: "Name of the object or SWAT+ setup (basin outputs)"
---

# name

**Code reference:** `bsn%name` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_module.f90#L10)), `lsu_out(ilsu)%name` ([LSU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/lsu_output.f90#L81)), `ob(iob)%name` ([HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L73)).

Name of the reporting object: `bsn%name` in basin outputs (formatted as `a16` in `.txt`), `lsu_out(ilsu)%name` in LSU outputs (list-style `a` in `.txt`), and `ob(iob)%name` in HRU outputs (truncated to `a8` in `.txt` by `format 104`, full string in `.csv`). [Basin format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_output.f90#L257), [HRU format](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_output.f90#L327).

**Unit:** n/a (identifier).

[Back to the output table](README.md).
