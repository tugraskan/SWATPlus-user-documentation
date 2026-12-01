---
description: "Salt concentration in groundwater"
---

# conc_so4 to conc_hco3

**Code reference:** `asaltb_d(iaq)%salt(isalt)%conc` ([writer](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L43)).

**Printed header value:** `conc_so4`, `conc_ca`, `conc_mg`, `conc_na`, `conc_k`, `conc_cl`, `conc_co3`, `conc_hco3` ([header names](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/salt_aquifer.f90#L91-L98)). The daily legend line reads `conc:         g/m3    salt concentration in groundwater` ([legend](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_salt.f90#L361)).

This is the seventh group of the row. It holds one value for each of the `cs_db%num_salts` salts, computed at the end of the day from remaining salt mass and groundwater volume:

$$
C_m = \frac{1000 \, M_m}{V_{\text{gw}}} \quad (V_{\text{gw}} > 0)
$$

where $C_m$ is `conc` for salt $m$ (`g/m3`), $M_m$ is remaining stored salt mass (`kg`), and $V_{\text{gw}}$ is groundwater volume (`m3`). Monthly and yearly rows divide daily sums by calendar month length and `time%day_end_yr`, respectively. In average-annual (`_aa`) rows, `asaltb_a` accumulates daily sums before yearly division and divides only by `time%nbyr`, so `conc_*` reports daily sums per configured year (~365 times larger than average-annual daily mean concentration). CSV preambles list `conc = mg/L` (numerically equal to `g/m3`). [End-of-day concentration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_1d_control.f90#L216-L222), [Average-annual scaling](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/aqu_salt_output.f90#L120-L180)

**Type:** real (format `500e18.7`). **Unit:** g/m3.

See [reporting differences](../aquifer-salt.md#reporting-differences).

[Back to the output table](../aquifer-salt.md).
