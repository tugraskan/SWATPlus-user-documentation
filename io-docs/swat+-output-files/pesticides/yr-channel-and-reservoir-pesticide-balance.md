---
description: "Calendar year on the reporting date in channel and reservoir pesticide files."
---

# yr

**Code reference:** `time%yrc` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_module.f90#L21); [channel writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cha_pesticide_output.f90#L36-L40)).

Four-digit calendar year of the reporting date (`i6` in TXT, unpadded integer in CSV).

**Unit:** none (year).

Warm-up years (`time%yrs <= pco%nyskip`) are skipped before accumulation and output ([`command.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/command.f90#L443)). Monthly and yearly rows report the year of the completed period; average-annual rows report the final simulation year (`time%end_sim == 1`).

[Back to schema](channel-reservoir-pesticide-balance.md).
