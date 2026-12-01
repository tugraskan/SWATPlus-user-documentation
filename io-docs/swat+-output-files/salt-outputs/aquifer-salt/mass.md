---
description: "Salt mass stored in aquifer"
---

# mass_so4 to mass_hco3

**Code reference:** `asaltb_d(iaq)%salt(isalt)%mass` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L42)).

**Printed header value:** `mass_so4`, `mass_ca`, `mass_mg`, `mass_na`, `mass_k`, `mass_cl`, `mass_co3`, `mass_hco3` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/salt_aquifer.f90#L83-L90)). The daily legend line reads `mass:         kg      salt mass stored in aquifer` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_salt.f90#L360)).

This is the sixth group of the row. It holds one value for each of the `cs_db%num_salts` salts, recording end-of-day dissolved salt mass `cs_aqu(iaq)%salt(m)` after mineral equilibrium, recharge additions, groundwater discharge, and deep seepage. Monthly and yearly rows divide daily sums by calendar month length and `time%day_end_yr`, respectively. In average-annual (`_aa`) rows, `asaltb_a` accumulates daily sums before yearly division and divides only by `time%nbyr`, so `mass_*` reports daily sums per configured year (~365 times larger than average-annual daily mean storage) despite the `kg` label. [End-of-day mass update](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L221), [Average-annual scaling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L120-L180)

**Type:** real (format `500e18.7`). **Unit:** kg.

See [reporting differences](../aquifer-salt.md#reporting-differences).

[Back to the output table](../aquifer-salt.md).
