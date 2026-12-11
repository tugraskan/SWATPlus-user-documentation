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
\beta_1 = \frac{SA_{\text{em}}}{V_{\text{em}}^{\beta_2}} \qquad \text{8:1.1.4}
$$

where $\beta_1$ is the area multiplier ($\text{ha}/(\text{m}^3)^{\beta_2}$), $SA_{\text{em}}$ is emergency surface area ($\text{ha}$), $V_{\text{em}}$ is emergency storage ($\text{m}^3$), and $\beta_2$ is the dimensionless shape exponent.

The area is held fixed while daily precipitation, evaporation, and conductivity-based seepage are calculated. Recomputing it after the water balance changes the area exposed on the following day. This geometric update leaves the stored water volume unchanged.

### Source Code Implementation

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| 8:1.1.2 Surface-area power curve | Direct in `res_initial` and updated daily after the water balance in `res_control` (`0.` when storage $\le 0$). |
| 8:1.1.3 & 8:1.1.4 ($\beta_2, \beta_1$) Log–log fit | Direct in `res_initial` when area and volume both increase, with a `0.001` denominator fallback (`lnvol <= 1.e-4`), a `0.9` cap on `br2` (re-anchoring to principal spillway), and a non-increasing fallback (`0.9` exponent). |
| Shape-input columns | Repurposed. `res_hyd%br1` and `%br2` are assigned to `lag_up` and `lag_down` before `br1` and `br2` are computed from spillway geometry. |

[`res_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L49-L60) substitutes defaults for nonpositive spillway values: if `pvol + evol > 0`, a nonpositive `pvol` becomes `0.9 * evol` (otherwise `60000.`), and nonpositive `evol`, `psa`, and `esa` become `1.11 * pvol`, `0.08 * pvol`, and `1.5 * psa`, respectively. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L27-L35) converts spillway volumes from ha·m to cubic metres, and [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L85) copies the shape inputs to outflow lags before computing `br2` and `br1`:

```fortran
        !! use br1 as lag - then compute actual br1 (no option to input actual br1)
        res_ob(ires)%lag_up   = res_hyd(ires)%br1
        res_ob(ires)%lag_down = res_hyd(ires)%br2

        !! calculate shape parameters for surface area equation
        resdif = res_hyd(ires)%evol - res_hyd(ires)%pvol

        !! For now it is normal procedure
        if ((res_hyd(ires)%esa - res_hyd(ires)%psa) > 0. .and. resdif > 0.) then
          lnvol = Log10(res_ob(ires)%evol) - Log10(res_ob(ires)%pvol)
          if (lnvol > 1.e-4) then
            res_ob(ires)%br2 = (Log10(res_ob(ires)%esa) - Log10(res_ob(ires)%psa)) / lnvol
          else  
            res_ob(ires)%br2 = (Log10(res_ob(ires)%esa) - Log10(res_ob(ires)%psa)) / 0.001
          end if
          if (res_ob(ires)%br2 > 0.9) then
            res_ob(ires)%br2 = 0.9
            res_ob(ires)%br1 = res_ob(ires)%psa / (res_ob(ires)%pvol ** 0.9)
          else
            res_ob(ires)%br1 = res_ob(ires)%esa / (res_ob(ires)%evol ** res_ob(ires)%br2)
          end if  
        else
          res_ob(ires)%br2 = 0.9
          if (res_ob(ires)%pvol > 1.e-6) then
            res_ob(ires)%br1 = res_ob(ires)%psa / (res_ob(ires)%pvol ** 0.9)
          else
            res_ob(ires)%br1 = .1
          end if
        end if
```

[`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L94-L104) and [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L123-L124) set initial storage and area. Each day, after precipitation, outflow, evaporation, and seepage are applied, [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L201-L206) recomputes surface area for the next day:

```fortran
        !! update surface area
        if (res(jres)%flo > 0.) then
          res_wat_d(jres)%area_ha = res_ob(jres)%br1 * res(jres)%flo ** res_ob(jres)%br2
        else
          res_wat_d(jres)%area_ha = 0.
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water surface area $SA$ | `res_wat_d(jres)%area_ha` | Calculated daily from storage and `br1`, `br2` (ha; `0.` when `flo <= 0.`) |
| Stored volume $V$ | `res(jres)%flo` | Reservoir water storage at end of daily balance (m³) |
| Area multiplier $\beta_1$ | `res_ob(ires)%br1` | Fitted from spillway geometry in `res_initial` (fallback `.1`) |
| Shape exponent $\beta_2$ | `res_ob(ires)%br2` | Fitted log–log slope capped at `0.9` (fallback `0.9`) |
| Principal area $SA_{\text{pr}}$ | `res_ob(ires)%psa` | [area_ps](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) (ha; fallback `0.08 * pvol`) |
| Principal volume $V_{\text{pr}}$ | `res_ob(ires)%pvol` | [vol_ps](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$; fallback `0.9 * evol` or `60000.`) |
| Emergency area $SA_{\text{em}}$ | `res_ob(ires)%esa` | [area_es](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) (ha; fallback `1.5 * psa`) |
| Emergency volume $V_{\text{em}}$ | `res_ob(ires)%evol` | [vol_es-1](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$; fallback `1.11 * pvol`) |
| Outflow smoothing lags | `lag_up`, `lag_down` | [shp_co1](../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) and [shp_co2](../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) via `res_hyd%br1` and `%br2` |
| Reservoir pointers & init fill | `hyd`, `init`, `vol` | [hyd](../../../../introduction-1/reservoirs/reservoir.res/hyd.md), [init](../../../../introduction-1/reservoirs/reservoir.res/init.md), and [vol](../../../../introduction-1/initialization/om_water.ini/vol.md) |

### Changes from SWAT 2009

The spillway-based power curve is retained. The multiplier here follows from solving equation 8:1.1.2 at the emergency pair and corrects the expression printed as 8:1.1.4 in SWAT 2009. SWAT+ computes the actual curve coefficients from spillway geometry and uses the two input shape columns as outflow lags. [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L57-L62) shows the assignment.
