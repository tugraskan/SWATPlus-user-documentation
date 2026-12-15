---
description: "Simulated pesticide name in channel and reservoir pesticide files."
---

# pesticide

**Code reference:** `cs_db%pests(ipest)` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L15); [channel writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cha_pesticide_output.f90#L29-L40); [reservoir writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_pesticide_output.f90#L26-L37)).

16-character pesticide name from `constituents.cs`. Each channel, reservoir, or basin summary emits one row per simulated pesticide (`ipest = 1..cs_db%num_pests`) at every reporting step ([basin channel writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/basin_ch_pest_output.f90#L26-L42)).

**Unit:** none (constituent name).

Written identically in daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](channel-reservoir-pesticide-balance.md).
