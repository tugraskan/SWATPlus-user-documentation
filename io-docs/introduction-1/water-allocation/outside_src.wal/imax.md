---
description: "Number of records"
---

# imax

**Code reference:** `imax / db_mx%out_src` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_osrc_read.f90#L18), [read](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_osrc_read.f90#L37,L39)).

Number of outside water source records in `outside_src.wal` (stored in `db_mx%out_src`). Allocates `osrc` in [`water_osrc_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/water_osrc_read.f90#L42) and bounds the daily outside-source loop in [`wallo_start_day.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/wallo_start_day.f90#L51).
