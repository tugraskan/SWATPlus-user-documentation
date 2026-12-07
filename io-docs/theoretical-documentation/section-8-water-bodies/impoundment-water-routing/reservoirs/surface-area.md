# Surface Area

Reservoir surface area $SA$ varies nonlinearly with stored water volume $V$ using a two-parameter power relationship calibrated against the reservoir's principal and emergency spillway storage-area pairs:

$$SA = \beta_1 \, V^{\beta_2}$$

where $SA$ is water surface area ($\text{ha}$), $V$ is stored water volume ($\text{m}^3$), $\beta_1$ is the empirical area-volume multiplier ($\text{ha}/(\text{m}^3)^{\beta_2}$), and $\beta_2$ is the dimensionless shape exponent.

The exponent $\beta_2$ and multiplier $\beta_1$ are solved uniquely from emergency spillway ($V_{\text{em}}$, $SA_{\text{em}}$) and principal spillway ($V_{\text{pr}}$, $SA_{\text{pr}}$) geometry:

$$\beta_2 = \frac{\log_{10}(SA_{\text{em}}) - \log_{10}(SA_{\text{pr}})} {\log_{10}(V_{\text{em}}) - \log_{10}(V_{\text{pr}})}$$

$$\beta_1 = \frac{SA_{\text{em}}}{V_{\text{em}}^{\beta_2}}$$

where $SA_{\text{em}}$ and $SA_{\text{pr}}$ are emergency and principal surface areas ($\text{ha}$), and $V_{\text{em}}$ and $V_{\text{pr}}$ are emergency and principal volumes ($\text{m}^3$).

### Source Code Implementation

Hydrology defaults are enforced in [`res_read_hyd.f90#L52-L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_hyd.f90#L52-L60) whenever non-positive inputs are supplied (`pvol = 0.9 * evol` or `60000.`, `evol = 1.11 * pvol`, `psa = 0.08 * pvol`, `esa = 1.5 * psa`, `evrsv = 0.6`). In [`res_initial.f90#L48-L86`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L48-L86), volumes are converted from $\text{ha}\cdot\text{m}$ to $\text{m}^3$ (`* 10000.`) and `br2` / `br1` are fitted from `(pvol, psa)` and `(evol, esa)` with `br2` capped at `0.9` (fallback `br2 = 0.9`, `br1 = psa / pvol**0.9` or `0.1`).

Importantly, the `shp_co1` and `shp_co2` columns in `hydrology.res` (`res_hyd%br1` and `res_hyd%br2`) are **not** used as surface-area power coefficients; [`res_initial.f90#L58-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L58-L59) copies them into `res_ob%lag_up` and `res_ob%lag_down` for exponential outflow smoothing in `res_control`. At the end of each daily step, [`res_control.f90#L202-L206`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L202-L206) recomputes `area_ha = br1 * res%flo ** br2` (or `0.` if empty).

```fortran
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

| Input | How SWAT+ uses it |
| --- | --- |
| [`area_ps`](../../../../introduction-1/reservoirs/hydrology.res/area_ps.md) | Principal spillway surface area $SA_{\text{pr}}$ ($\text{ha}$; default fallback `0.08 * pvol`) |
| [`vol_ps`](../../../../introduction-1/reservoirs/hydrology.res/vol_ps.md) | Principal volume ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$); fallback `0.9 * evol` or `60000.` |
| [`area_es`](../../../../introduction-1/reservoirs/hydrology.res/area_es.md) | Emergency spillway surface area $SA_{\text{em}}$ ($\text{ha}$; fallback `1.5 * psa`) |
| [`vol_es-1`](../../../../introduction-1/reservoirs/hydrology.res/vol_es-1.md) | Emergency volume ($\text{ha}\cdot\text{m} \times 10^4 \to \text{m}^3$); fallback `1.11 * pvol` |
| [`shp_co1`](../../../../introduction-1/reservoirs/hydrology.res/shp_co1.md) | Stored as rising-outflow smoothing lag `lag_up` (not a surface-area shape factor) |
| [`sho_co2`](../../../../introduction-1/reservoirs/hydrology.res/sho_co2.md) | Stored as receding-outflow smoothing lag `lag_down` (not a surface-area shape factor) |
| [`hyd`](../../../../introduction-1/reservoirs/reservoir.res/hyd.md) | Points each reservoir to its record in `hydrology.res` |
| [`init`](../../../../introduction-1/reservoirs/reservoir.res/init.md) | Points to `om_water.ini` initial storage fraction |
| [`vol`](../../../../introduction-1/initialization/om_water.ini/vol.md) | Initial reservoir fill fraction scaled by `pvol` at initialization |
