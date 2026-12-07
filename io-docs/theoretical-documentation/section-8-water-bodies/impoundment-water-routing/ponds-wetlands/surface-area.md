# Surface Area

For depressional wetlands and ponds, surface water area expands as standing storage fills between zero depth and the principal capacity $V_{\text{pr}}$. Principal and emergency capacities are defined from user depths over the HRU area $A_{\text{hru}}$:

$$V_{\text{pr}} = 10 \, A_{\text{hru}} \, D_{\text{pr}}$$

$$V_{\text{em}} = 10 \, A_{\text{hru}} \, D_{\text{em}}$$

where $V_{\text{pr}}$ and $V_{\text{em}}$ are principal and emergency volumes ($\text{m}^3$), $A_{\text{hru}}$ is HRU area ($\text{ha}$), and $D_{\text{pr}}$ and $D_{\text{em}}$ are principal and emergency ponding depths ($\text{mm}$).

For natural wetlands, SWAT+ estimates effective water depth $h_{\text{wet}}$ from stored volume via a quadratic basin bathymetry relationship and converts it to a dimensionless wetted area fraction $f_{\text{wet}}$ bounded between $0.01$ and $1.0$:

$$h_{\text{wet}} = \frac{-b_{\text{co}} - \sqrt{b_{\text{co}}^2 + 4 \, c_{\text{co}} \left(1 - V / V_{\text{pr}}\right)}}{2 \, c_{\text{co}}} + b_{\text{co}}$$

$$f_{\text{wet}} = \min\left(1, \; \max\left(0.01, \; 1 + a_{\text{co}} \, h_{\text{wet}}\right)\right)$$

$$SA = A_{\text{hru}} \, f_{\text{wet}}$$

where $h_{\text{wet}}$ is dimensionless/effective quadratic depth term, $a_{\text{co}}$, $b_{\text{co}}$, and $c_{\text{co}}$ are basin geometry coefficients, $V$ is current standing water volume ($\text{m}^3$), $f_{\text{wet}}$ is wetted HRU fraction, and $SA$ is active ponding surface area ($\text{ha}$). For flat bunded rice paddies, water is assumed to spread uniformly across the entire HRU ($SA = A_{\text{hru}}$).

### Source Code Implementation

In [`wet_initial.f90#L133-L149`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L133-L149), `pvol` and `evol` are computed across the full `hru(iihru)%area_ha` (the `hru_frac` field is not multiplied). If a weir record is active (`db_mx%res_weir > 0 .and. wet_ob(iihru)%iweir > 0`, where `iweir` defaults to `1` and updates under paddy management in [`mgt_sched.f90#L520`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L520)), [`wet_initial.f90#L142-L145`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L142-L145) **overwrites `pvol`** using the weir height (`hru_ha * res_weir%h * 10**4`) and enforces `evol >= 1.2 * pvol`.

Notice an initialization-vs-runtime discrepancy in surface area: [`wet_initial.f90#L216`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L216) computes initial area as `hru%area_ha * wet_hyd%psa * wet_fr`, whereas daily updates in [`wetland_control.f90#L59-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L59-L97) initialize `wet_wat_d(j)%area_ha = hru(j)%area_ha` and set `area_ha = hru(j)%area_ha * wet_fr` only when `wet_dat_c(ires)%hyd /= 'paddy'` (omitting `wet_hyd%psa`, while `'paddy'` retains full `hru%area_ha`). Also note that any trailing `WEIR` token in shipped `wetland.wet` files is unread by list-directed I/O.

```fortran
      if (wet(j)%flo > 0.) then  !paddy is assumed flat
        !! update wetland surface area - solve quadratic to find new depth
        x1 = wet_hyd(j)%bcoef ** 2 + 4. * wet_hyd(j)%ccoef * (1. - wet(j)%flo / (wet_ob(j)%pvol + 1.e-9))
        if (x1 < 1.e-6) then
          wet_h = 0.
        else
          wet_h1 = (-wet_hyd(j)%bcoef - sqrt(x1)) / (2. * wet_hyd(j)%ccoef + 1.e-9)
          wet_h = wet_h1 + wet_hyd(j)%bcoef
        end if
        wet_fr = (1. + wet_hyd(j)%acoef * wet_h)
        wet_fr = min(wet_fr,1.)
        wet_fr = max(wet_fr,0.01)
        
        !wetland water surface area, not applicable to paddies Jaehak 2025
        if (wet_dat_c(ires)%hyd .ne. 'paddy') wet_wat_d(j)%area_ha = hru(j)%area_ha * wet_fr
```

| Input | How SWAT+ uses it |
| --- | --- |
| [`dp_ps`](../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) | Principal depth $D_{\text{pr}}$ ($\text{mm}$); **overwritten** when a `weir.res` record sets `pvol` |
| [`dp_es`](../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) | Emergency depth $D_{\text{em}}$ ($\text{mm}$) setting `evol` (floored at `1.2 * pvol` when weir active) |
| [`hru_ps`](../../../../introduction-1/wetlands/hydrology.wet/hru_ps.md) | Principal area fraction `psa`; applied in `wet_initial` but omitted in runtime `wetland_control` |
| [`hru_es`](../../../../introduction-1/wetlands/hydrology.wet/hru_es.md) | Stored on `wet_ob%esa`; not used in daily `wetland_control` area updates |
| [`vol_area_co`](../../../../introduction-1/wetlands/hydrology.wet/vol_area_co.md) | Linear area slope coefficient $a_{\text{co}}$ in `wet_fr = 1 + acoef * wet_h` |
| [`vol_dp_a`](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_a.md) | Quadratic coefficient $b_{\text{co}}$ in wetland depth inversion |
| [`vol_dp_b`](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_b.md) | Quadratic coefficient $c_{\text{co}}$ in wetland depth inversion |
| [`hru_frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) | Parsed into `wet_hyd%frac` but **not used** in `wet_initial` or `wetland_control` |
| [`hyd`](../../../../introduction-1/wetlands/wetland.wet/hyd.md) | Name check `'paddy'` keeps `area_ha = hru%area_ha` instead of scaling by `wet_fr` |
| [`weir`](../../../../introduction-1/wetlands/wetland.wet/weir.md) | Unread trailing token in `wetland.wet`; `iweir` is managed via `management.sch` |
