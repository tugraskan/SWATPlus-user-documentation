---
description: "Date as year × 1000 + day of year"
---

# value

**Code reference:** `combined_yrday` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L189), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L619-L621)).

Date of a `head_output_time` record, written as year × 1000 + day of year (for example 2010152). SWAT+ splits it into year and day ([`gwflow_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_read.f90#L619-L621)). When the simulation reaches the first listed date it moves on to the next one, but writes nothing ([`gwflow_simulate.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/gwflow_simulate.f90#L375-L380)). *(Note: In SWAT+ main (6f515368) and dev (5d5a7a53), this column is parsed into memory but is not used in simulation calculations).*
