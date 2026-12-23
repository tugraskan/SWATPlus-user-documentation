# 1:2.5.1 Snow Pack Temperature

In SWAT+ theory, the snow pack temperature is a dampened function of air temperature over preceding days (Anderson, 1976). The influence of the previous day's snow pack temperature on the current day's snow pack temperature is controlled by a lagging factor $\ell_{sno}$, which implicitly accounts for snow pack density, depth, exposure, and thermal inertia:

$$T_{snow(d_n)} = T_{snow(d_n-1)}\,(1 - \ell_{sno}) + \overline{T}_{av}\,\ell_{sno} \qquad \text{1:2.5.1}$$

where:

* $T_{snow(d_n)}$ is the snow pack temperature on day $d_n$ ($\text{°C}$),
* $T_{snow(d_n-1)}$ is the snow pack temperature on the previous day ($\text{°C}$),
* $\ell_{sno}$ is the snow temperature lag factor (dimensionless, $0$ to $1$), and
* $\overline{T}_{av}$ is the daily mean air temperature ($\text{°C}$).

In theory, the snow pack does not melt until snow pack temperature exceeds the threshold $T_{mlt}$. See **Source Code Implementation** below for SWAT+ input parameter mappings and current snow-pack temperature and melt-threshold implementation notes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Snow pack temperature | 1:2.5.1 | Modified — affected by a suspected source defect (`snotmp = 0.` reset before Eq. 1:2.5.1 in [`sq_snom.f90#L45-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L45-L52)) |

[`sq_snom.f90#L45-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L45-L52):

```fortran
      real :: snotmp = 0.   !deg C      |temperature of snow pack

      snotmp = 0.

      j = ihru

        !! estimate snow pack temperature
        snotmp = snotmp * (1. - hru(j)%sno%timp) + w%tave * hru(j)%sno%timp
```

1. **Snow pack temperature reset:** line 47 sets `snotmp` to `0.` on every call, before Equation 1:2.5.1 is evaluated on line 52. `snotmp` therefore reduces to `w%tave * hru(j)%sno%timp`, and the previous day's snow pack temperature never carries over. This is a suspected defect rather than intended snow pack thermal memory.
2. **Melt threshold check:** [`sq_snom.f90#L63`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L63) gates snow melt on the daily maximum air temperature (`w%tmax > hru(j)%sno%melttmp`, where `melttmp` is read from `melt_tmp` in [melt_tmp in snow.sno](../../../../../introduction-1/hydrology/snow.sno/melt_tmp.md)), not on the snow pack temperature. The melt calculation is described in [1:2.5.1.1 Snow Melt Equation](1-2.5.1.1-snow-melt-equation.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{snow(d_n)}$: Snow pack temperature on the current day ($\text{°C}$) | `snotmp` (line 52, left side) | Computed local value |
| $T_{snow(d_n-1)}$: Snow pack temperature on the previous day ($\text{°C}$) | `snotmp` (line 52, right side) | Always `0.` because of the reset on line 47 |
| $\ell_{sno}$: Snow temperature lag factor | `hru(j)%sno%timp` | `tmp_lag` in [tmp_lag in snow.sno](../../../../../introduction-1/hydrology/snow.sno/tmp_lag.md) |
| $\overline{T}_{av}$: Mean daily air temperature ($\text{°C}$) | `w%tave` | Daily weather state |

### Related literature

* Fontaine, T. A., T. S. Cruickshank, J. G. Arnold, and R. H. Hotchkiss. (2002). Development of a snowfall–snowmelt routine for mountainous terrain for the Soil Water Assessment Tool (SWAT). *Journal of Hydrology*, 262(1–4), 209–223, p. 218, Eq. 5. [DOI](https://doi.org/10.1016/S0022-1694(02)00029-X)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:2.5.1, Eq. 1:2.5.1 (citing Anderson, 1976). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
