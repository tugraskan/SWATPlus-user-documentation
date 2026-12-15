---
description: "Mass removed (-) or added (+) via diversion"
---

# seo4_div, seo3_div, born_div

**Code reference:** `rescs_d(j)%cs(ics)%div` ([writer](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_output.f90#L53)).

**Printed header value:** `seo4_div`, `seo3_div`, `born_div` ([header names](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/res_cs_module.f90#L88-L90)). The legend line reads `div:         kg       mass removed (-) or added (+) via diversion` ([legend](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/header_const.f90#L615)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. No active routine in this source revision assigns `rescs_d%div`, so this group remains `0.` on the active execution path. [Daily reset](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cs_balance.f90#L652)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
