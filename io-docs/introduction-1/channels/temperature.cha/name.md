---
description: "Record name"
---

# name

**Code reference:** `w_temp(ich_temp)%name` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L170)).

Record name (`character(len=13)`), read into `w_temp(1:)` by [`ch_read_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_temp.f90#L54). Because [`ch_temp.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_temp.f90#L191-L202) reads only `w_temp(0)`, no channel lookup uses `name`.
