---
description: "Calendar year"
---

# yr

**Code reference:** `time%yrc` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ru_cs_output.f90#L48)).

**Printed header value:** `yr` ([header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L509)).

The header record stores the name right-aligned in a 6-character field. The value is the current calendar year of the simulation clock, which starts at `time%yrc_start`. [Clock start](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L88)

**Type:** integer (format `4i6`). **Unit:** n/a.

[Back to the output table](../routing-unit.md).
