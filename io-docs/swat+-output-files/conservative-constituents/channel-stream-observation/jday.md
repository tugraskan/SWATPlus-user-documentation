---
description: "Julian day of the year for the daily observation"
---

# jday

**Code reference:** `time%day` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_str_output.f90#L63)).

**Printed header value:** None — no column-name header row is printed in `cs_streamobs_output` ([data write](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_str_output.f90#L63), [file open](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cs_cha_read.f90#L74-L85)).

The second column of each daily data row holds the day of the year (`time%day`) ([day derivation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/time_control.f90#L163-L165)). Note that `cs_streamobs_output` is unreachable in this source revision because `cs_obs_file` remains `0`.

**Type:** integer (format `i8`). **Unit:** none.

[Back to the output table](../channel-stream-observation.md).
