---
description: "Mass removed from reservoir for irrigation"
---

# seo4_irrg, seo3_irrg, born_irrg

**Code reference:** `rescs_d(j)%cs(ics)%irrig` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_output.f90#L52)).

**Printed header value:** `seo4_irrg`, `seo3_irrg`, `born_irrg` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs_module.f90#L85-L87)). The legend line reads `irr:         kg       mass removed from reservoir for irrigation` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L614)).

This group holds one value for each constituent slot, `ics = 1` to `cs_db%num_cs`, in the order `seo4`, `seo3`, `boron`. `res_cs` resets `irrig` to `0.` on entry, and the only producer (`cs_irrig`) has its call in `wallo_pou_deliv` commented out, so this group remains `0.` on the active execution path. [Entry reset](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/res_cs.f90#L50), [disabled irrigation call](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/wallo_pou_deliv.f90#L75-L78), [cs_irrig reservoir branch](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/cs_irrig.f90#L63-L77)

**Type:** real (`500e15.4` in `.txt`; `G0.6` in `.csv`). **Unit:** kg (`kg/yr` in `_aa.txt`).

[Back to the output table](../reservoir.md).
