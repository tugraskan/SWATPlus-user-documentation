# Surface Area

The same volume of water can cover a small, deep depression or spread across a broad, shallow one. For ponds and wetlands, the modeled surface area connects storage to processes such as seepage through the bed. A flat, bunded paddy is represented by a fixed footprint equal to its full hydrologic response unit (HRU). Direct precipitation uses that full footprint for both paddies and other wetlands, as described under [Precipitation](precipitation.md).

#### Reference storage

The principal and emergency depths define two reference volumes at the respective outlet elevations. Without a weir override, each depth is expressed over the full HRU area. One millimetre over one hectare is ten cubic metres.

$$
V_{\text{pr}} = 10 A_{\text{H}} D_{\text{pr}}
$$

where $V_{\text{pr}}$ is principal storage ($\text{m}^3$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $D_{\text{pr}}$ is the principal depth ($\text{mm}$), and $10$ converts millimetres over hectares to cubic metres.

$$
V_{\text{em}} = 10 A_{\text{H}} D_{\text{em}}
$$

where $V_{\text{em}}$ is emergency storage ($\text{m}^3$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $D_{\text{em}}$ is the emergency depth ($\text{mm}$), and $10$ is the same conversion factor.

A configured weir replaces the principal depth at initialization. Its crest height is given in metres, so the conversion uses the number of square metres in a hectare.

$$
V_{\text{pr}}^{(\text{weir})} = 10^4 A_{\text{H}} H_{\text{w}}
$$

where $V_{\text{pr}}^{(\text{weir})}$ is principal storage with the weir ($\text{m}^3$), $A_{\text{H}}$ is full HRU area ($\text{ha}$), $H_{\text{w}}$ is weir crest height ($\text{m}$), and $10^4$ converts hectares to square metres. The initial emergency volume is raised to at least 120% of this principal volume.

#### Daily wetted area

For a ponded wetland, a quadratic shape relation converts relative storage to a dimensionless depth index. The index describes basin shape. Physical water depth for release is calculated separately from the standing volume spread over the full HRU. The daily area calculation uses the storage after rain and irrigation have been added and before the seepage and release calculations.

$$
\Delta = b^2 + 4c\left(1-\frac{V}{V_{\text{pr}}+\epsilon_V}\right)
$$

where

- $\Delta$ is the dimensionless discriminant.
- $b$ and $c$ are dimensionless volume–depth shape coefficients.
- $V$ is the standing volume used for the daily area calculation ($\text{m}^3$).
- $V_{\text{pr}}$ is the principal storage in effect that day ($\text{m}^3$).
- $\epsilon_V$ is the numerical offset of $10^{-9}\,\text{m}^3$.

$$
z =
\begin{cases}
0, & \Delta < 10^{-6},\\
b + \dfrac{-b-\sqrt{\Delta}}{2c+\epsilon_c}, & \Delta \ge 10^{-6}.
\end{cases}
$$

where $z$ is the dimensionless depth index, $\Delta$ is the dimensionless discriminant, $b$ and $c$ are dimensionless volume–depth coefficients, and $\epsilon_c$ is a dimensionless numerical offset of $10^{-9}$. The small-discriminant branch avoids evaluating a square root in that range.

$$
f = \min\!\bigl(1,\max(0.01,1+az)\bigr)
$$

where $f$ is the dimensionless wetted fraction used for a ponded wetland, $a$ is the dimensionless volume–area coefficient, and $z$ is the dimensionless depth index. Below the discriminant threshold, the zero index yields the full-area fraction.

$$
SA =
\begin{cases}
A_{\text{H}} f, & V>0 \text{ in a non-paddy wetland},\\
A_{\text{H}}, & \text{otherwise}.
\end{cases}
$$

where $SA$ is the daily modeled area ($\text{ha}$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $f$ is the dimensionless wetted fraction, and $V$ is the standing volume ($\text{m}^3$). On a dry day the routine retains the full-area placeholder and skips the positive-storage seepage calculation. At initialization a dry wetland has zero area.

### Source Code Implementation

[`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149) calculates `pvol` and `evol` from `pdep` and `edep` over the full HRU. It also stores principal and emergency areas as `wet_ob%psa` and `wet_ob%esa`. When `db_mx%res_weir > 0` and `wet_ob(iihru)%iweir > 0`, it takes the height and width from the selected `weir.res` row, replaces `pvol`, and raises `evol` if needed. The branch has no positive-height check. Otherwise the height is `pdep / 1000.` and the width is 2.5 m. The wetland weir index starts at 1. A scheduled `weir` operation can select a named row and separately set a new crest height and principal volume, with a 110% emergency-volume floor for that operation. An HRU area update can subsequently recalculate both capacities from the hydrology depths. [`reservoir_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L53-L61), [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523), [`hru_fr_change.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_fr_change.f90#L104-L116)

The list-directed input in [`wet_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L70) fills the fields declared in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L5-L14). The record ends at `nut`, so a trailing `WEIR` token in `wetland.wet` is discarded. [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) reads the full hydrology record, including `frac`, into the type defined in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L82-L95). The initialization capacities and daily area calculation use the full HRU area without this drainage fraction.

For positive initial storage, [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L203-L217) uses the quadratic with no denominator offsets, caps `wet_fr` only at 1, and multiplies by `wet_hyd(iihru)%psa` as well as the HRU area. With positive initial storage, zero `ccoef` and a discriminant at or above the threshold, the initialization divides by zero. In daily calculations, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L57-L105) resets area to the full HRU, adds precipitation and applied irrigation, and for positive storage applies the offsets and both fraction bounds shown above. Only a non-paddy wetland gets the resulting variable area. The principal fraction is omitted, so changing it can change the initial area without changing the daily area at the same storage. The later release depth is based on volume divided by full HRU area. [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L182)

| Input | How SWAT+ uses it |
| --- | --- |
| [`dp_ps`](../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) | Principal depth (mm) sets `pvol` before any weir override and provides the fallback crest height. |
| [`dp_es`](../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Emergency depth (mm) sets `evol` before any minimum imposed by the weir branch. |
| [`hru_ps`](../../../../introduction-1/wetlands/hydrology.wet/hru_ps.md) | Principal area fraction `psa` scales positive initial area. The daily area calculation omits it. |
| [`hru_es`](../../../../introduction-1/wetlands/hydrology.wet/hru_es.md) | Emergency area fraction is stored as `wet_ob%esa`. It does not enter the initial or daily surface-area equation. |
| [`vol_area_co`](../../../../introduction-1/wetlands/hydrology.wet/vol_area_co.md) | Supplies `acoef`, the linear slope from depth index to area fraction. |
| [`vol_dp_a`](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_a.md) | Supplies `bcoef`, which appears in the discriminant and depth index. |
| [`vol_dp_b`](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_b.md) | Supplies `ccoef`, which appears in the discriminant and divisor. |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Parsed as `frac`. The wetland capacity and area equations do not use it. |
| [`hyd`](../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Selects the named hydrology record. The exact name `paddy` keeps the full HRU area in the daily calculation. |
| [`weir`](../../../../introduction-1/wetlands/wetland.wet/weir.md) | An extra token in this input is unread. A scheduled operation can update the weir index through `management.sch`. |

### Changes from SWAT 2009

SWAT 2009 fitted a power law to two area–volume points at the principal and emergency spillways for ponds, or at normal and maximum levels for wetlands. Equations 8:1.2.2–8:1.2.6 describe that historical fit. The wetland calculation in SWAT+ uses an inverted quadratic and a bounded area fraction for positive daily storage, with fixed full-area geometry for paddies.

### Related literature

Sakaguchi et al. (2014) describe representing ponded water within paddy HRUs and testing the resulting water balance at watershed scale. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009)
