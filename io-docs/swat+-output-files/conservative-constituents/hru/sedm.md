---
description: "Mass in sediment runoff (soil --> stream)"
---

# sedm_seo4, sedm_seo3, sedm_born

**Code reference:** `hcsb_d(j)%cs(ics)%sedm` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_cs_output.f90#L52)).

**Printed header value:** `sedm_seo4`, `sedm_seo3`, `sedm_born` ([header names](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cs_module.f90#L196-L198)). The legend line reads `sedm:         kg/ha   mass in sediment runoff              (soil --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/header_const.f90#L200)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. `sim_initday` resets `sedmcs` to `0.` each day, `hru_control` copies `sedmcs` into `hcsb_d`, and no routine in this source revision assigns `sedmcs`, so this group remains `0.` on the active execution path. [Daily init](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/sim_initday.f90#L101), [HRU copy](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/hru_control.f90#L821)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg/ha (`kg/ha/yr` in `_aa.txt`).

[Back to the output table](../hru.md).
