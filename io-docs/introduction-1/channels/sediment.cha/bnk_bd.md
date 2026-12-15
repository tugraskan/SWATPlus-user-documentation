---
description: "Bulk density of the channel bank sediment"
---

# bnk_bd

**Code reference:** `ch_sed(ich)%bnk_bd` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/channel_data_module.f90#L96)).

Bulk density of the channel bank sediment (`g/cm3`, typical range `1.1–1.9`). Values `<= 1.0e-6` are replaced with `1.40` in [`ch_read_sed.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_read_sed.f90#L86).
