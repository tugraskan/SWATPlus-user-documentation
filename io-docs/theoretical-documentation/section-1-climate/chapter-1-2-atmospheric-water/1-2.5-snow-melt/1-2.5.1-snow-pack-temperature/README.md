# 1:2.5.1 Snow Pack Temperature

In SWAT+ theory, the snow pack temperature is a dampened function of air temperature over preceding days (Anderson, 1976). The influence of the previous day's snow pack temperature on the current day's snow pack temperature is controlled by a lagging factor $\ell_{sno}$, which implicitly accounts for snow pack density, depth, exposure, and thermal inertia:

$$T_{snow(d_n)} = T_{snow(d_n-1)}\,(1 - \ell_{sno}) + \overline{T}_{av}\,\ell_{sno} \qquad \text{1:2.5.1}$$

where $T_{snow(d_n)}$ is the snow pack temperature on day $d_n$ ($\text{°C}$), $T_{snow(d_n-1)}$ is the snow pack temperature on the previous day ($\text{°C}$), $\ell_{sno}$ is the snow temperature lag factor (dimensionless, $0$ to $1$), and $\overline{T}_{av}$ is the daily mean air temperature ($\text{°C}$).

In theory, the snow pack does not melt until snow pack temperature exceeds the threshold $T_{mlt}$. See **Source Code Implementation** below for SWAT+ input parameter mappings and current snow-pack temperature and melt-threshold implementation notes.

### Source Code Implementation

**Classification: Modified / affected by suspected source defect in `43ce5456`.**

In [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L45-L63):

```fortran
      real :: snotmp = 0.   !deg C      |temperature of snow pack
...
snotmp = 0.
...
snotmp = snotmp * (1. - hru(j)%sno%timp) + w%tave * hru(j)%sno%timp
...
if (w%tmax > hru(j)%sno%melttmp .and. hru(j)%sno_mm > 0.) then
```

1. **Suspected source bug (`tmp_lag` / `snotmp` reset, logged in `MODEL_ISSUES.md`):** `snotmp` is a non-saved local variable reset to `0.` at line 47 on every call before Equation 1:2.5.1 is evaluated at line 52. Consequently, `snotmp` reduces to `w%tave * hru(j)%sno%timp` and the previous day's snow pack temperature never carries over (a suspected source bug in `43ce5456`, logged in `MODEL_ISSUES.md`, rather than intended snowpack thermal memory).
2. **Melt threshold check:** Line 63 gates snow melt on **daily maximum air temperature** exceeding the melt threshold (`w%tmax > hru(j)%sno%melttmp`), rather than testing snow pack temperature (`snotmp > melttmp`); Equation `1:2.5.2` then floors `snomlt` at `0.` when `(snotmp + w%tmax) / 2. <= melttmp`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\ell_{sno}$: Snow temperature lag factor | `hru(j)%sno%timp` | `tmp_lag` in [tmp_lag in snow.sno](../../../../../introduction-1/hydrology/snow.sno/tmp_lag.md) |

### Related literature

* [Fontaine et al. (2002)](https://doi.org/10.1016/S0022-1694(02)00029-X), p. 218, equation (5), use the previous snowpack temperature and mean air temperature in the same weighted update.

* **Inherited from SWAT 2009:** Anderson (1976), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for Equation 1:2.5.1.
