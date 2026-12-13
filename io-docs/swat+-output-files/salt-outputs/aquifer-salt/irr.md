---
description: "Salt mass in groundwater irrigation (aquifer --> soil)"
---

# irr_so4 to irr_hco3

**Code reference:** `asaltb_d(iaq)%salt(isalt)%irr` ([writer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L40)).

**Printed header value:** `irr_so4`, `irr_ca`, `irr_mg`, `irr_na`, `irr_k`, `irr_cl`, `irr_co3`, `irr_hco3` ([header names](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_aquifer.f90#L67-L74)). The legend line reads `irr:          kg      salt mass in groundwater irrigation       (aquifer --> soil)` ([legend](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L358)).

This is the fourth group of the row. It holds one value for each of the `cs_db%num_salts` salts. On this revision, `irr_*` remains zero because the `salt_irrig` call in water allocation is commented out and `gwflow_pump_allo` is never called. [Commented irrigation call](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_pou_deliv.f90#L69-L72)

**Type:** real (format `500e18.7`). **Unit:** kg for daily, monthly, and yearly output (`kg/yr` in the average-annual TXT legend).

See [daily aquifer calculations](../aquifer-salt.md#daily-aquifer-calculations) and [reporting differences](../aquifer-salt.md#reporting-differences).

[Back to the output table](../aquifer-salt.md).
