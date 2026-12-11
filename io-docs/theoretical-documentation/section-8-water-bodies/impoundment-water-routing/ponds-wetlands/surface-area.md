# Surface Area

The same volume of water can cover a small, deep depression or spread across a broad, shallow one. For ponds and wetlands, the modeled surface area connects storage to processes such as seepage through the bed. A flat, bunded paddy is represented by a fixed footprint equal to its full hydrologic response unit (HRU). Direct precipitation uses that full footprint for both paddies and other wetlands, as described under [Precipitation](precipitation.md).

### Reference storage

The principal and emergency depths define two reference volumes at the respective outlet elevations. Without a weir override, each depth is expressed over the full HRU area. One millimetre over one hectare is ten cubic metres.

$$
V_{\text{pr}} = 10 A_{\text{H}} D_{\text{pr}} \qquad \text{8:1.2.3}
$$

where $V_{\text{pr}}$ is principal storage ($\text{m}^3$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $D_{\text{pr}}$ is the principal depth ($\text{mm}$), and $10$ converts millimetres over hectares to cubic metres.

$$
V_{\text{em}} = 10 A_{\text{H}} D_{\text{em}} \qquad \text{8:1.2.4}
$$

where $V_{\text{em}}$ is emergency storage ($\text{m}^3$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $D_{\text{em}}$ is the emergency depth ($\text{mm}$), and $10$ is the same conversion factor.

A configured weir replaces the principal depth at initialization. Its crest height is given in metres, so the conversion uses the number of square metres in a hectare.

$$
V_{\text{pr}}^{(\text{weir})} = 10^4 A_{\text{H}} H_{\text{w}} \qquad \text{8:1.2.5}
$$

where $V_{\text{pr}}^{(\text{weir})}$ is principal storage with the weir ($\text{m}^3$), $A_{\text{H}}$ is full HRU area ($\text{ha}$), $H_{\text{w}}$ is weir crest height ($\text{m}$), and $10^4$ converts hectares to square metres. The initial emergency volume is raised to at least 120% of this principal volume.

### Daily wetted area

For a ponded wetland, a quadratic shape relation converts relative storage to a dimensionless depth index that characterizes basin geometry. Physical water depth for release is calculated separately from the standing volume spread over the full HRU. The daily area calculation uses the storage after precipitation and irrigation have been added and before seepage and release are applied.

$$
\Delta = b^2 + 4c\left(1-\frac{V}{V_{\text{pr}}}\right) \qquad \text{8:1.2.6}
$$

where

- $\Delta$ is the dimensionless discriminant.
- $b$ and $c$ are dimensionless volume–depth shape coefficients.
- $V$ is the standing volume used for the daily area calculation ($\text{m}^3$).
- $V_{\text{pr}}$ is the principal storage in effect that day ($\text{m}^3$).

$$
z = b + \frac{-b-\sqrt{\Delta}}{2c} \qquad \text{8:1.2.7}
$$

where $z$ is the dimensionless depth index, $\Delta$ is the dimensionless discriminant ($\Delta \ge 0$), and $b$ and $c$ are the dimensionless volume–depth coefficients.

$$
f = 1 + az \qquad \text{8:1.2.8}
$$

where $f$ is the dimensionless wetted fraction ($0 < f \le 1$) used for a ponded wetland, $a$ is the dimensionless volume–area coefficient, and $z$ is the dimensionless depth index.

$$
SA =
\begin{cases}
A_{\text{H}} f, & V>0 \text{ in a non-paddy wetland},\\
A_{\text{H}}, & \text{otherwise}.
\end{cases} \qquad \text{8:1.2.9}
$$

where $SA$ is the daily modeled area ($\text{ha}$), $A_{\text{H}}$ is the full HRU area ($\text{ha}$), $f$ is the dimensionless wetted fraction, and $V$ is the standing volume ($\text{m}^3$). On a dry day the routine retains the full HRU area placeholder and skips the positive-storage seepage calculation; at initialization a dry wetland begins with zero area.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:1.2.3 Principal storage (depth basis) | $V_{\text{pr}} = 10 A_{\text{H}} D_{\text{pr}}$ | **Exact match** in `wet_initial` when no weir is linked (`wet_hyd%pdep * hru%area_ha * 10.`) |
| 8:1.2.4 Emergency storage (depth basis) | $V_{\text{em}} = 10 A_{\text{H}} D_{\text{em}}$ | **Exact match** in `wet_initial` (`wet_hyd%edep * hru%area_ha * 10.`, floored at `1.2 * pvol` on weir init) |
| 8:1.2.5 Principal storage (weir basis) | $V_{\text{pr}}^{(\text{weir})} = 10^4 A_{\text{H}} H_{\text{w}}$ | **Exact match** in `wet_initial` when `db_mx%res_weir > 0` and `wet_ob%iweir > 0` |
| 8:1.2.6 Basin-shape discriminant | $\Delta = b^2 + 4c(1 - V / V_{\text{pr}})$ | **Modified with numerical guard** (`+ 1.e-9` added to `pvol` in `wetland_control`) |
| 8:1.2.7 Dimensionless depth index | $z = b + (-b - \sqrt{\Delta}) / (2c)$ | **Modified with numerical guards** (`wet_h = 0.` when `x1 < 1.e-6`; `+ 1.e-9` on `2 * ccoef`) |
| 8:1.2.8 Wetted area fraction | $f = 1 + az$ | **Clamped in code** (`wet_fr` bounded to `[0.01, 1.]` in `wetland_control`; `1.` cap only in `wet_initial`) |
| 8:1.2.9 Daily surface area | $SA = A_{\text{H}} f$ (non-paddy, $V>0$) or $A_{\text{H}}$ | **Exact match in `wetland_control`** (`hyd == 'paddy'` keeps full HRU area; omits `psa` & `frac`) |

[`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L130-L149) calculates `pvol` and `evol` from `pdep` and `edep` over the full HRU area (`hru(iihru)%area_ha`), and stores `wet_ob%psa` and `wet_ob%esa`. When `db_mx%res_weir > 0` and `wet_ob(iihru)%iweir > 0`, it takes the crest height and width from `weir.res`, replaces `pvol`, and raises `evol` to at least `1.2 * pvol` without a positive-height check; otherwise crest height defaults to `pdep / 1000.` m and width to `2.5` m:

```fortran
        !! initialize parameters
        hru(iihru)%wet_hc = wet_hyd(iihru)%k  !mm/hr
        !! ha*mm*10. => m**3  - assume entire hru is wet and don't use fractional inputs (for simplicity)
        wet_ob(iihru)%evol = hru(iihru)%area_ha * wet_hyd(iihru)%edep * 10.  ! * wet_hyd(iihru)%esa
        wet_ob(iihru)%pvol = hru(iihru)%area_ha * wet_hyd(iihru)%pdep * 10.  ! * wet_hyd(iihru)%psa
        wet_ob(iihru)%psa = wet_hyd(iihru)%psa * hru(iihru)%area_ha
        wet_ob(iihru)%esa = wet_hyd(iihru)%esa * hru(iihru)%area_ha
        !! set initial weir height to principal depth - m
        if (db_mx%res_weir > 0.and.wet_ob(iihru)%iweir>0) then !if available, read from weir.res Jaehak 2022
          wet_ob(iihru)%weir_hgt = res_weir(iweir)%h  !m weir height
          wet_ob(iihru)%weir_wid = res_weir(iweir)%w  !m, weir width
          !update pvol/evol according to weir height for paddy weir discharge. Jaehak 2023
          wet_ob(iihru)%pvol = hru(iihru)%area_ha * res_weir(iweir)%h * 10.**4  ! m3
          if (wet_ob(iihru)%evol < wet_ob(iihru)%pvol*1.2) then
            wet_ob(iihru)%evol = wet_ob(iihru)%pvol * 1.2
          endif
        else
          wet_ob(iihru)%weir_hgt = wet_hyd(iihru)%pdep / 1000.  !m
          wet_ob(iihru)%weir_wid = 2.5  !m
        endif
```

The wetland weir index starts at `1` ([`reservoir_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L53-L61)). A scheduled `weir` operation in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523) can select a named row and separately update crest height and `pvol` with a 110% `evol` floor, and an HRU area change in [`hru_fr_change.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_fr_change.f90#L104-L116) can recalculate both capacities from `pdep` and `edep`.

The list-directed input in [`wet_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read.f90#L62-L70) fills the fields declared in [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L5-L14) ending at `nut`, so any trailing `WEIR` token in `wetland.wet` is discarded. [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) reads the full hydrology record, including `frac`, into [`reservoir_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L82-L95), though initialization and daily area calculations omit `frac`.

For positive initial storage, [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L203-L217) evaluates the quadratic without denominator offsets, caps `wet_fr` only at `1.`, and multiplies by `wet_hyd(iihru)%psa` as well as HRU area (which divides by zero if `ccoef == 0` and the discriminant is at least `1.e-6`). Daily updates in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L83-L97) add numerical guards (`+ 1.e-9` on both denominators, `x1 < 1.e-6` branch setting `wet_h = 0.`), clamp `wet_fr` to `[0.01, 1.]`, omit `psa`, and update `wet_wat_d(j)%area_ha` only when `hyd` is not `'paddy'`:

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

Release depth is subsequently computed over full HRU area in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L168-L177).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Principal storage $V_{\text{pr}}$ | `wet_ob(iihru)%pvol` | Depth basis in `wet_initial` using `dp_ps` and HRU area ($\text{m}^3$) |
| Emergency storage $V_{\text{em}}$ | `wet_ob(iihru)%evol` | [dp_es](../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) and HRU area ($\text{m}^3$; floored at `1.2 * pvol` on weir init) |
| Weir-based principal storage $V_{\text{pr}}^{(\text{weir})}$ | `hru(iihru)%area_ha * res_weir(iweir)%h * 10.**4` | Weir height $H_{\text{w}}$ from `weir.res` and full HRU area ($\text{m}^3$) |
| HRU area $A_{\text{H}}$ | `hru(j)%area_ha` | [hru-data.hru](../../../../introduction-1/hydrologic-response-units/hru-data.hru/README.md) (ha) |
| Principal and emergency depths $D_{\text{pr}}, D_{\text{em}}$ | `wet_hyd(iihru)%pdep`, `%edep` | [dp_ps](../../../../introduction-1/wetlands/hydrology.wet/dp_ps.md) and [dp_es](../../../../introduction-1/wetlands/hydrology.wet/dp_es.md) (mm) |
| Weir crest height $H_{\text{w}}$ | `res_weir(iweir)%h` | [weir.res](../../../../introduction-1/reservoirs/weir.res/README.md) (m; defaults to `pdep / 1000.` when no weir) |
| Standing volume $V$ | `wet(j)%flo` | Active ponded storage after daily rain and irrigation additions ($\text{m}^3$) |
| Discriminant $\Delta$ and depth index $z$ | `x1`, `wet_h` | Quadratic storage–depth inversion in `wetland_control` |
| Shape coefficients $a, b, c$ | `wet_hyd(j)%acoef`, `%bcoef`, `%ccoef` | [vol_area_co](../../../../introduction-1/wetlands/hydrology.wet/vol_area_co.md), [vol_dp_a](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_a.md), [vol_dp_b](../../../../introduction-1/wetlands/hydrology.wet/vol_dp_b.md) |
| Wetted area fraction $f$ | `wet_fr` | Linear scaling bounded to `[0.01, 1.]` in `wetland_control` |
| Daily surface area $SA$ | `wet_wat_d(j)%area_ha` | Calculated daily in `wetland_control` (ha; full HRU for `paddy` or dry day) |
| Principal/emergency area fractions | `wet_hyd%psa`, `%esa` | [hru_ps](../../../../introduction-1/wetlands/hydrology.wet/hru_ps.md) scales positive initial area only; [hru_es](../../../../introduction-1/wetlands/hydrology.wet/hru_es.md) sets `wet_ob%esa` only |
| HRU drainage fraction | `wet_hyd%frac` | [hru_frac](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) parsed by `wet_read_hyd` but unused in capacity/area |
| Hydrology / weir pointers | `hyd`, `weir` | [hyd](../../../../introduction-1/wetlands/wetland.wet/hyd.md) switches `paddy` vs. non-paddy; [weir](../../../../introduction-1/wetlands/wetland.wet/weir.md) trailing token is unread |

### Changes from SWAT 2009

SWAT 2009 fitted a power law to two area–volume points at the principal and emergency spillways for ponds, or at normal and maximum levels for wetlands. Equations 8:1.2.2–8:1.2.6 describe that historical fit. The wetland calculation in SWAT+ uses an inverted quadratic and a bounded area fraction for positive daily storage, with fixed full-area geometry for paddies.

### Related literature

Sakaguchi et al. (2014) describe representing ponded water within paddy HRUs and testing the resulting water balance at watershed scale. [Development and evaluation of a paddy module for improving hydrological simulation in SWAT](https://doi.org/10.1016/j.agwat.2014.01.009)
