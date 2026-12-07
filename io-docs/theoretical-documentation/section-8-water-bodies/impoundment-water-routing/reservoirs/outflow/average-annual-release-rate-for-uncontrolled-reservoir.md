# Average Annual Release Rate for Uncontrolled Reservoir

Passive operation can route water according to storage, head above a spillway, an average operating discharge, or incoming flow. The equations give the requested release for one daily action acting alone. The [outflow water balance](README.md) limits final release to available water.

#### Drawdown and emergency spill

A drawdown rule releases a fraction of the water above a reference storage. The reference can be zero or a selected fraction of principal or emergency spillway storage. Increasing the drawdown time reduces the daily share.

$$
V_{\text{draw}}=\max\!\left(0,\frac{V-V_{\text{ref}}}{N_d}\right)
$$

where $V_{\text{draw}}$ is requested daily release ($\text{m}^3$), $V$ is storage after inflow and withdrawals but before rain ($\text{m}^3$), $V_{\text{ref}}$ is reference storage ($\text{m}^3$), and $N_d$ is the positive drawdown time expressed as a number of days.

A combined rule adds a fixed share of principal storage before applying the lower bound.

$$
V_{\text{draw+rate}}=\max\!\left(0,\frac{V-V_{\text{ref}}}{N_d}+\frac{P}{100}V_{\text{pr}}\right)
$$

where

- $V_{\text{draw+rate}}$ is requested daily release ($\text{m}^3$).
- $V$ is current storage ($\text{m}^3$).
- $V_{\text{ref}}$ is nonnegative reference storage ($\text{m}^3$).
- $N_d$ is the positive drawdown time expressed as a number of days.
- $P$ is a daily percentage of principal storage (%).
- $V_{\text{pr}}$ is principal spillway storage ($\text{m}^3$).

The combined rule can use zero, a full spillway volume, or a reference derived from the storage band between the spillways.

$$
V_{\text{ref}}=\max\!\left(0,\begin{cases}
V_{\text{pr}}+(V_{\text{em}}-V_{\text{pr}})x & \text{fraction above principal storage}\\
(V_{\text{em}}-V_{\text{pr}})x & \text{scaled band}\\
(V_{\text{em}}-V_{\text{pr}})+x & \text{band shifted upward}\\
(V_{\text{em}}-V_{\text{pr}})-x & \text{band shifted downward}\\
(V_{\text{em}}-V_{\text{pr}})/x & \text{divided band}
\end{cases}\right)
$$

where $V_{\text{ref}}$ is reference storage ($\text{m}^3$), $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency spillway storage ($\text{m}^3$), and $x$ is the factor (dimensionless for scaling and division, $\text{m}^3$ for shifting, and nonzero for division).

A separate emergency spill action requests the entire excess above emergency storage.

$$
V_{\text{spill}}=\max(0,V-V_{\text{em}})
$$

where $V_{\text{spill}}$ is requested daily spill ($\text{m}^3$), $V$ is current storage ($\text{m}^3$), and $V_{\text{em}}$ is emergency storage ($\text{m}^3$).

#### Broad-crested weir

The weir estimates water depth from volume and a fixed surface area. Only positive head above the crest contributes to discharge.

$$
h_{\text{above}}=\max\!\left(0,\frac{V}{10000 SA}-h_{\text{crest}}\right)
$$

where $h_{\text{above}}$ is head above the crest ($\text{m}$), $V$ is current storage ($\text{m}^3$), $SA$ is the positive carried area ($\text{ha}$), and $h_{\text{crest}}$ is crest height above the bottom ($\text{m}$). The factor of 10000 converts hectares to square metres.

$$
q_{\text{weir}}=0.45\,SA\, C_d W h_{\text{above}}^k
$$

where

- $q_{\text{weir}}$ is instantaneous discharge ($\text{m}^3\,\text{s}^{-1}$).
- $SA$ is carried area entered numerically in hectares for the empirical multiplier $0.45\,SA$.
- $C_d$ is the discharge coefficient, with effective units $\text{m}^{2-k}\,\text{s}^{-1}$ when the area multiplier is treated as dimensionless.
- $W$ is crest width ($\text{m}$).
- $h_{\text{above}}$ is head above the crest ($\text{m}$).
- $k$ is the dimensionless head exponent.

The daily calculation sums up to 24 hourly releases, updating the depth after each deduction.

$$
V_{\text{hour}}=\min(3600 q_{\text{weir}},\,10000 SA h_{\text{above}})
$$

where $V_{\text{hour}}$ is the hourly release ($\text{m}^3$), $q_{\text{weir}}$ is discharge at the start of the hour ($\text{m}^3\,\text{s}^{-1}$), $SA$ is the carried area ($\text{ha}$), and $h_{\text{above}}$ is head at the start of the hour ($\text{m}$). The factors 3600 and 10000 convert hours to seconds and hectares to square metres.

#### Fixed and inflow-based rules

A fixed flow rate can represent an average annual operating discharge. Its daily volume is the same each day the action applies.

$$
V_{\text{fixed}}=86400 q_{\text{fixed}}
$$

where $V_{\text{fixed}}$ is requested daily release ($\text{m}^3$), $q_{\text{fixed}}$ is prescribed discharge ($\text{m}^3\,\text{s}^{-1}$), and 86400 is the number of seconds in a day.

A fixed volume can instead be specified as a share of principal storage.

$$
V_{\text{percent}}=\frac{P}{100}V_{\text{pr}}
$$

where $V_{\text{percent}}$ is requested daily release ($\text{m}^3$), $P$ is the daily percentage of principal storage (%), and $V_{\text{pr}}$ is principal storage ($\text{m}^3$).

An inflow-based rule can add a signed offset and enforce a minimum.

$$
V_{\text{offset}}=\max(V_{\text{in}}+86400q_{\text{adj}},\,86400q_{\min})
$$

where $V_{\text{offset}}$ is requested daily release ($\text{m}^3$), $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$), $q_{\text{adj}}$ is the signed offset ($\text{m}^3\,\text{s}^{-1}$), and $q_{\min}$ is the minimum discharge ($\text{m}^3\,\text{s}^{-1}$). The factor of 86400 converts rates to daily volumes.

An inflow fraction lets the release follow changes in incoming volume directly.

$$
V_{\text{fraction}}=f V_{\text{in}}
$$

where $V_{\text{fraction}}$ is requested daily release ($\text{m}^3$), $f$ is the dimensionless inflow multiplier, and $V_{\text{in}}$ is daily incoming volume ($\text{m}^3$).

#### Natural lake release

Natural lake outflow increases with active storage. The inactive pool is the volume below which this mechanism ceases in the underlying theory.

$$
V_{\text{lake}}=\kappa\Delta t\,(V-V_0)
\left(\frac{V-V_0}{V_{\text{pr}}-V_0}\right)^{1.5}
\qquad (V\ge V_0,\ V_{\text{pr}}>V_0)
$$

where

- $V_{\text{lake}}$ is requested daily lake outflow ($\text{m}^3$).
- $\kappa$ is the release coefficient ($\text{d}^{-1}$).
- $\Delta t$ is one day.
- $V$ is current storage ($\text{m}^3$).
- $V_0$ is inactive storage ($\text{m}^3$), specified as a fraction of principal storage.
- $V_{\text{pr}}$ is principal storage ($\text{m}^3$), the reference for nominal maximum active storage.

### Source Code Implementation

- [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L104-L122) implements `rate`, `rate_pct`, `inflo_rate`, `inflo_frac`, and `ab_emer`. The `inflo_rate` comment calls `const` a maximum, but the `max` expression uses it as a floor.
- [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L124-L135) implements `days`. `file_pointer` selects `null`, `pvol` or `evol`, with `const2` multiplying either spillway volume. [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L139-L152) implements `dyrt` with the same choices at full reference volume. [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L154-L180) implements `dyrt1`. `con1`, `con2` and `con3` select rows 5, 4 and 3, respectively. The condition operators `=`, `*`, `+`, `-` and `/` correspond to the five reference-storage expressions above. All three actions floor the running release after adding their terms.
- [`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L80-L88) resolves the named `weir.res` record. [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L190-L221) uses its width, coefficient and exponent, but reads crest height from `wet_ob(jres)%weir_hgt` even for a reservoir. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L30-L35) initializes the separate `res_ob(ires)%weir_hgt` field. The hourly loop stops early when the computed volume above the crest is at most `0.001` m³ or the updated head is at most `0.0001` m.
- [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L242-L251) implements `natlake` with `const` as inactive storage fraction and `const2` as the daily release coefficient. The calculation has no minimum-discharge term or power-domain guard. Storage below the inactive pool can give a negative base, and an inactive fraction of one gives a zero denominator.
- [`res_hydro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L75-L99) re-evaluates actions on every `nstep` pass. `days` divides its contribution by `nstep`. For `dyrt` and `dyrt1`, only the percentage term is divided. `rate`, `rate_pct`, `inflo_rate`, `inflo_frac`, `ab_emer` and `natlake` have no divisor. The subdaily `weir` multiplies discharge by `86400 / nstep`, updates a local volume, and overwrites the running release. Its last assignment can replace earlier weir volumes, and it omits the hourly cap at volume above the crest.

| Input | How SWAT+ uses it |
| --- | --- |
| [`option`](../../../../../introduction-1/decision-tables/res_rel.dtl/option.md) | Selects uncontrolled action (`days`, `dyrt`, `dyrt1`, `ab_emer`, `weir`, `rate`, `rate_pct`, `inflo_rate`, `inflo_frac`, `natlake`) |
| [`const`](../../../../../introduction-1/decision-tables/res_rel.dtl/const.md) | Supplies drawdown days $N_d$, fixed rate ($\text{m}^3/\text{s}$), percentage, inflow multiplier, minimum discharge for `inflo_rate`, or inactive storage fraction for `natlake` |
| [`const2`](../../../../../introduction-1/decision-tables/res_rel.dtl/const2.md) | Supplies secondary coefficient (e.g. `inflo_rate` offset or `natlake` release coefficient) |
| [`file_pointer`](../../../../../introduction-1/decision-tables/res_rel.dtl/file_pointer.md) | Selects reference storage (`null`, `pvol`, `evol`), a condition row alias (`dyrt1`), or a named `weir.res` record |
| [`rel`](../../../../../introduction-1/reservoirs/reservoir.res/rel.md) | Assigns the `res_rel.dtl` or `res_conds.dat` rule set |
| [`linear_c`](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) | Weir discharge coefficient $C_d$ in `case ("weir")` |
| [`width`](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) | Weir crest width $W_{\text{weir}}$ ($\text{m}$) |
| [`height`](../../../../../introduction-1/reservoirs/weir.res/vel_co.md) | Weir-record crest height ($\text{m}$). The reservoir action reads the wetland object crest field. |
| [`exp_k`](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) | Weir head exponent $k_{\text{weir}}$ |
| [`vol_ps`](../../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal storage threshold $V_{\text{pr}}$ used by `days` / `dyrt` rules |
| [`vol_es-1`](../../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency storage threshold $V_{\text{em}}$ used by `ab_emer`, `days`, and `dyrt` |

### Changes from SWAT 2009

The SWAT 2009 average annual method used both excess above principal storage and a configured average rate to limit release between the spillways, and spilled excess above emergency storage. Equations 8:1.1.9–8:1.1.12 describe that historical rule. SWAT+ provides separate fixed-rate, drawdown, emergency spill, weir, and natural lake actions.

### Related literature

- Döll, P., F. Kaspar, and B. Lehner. (2003). A global hydrological model for deriving water availability indicators: model tuning and validation. *Journal of Hydrology*, 270(1–2), 105–134. Equation 5 describes the storage-dependent lake outflow. [DOI](https://doi.org/10.1016/S0022-1694(02)00283-4)
