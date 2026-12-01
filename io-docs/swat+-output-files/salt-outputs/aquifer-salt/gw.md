---
description: "Salt mass in groundwater discharge (aquifer --> stream)"
---

# gw_so4 to gw_hco3

**Code reference:** `asaltb_d(iaq)%salt(isalt)%saltgw` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L37)).

**Printed header value:** `gw_so4`, `gw_ca`, `gw_mg`, `gw_na`, `gw_k`, `gw_cl`, `gw_co3`, `gw_hco3` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/salt_aquifer.f90#L43-L50)). The legend line reads `gw:           kg      salt mass in groundwater discharge        (aquifer --> stream)` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_salt.f90#L355)).

This is the first group of the row. It holds one value for each of the `cs_db%num_salts` salts, and the loop runs over all salts before the next group begins. Daily discharge mass is calculated from aquifer outflow volume and groundwater concentration, capped at available dissolved aquifer salt mass (`cs_aqu(iaq)%salt(m)`). Average-annual rows divide complete-month yearly sums by `time%nbyr`. [Groundwater discharge calculation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L194-L205), [Average-annual scaling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L166-L180)

**Type:** real (format `500e18.7`). **Unit:** kg for daily, monthly, and yearly output (`kg/yr` in the average-annual TXT legend).

See [daily aquifer calculations](../aquifer-salt.md#daily-aquifer-calculations) and [reporting differences](../aquifer-salt.md#reporting-differences).

[Back to the output table](../aquifer-salt.md).
