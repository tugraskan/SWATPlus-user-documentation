---
description: "Simulated pesticide name in HRU and landscape pesticide files."
---

# pesticide

**Code reference:** `cs_db%pests(ipest)` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L15); [HRU writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_pesticide_output.f90#L28-L39)).

16-character pesticide name configured in `constituents.cs`. Each HRU (or basin landscape sum) prints one row per simulated pesticide (`ipest = 1..cs_db%num_pests`) at every active reporting step.

**Unit:** none (constituent name).

Applies identically to daily, monthly, yearly, and average-annual TXT and CSV outputs in `hru_pest_*` and `basin_ls_pest_*` ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_ls_pest_output.f90#L27,L41-L45)).

[Back to schema](hru-landscape-pesticide-balance.md).
