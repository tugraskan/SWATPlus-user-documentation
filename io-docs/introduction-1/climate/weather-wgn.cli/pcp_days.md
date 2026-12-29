---
description: Average number of days of precipitation in month
---

# pcp\_days

**Code reference:** `wgn(iwgn)%pcpd(mo)` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_module.f90#L38)).

This parameter is calculated as

$$
d_{wet,i}=\frac{days_{wet,i}}{yrs}
$$

where $d_{wet,i}$ is the average number of days of precipitation in month $i$, $days_{wet,i}$ is the number of wet days in month $i$ during the entire period of record, and $yrs$ is the number of years of record.

SWAT+ uses this value only when the transition probabilities are unusable, that is, when [wet_wet](wet_wet.md) is not greater than [wet_dry](wet_dry.md), or `wet_dry` is zero or less. It then raises the count to at least 0.1 and estimates the probabilities from it. When the probabilities are valid, the value entered here is ignored and replaced by a count calculated from them:

$$
d_{wet} = D\,\frac{p_{wd}}{1 - p_{ww} + p_{wd}}
$$

where $D$ is the number of days in the month, $p_{wd}$ is `wet_dry`, and $p_{ww}$ is `wet_wet`. See [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L178-L194).
