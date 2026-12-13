---
description: "Calendar month on the reporting date in channel and reservoir pesticide files."
---

# mon

**Code reference:** `time%mo` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_module.f90#L19); [channel writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cha_pesticide_output.f90#L36-L40)).

Calendar month (`1–12`) on the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (calendar month).

In all individual and basin channel/reservoir pesticide files, monthly summaries print only when `time%end_mo == 1`, yearly rows when `time%end_yr == 1`, and average-annual rows on the final simulation day `time%end_sim == 1` ([channel periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cha_pesticide_output.f90#L48-L97); [reservoir periods](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/res_pesticide_output.f90#L45-L94)).

[Back to schema](channel-reservoir-pesticide-balance.md).
