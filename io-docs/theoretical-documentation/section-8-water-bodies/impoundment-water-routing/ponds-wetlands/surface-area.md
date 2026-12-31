# Surface Area

The same volume of water can cover a small, deep depression or spread across a broad, shallow one. For ponds and wetlands, the modeled surface area connects storage to processes such as seepage through the bed. A flat, bunded paddy is represented by a fixed footprint equal to its full hydrologic response unit (HRU). Direct precipitation uses that full footprint for both paddies and other wetlands, as described under [Precipitation](precipitation.md).

### Reference storage

The principal and emergency depths define two reference volumes at the respective outlet elevations. Without a weir override, each depth is expressed over the full HRU area. One millimeter over one hectare is ten cubic meters.

$$
V_{\text{pr}} = 10 A_{\text{H}} D_{\text{pr}} \qquad \text{8:1.2.3}
$$

where:

- $V_{\text{pr}}$ is principal storage ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $D_{\text{pr}}$ is the principal depth ($\text{mm}$).
- $10$ converts millimeters over hectares to cubic meters.

$$
V_{\text{em}} = 10 A_{\text{H}} D_{\text{em}} \qquad \text{8:1.2.4}
$$

where:

- $V_{\text{em}}$ is emergency storage ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $D_{\text{em}}$ is the emergency depth ($\text{mm}$).
- $10$ converts millimeters over hectares to cubic meters.

A configured weir replaces the principal depth at initialization. Its crest height is given in meters, so the conversion uses the number of square meters in a hectare.

$$
V_{\text{pr}}^{(\text{weir})} = 10^4 A_{\text{H}} H_{\text{w}} \qquad \text{8:1.2.5}
$$

where:

- $V_{\text{pr}}^{(\text{weir})}$ is principal storage with the weir ($\text{m}^3$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $H_{\text{w}}$ is weir crest height ($\text{m}$).
- $10^4$ converts hectares to square meters.

The initial emergency volume is raised to at least 120% of this principal volume.

### Daily wetted area

For a ponded wetland, a quadratic shape relation converts relative storage to a dimensionless depth index that characterizes basin geometry. Physical water depth for release is calculated separately from the standing volume spread over the full HRU. The daily area calculation uses the storage after precipitation and irrigation have been added and before seepage and release are applied.

$$
\Delta = b^2 + 4c\left(1-\frac{V}{V_{\text{pr}}}\right) \qquad \text{8:1.2.6}
$$

where:

- $\Delta$ is the dimensionless discriminant.
- $b$ and $c$ are dimensionless volume–depth shape coefficients.
- $V$ is the standing volume used for the daily area calculation ($\text{m}^3$).
- $V_{\text{pr}}$ is the principal storage in effect that day ($\text{m}^3$).

$$
z = b + \frac{-b-\sqrt{\Delta}}{2c} \qquad \text{8:1.2.7}
$$

where:

- $z$ is the dimensionless depth index.
- $\Delta$ is the dimensionless discriminant ($\Delta \ge 0$).
- $b$ and $c$ are the dimensionless volume–depth coefficients.

$$
f = 1 + az \qquad \text{8:1.2.8}
$$

where:

- $f$ is the dimensionless wetted fraction ($0 < f \le 1$) used for a ponded wetland.
- $a$ is the dimensionless volume–area coefficient.
- $z$ is the dimensionless depth index.

$$
SA =
\begin{cases}
A_{\text{H}} f, & V>0 \text{ in a non-paddy wetland},\\
A_{\text{H}}, & \text{otherwise}.
\end{cases} \qquad \text{8:1.2.9}
$$

where:

- $SA$ is the daily modeled area ($\text{ha}$).
- $A_{\text{H}}$ is the full HRU area ($\text{ha}$).
- $f$ is the dimensionless wetted fraction.
- $V$ is the standing volume ($\text{m}^3$).

On a dry day the routine retains the full HRU area placeholder and skips the positive-storage seepage calculation; at initialization a dry wetland begins with zero area.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Principal storage (depth basis) | 8:1.2.3 | Direct in `wet_initial` when no weir is linked (`wet_hyd%pdep * hru%area_ha * 10.`); see known implementation issues below |
| Emergency storage (depth basis) | 8:1.2.4 | Direct in `wet_initial` (`wet_hyd%edep * hru%area_ha * 10.`, floored at `1.2 * pvol` on weir init) |
| Principal storage (weir basis) | 8:1.2.5 | Direct in `wet_initial` when `db_mx%res_weir > 0` and `wet_ob%iweir > 0`; see known implementation issues below |
| Basin-shape discriminant | 8:1.2.6 | Modified with numerical guard (`+ 1.e-9` added to `pvol` in `wetland_control`) |
| Dimensionless depth index | 8:1.2.7 | Modified with numerical guards (`wet_h = 0.` when `x1 < 1.e-6`; `+ 1.e-9` on `2 * ccoef`) |
| Wetted area fraction | 8:1.2.8 | Clamped in code (`wet_fr` bounded to `[0.01, 1.]` in `wetland_control`; `1.` cap only in `wet_initial`) |
| Daily surface area | 8:1.2.9 | Direct in `wetland_control` (`hyd == 'paddy'` keeps full HRU area); see known implementation issues below |

`wet_initial` calculates `pvol` and `evol` from `pdep` and `edep` over the full HRU area (`hru(iihru)%area_ha`), and stores `wet_ob%psa` and `wet_ob%esa`. When `db_mx%res_weir > 0` and `wet_ob(iihru)%iweir > 0`, it takes the crest height and width from `weir.res`, replaces `pvol`, and raises `evol` to at least `1.2 * pvol`; otherwise crest height defaults to `pdep / 1000.` m and width to `2.5` m:

[wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L133-L149)

```fortran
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

The wetland weir index starts at `1` ([`reservoir_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L53-L61)). A scheduled `weir` operation in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L523) can select a named row and separately update crest height and `pvol` with a 110% `evol` floor, and an HRU area change in [`hru_fr_change.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_fr_change.f90#L104-L116) can recalculate both capacities from `pdep` and `edep`. Note that [`wet_hyd%frac`](../../../../introduction-1/wetlands/hydrology.wet/hru_frac.md) is parsed by [`wet_read_hyd.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L53-L63) but is unused in capacity and daily area calculations.

For positive initial storage, [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L203-L217) evaluates the quadratic without denominator offsets, caps `wet_fr` only at `1.`, and multiplies by `wet_hyd(iihru)%psa` as well as HRU area. Daily updates add numerical guards (`+ 1.e-9` on both denominators, `x1 < 1.e-6` branch setting `wet_h = 0.`), clamp `wet_fr` to `[0.01, 1.]`, and update `wet_wat_d(j)%area_ha` only when `hyd` is not `'paddy'`:

[wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L85-L97)

```fortran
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

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **A weir.res row applies to every wetland:** whenever `weir.res` has rows, the first row replaces principal storage unless a schedule selects another, and a crest height of 0 leaves no storage below the weir ([`wet_initial.f90#L137-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L137-L148)) (confirmed by run).
* **The starting area is calculated differently from later days:** at startup it is also multiplied by `psa`, which the daily update does not use, and the startup calculation does not guard against `pvol` or `ccoef` being zero ([`wet_initial.f90#L205-L217`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L205-L217)) (from source reading).
* **Fallbacks for `psa` and `esa` can stay at zero:** when either is zero or less, the reader derives it from a record that has not been filled in ([`wet_read_hyd.f90#L60-L61`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_read_hyd.f90#L60-L61)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 fitted a power law to two area–volume points at the principal and emergency spillways for ponds, or at normal and maximum levels for wetlands (Eqs. 8:1.2.2–8:1.2.6).
- SWAT+ uses an inverted quadratic and a bounded area fraction for positive daily wetland storage, with fixed full-HRU area for paddies.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.2.1, Eqs. 8:1.2.2–8:1.2.6, p. 522. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=551)
- Sakaguchi, A., S. Eguchi, T. Kato, M. Kasuya, K. Ono, A. Miyata, and N. Tase. (2014b). Development and evaluation of a paddy module for improving hydrological simulation in SWAT. *Agricultural Water Management*, 137, 116–122. [DOI](https://doi.org/10.1016/j.agwat.2014.01.009)
