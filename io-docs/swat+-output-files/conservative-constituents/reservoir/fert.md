---
description: "Mass added to reservoir via fertilizer"
---

# seo4_fert, seo3_fert, born_fert

**Code reference:** `rescs_d(j)%cs(ics)%fert` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L51)).

**Printed header value:** `seo4_fert`, `seo3_fert`, `born_fert` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L82-L84)). The legend line reads `fert:        kg       mass added to reservoir via fertilizer` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L613)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. It is written between the `prod` and `irr` groups. No active routine in this source revision assigns `rescs_d%fert`, so this group remains `0.` on the active execution path. [Daily reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_balance.f90#L650)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
