---
description: Nitrogen fixation coefficient
---

# nfix\_co

**Code reference:** `pldb(ic)%nfix_co` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L36)).

Any value above `1.e-6` turns nitrogen fixation on for the plant ([`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L91-L93)) and removes its nitrogen stress ([`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L104-L105)). The default is `0`; the SWAT+ plant database uses `0.5` for legumes and `0` for non-legumes.

When soil nitrate uptake does not meet demand, the coefficient blends a limited fixation estimate with the whole unmet demand ([`pl_nfix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L84-L87)):

$$N = c\,\min(6, f D) + (1 - c)\,D$$

where $N$ is the fixed nitrogen (`kg N/ha`), $c$ is `nfix_co` (dimensionless), $f$ is the combined growth-stage, water, and nitrate factor (dimensionless), and $D$ is the unmet plant nitrogen demand (`kg N/ha`). The result is capped at $D$ and at the basin maximum [n\_fix\_max](../../basin-1/parameters.bsn/n_fix_max.md). With $c = 0.5$, at least half of the unmet demand is therefore supplied whatever the growth stage, water, or nitrate, up to that maximum.

*(Note: in a plant community that mixes fixing and non-fixing plants, the fixed nitrogen can also be added to a non-fixing plant ([`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L95)).)*
