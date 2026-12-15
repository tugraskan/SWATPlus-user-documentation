---
description: "Simulated pesticide name in aquifer pesticide files."
---

# pesticide

**Code reference:** `cs_db%pests(ipest)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L15); [aquifer writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_pesticide_output.f90#L27-L38)).

16-character pesticide name from `constituents.cs`. Each aquifer (or basin aquifer sum) prints one row per simulated pesticide (`ipest = 1..cs_db%num_pests`) at every active reporting step ([basin writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_aqu_pest_output.f90#L27-L45)).

**Unit:** none (constituent name).

Written identically across daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](aquifer-pesticide-balance.md).
