# Surface Area

As more water enters a reservoir, it generally extends farther up the banks and increases the area exposed to weather. The shape of the valley controls the rate of expansion. A power curve represents this relation using the known areas and volumes at the principal and emergency spillways.

$$
SA = \beta_1 V^{\beta_2} \qquad \text{8:1.1.2}
$$

where $SA$ is the water surface area ($\text{ha}$), $V$ is stored water volume ($\text{m}^3$), $\beta_1$ is the area multiplier ($\text{ha}/(\text{m}^3)^{\beta_2}$), and $\beta_2$ is the dimensionless shape exponent.

For positive volumes and areas that increase between the spillways, the unconstrained fit takes the slope in log–log space.

$$
\beta_2 = \frac{\log_{10}(SA_{\text{em}}/SA_{\text{pr}})}{\log_{10}(V_{\text{em}}/V_{\text{pr}})} \qquad \text{8:1.1.3}
$$

where

- $\beta_2$ is the dimensionless shape exponent.
- $SA_{\text{em}}$ is the surface area at the emergency spillway ($\text{ha}$).
- $SA_{\text{pr}}$ is the surface area at the principal spillway ($\text{ha}$).
- $V_{\text{em}}$ is the volume at the emergency spillway ($\text{m}^3$).
- $V_{\text{pr}}$ is the volume at the principal spillway ($\text{m}^3$).

The emergency spillway pair sets the scale of the unconstrained fit.

$$
\beta_1 = \frac{SA_{\text{em}}}{V_{\text{em}}^{\beta_2}}
$$

where $\beta_1$ is the area multiplier ($\text{ha}/(\text{m}^3)^{\beta_2}$), $SA_{\text{em}}$ is emergency surface area ($\text{ha}$), $V_{\text{em}}$ is emergency storage ($\text{m}^3$), and $\beta_2$ is the dimensionless shape exponent.

The area is held fixed while daily precipitation, evaporation, and conductivity-based seepage are calculated. Recomputing it after the water balance changes the area exposed on the following day. This geometric update leaves the stored water volume unchanged.

### Source Code Implementation

[`res_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L49-L60) substitutes defaults for nonpositive geometry. If `pvol + evol > 0`, a nonpositive `pvol` becomes `0.9 * evol`. Otherwise a nonpositive `pvol` becomes `60000.`. Nonpositive `evol`, `psa` and `esa` are then replaced with `1.11 * pvol`, `0.08 * pvol` and `1.5 * psa`, respectively.

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L27-L35) converts spillway volumes from ha·m to cubic metres. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L61-L85) fits `br1` and `br2`. When the area and volume both increase but the log-volume difference is at most `1.e-4`, the exponent calculation uses `0.001` as its denominator. If the fitted exponent exceeds `0.9`, it is capped at `0.9` and the curve is anchored to the principal pair. With non-increasing area or volume, the exponent is `0.9` and the principal pair anchors the curve when `pvol > 1.e-6` m³. Otherwise `br1` is `0.1`.

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L94-L104) and [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L123-L124) set initial storage and area. [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L201-L206) evaluates the curve at the updated storage or sets area to zero when the reservoir is empty.

| Input | How SWAT+ uses it |
| --- | --- |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Principal spillway surface area $SA_{\text{pr}}$ ($\text{ha}$; default fallback `0.08 * pvol`) |
| [`vol_ps`](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal volume ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$); fallback `0.9 * evol` or `60000.` |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Emergency spillway surface area $SA_{\text{em}}$ ($\text{ha}$; fallback `1.5 * psa`) |
| [`vol_es-1`](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency volume ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$); fallback `1.11 * pvol` |
| [`shp_co1`](../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Stored as rising-outflow smoothing lag `lag_up` |
| [`shp_co2`](../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Stored as receding-outflow smoothing lag `lag_down` |
| [`hyd`](../../../../introduction-1/reservoirs/reservoir.res/hyd.md) | Points each reservoir to its record in `hydrology.res` |
| [`init`](../../../../introduction-1/reservoirs/reservoir.res/init.md) | Points to the `initial.res` record that selects the `om_water.ini` initialization set |
| [`vol`](../../../../introduction-1/initialization/om_water.ini/vol.md) | Initial reservoir fill fraction scaled by `pvol` at initialization |

### Changes from SWAT 2009

The spillway-based power curve is retained. The multiplier here follows from solving equation 8:1.1.2 at the emergency pair and corrects the expression printed as 8:1.1.4 in SWAT 2009. SWAT+ computes the actual curve coefficients from spillway geometry and uses the two input shape columns as outflow lags. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L62) shows the assignment.
