---
description: "Simulated pesticide name in channel and reservoir pesticide files."
---

# pesticide

**Code reference:** `cs_db%pests(ipest)` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/constituent_mass_module.f90#L15); [channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cha_pesticide_output.f90#L29-L40); [reservoir writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pesticide_output.f90#L26-L37)).

16-character pesticide name from `constituents.cs`. Each channel, reservoir, or basin summary emits one row per simulated pesticide (`ipest = 1..cs_db%num_pests`) at every reporting step ([basin channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/basin_ch_pest_output.f90#L26-L42)).

**Unit:** none (constituent name).

Written identically in daily, monthly, yearly, and average-annual TXT and CSV outputs.

[Back to schema](channel-reservoir-pesticide-balance.md).
