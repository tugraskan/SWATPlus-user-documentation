---
description: "Snowmelt depth"
---

# snomlt

**Code reference:** `bwb_d%snomlt` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/output_landscape_module.f90#L8)).

Full HRUs use a seasonal melt factor, temperatures, and a snow-cover adjustment. HRU-LTE uses 4.57 times the nonnegative daily mean air temperature. Both cap the melt depth at available snow water. [Calculation and reporting details](README.md#snow-irrigation-and-drainage)

**Unit:** mm.

[Back to the output table](README.md).
