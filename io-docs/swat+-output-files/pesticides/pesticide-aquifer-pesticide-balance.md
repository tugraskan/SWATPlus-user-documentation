---
description: "Simulated pesticide name in aquifer pesticide files."
---

# pesticide

**Code reference:** `cs_db%pests(ipest)` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/constituent_mass_module.f90#L15); [aquifer writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_pesticide_output.f90#L27-L38)).

16-character pesticide name from `constituents.cs`. Each aquifer (or basin aquifer sum) prints one row per simulated pesticide (`ipest = 1..cs_db%num_pests`) at every active reporting step ([basin writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/basin_aqu_pest_output.f90#L27-L45)).

**Unit:** none (constituent name).

Written identically across daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](aquifer-pesticide-balance.md).
