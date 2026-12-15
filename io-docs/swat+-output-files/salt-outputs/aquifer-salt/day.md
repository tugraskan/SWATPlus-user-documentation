---
description: "Day of the month"
---

# day

**Code reference:** `time%day_mo` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/aqu_salt_output.f90#L36)).

**Printed header value:** `day` ([header](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/salt_aquifer.f90#L39)).

The header record stores the name right-aligned in a 6-character field. The day of the month is derived from `time%day` by the time routine. [Day-of-month derivation](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/time_control.f90#L163-L165)

**Type:** integer (format `4i6`). **Unit:** n/a.

[Back to the output table](../aquifer-salt.md).
