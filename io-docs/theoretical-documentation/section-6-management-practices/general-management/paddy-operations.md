# Paddy Irrigation, Puddling and Weirs

A bunded rice paddy stores water over the field surface. Puddling works the upper soil while wet and can reduce seepage out of the ponded layer. A weir sets the crest elevation above which excess ponded water can drain, and continuous irrigation replenishes ponded storage whenever water depth drops below a management threshold. The [ponds and wetlands chapter](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md) describes the remaining impoundment water balance and outlet routing.

### Puddling and Wet Tillage

Puddling may replace the effective saturated hydraulic conductivity of the puddled upper soil layer, which caps potential daily seepage before soil-profile saturation checks:

$$
V_{\text{seep,pot}} = \min\!\left(V_{\text{pond}},\;10\,A_{\text{wet}}\,K_{\text{puddle}}\,\Delta t\right)
$$

where:

* $V_{\text{seep,pot}}$ is the potential daily seepage volume ($\text{m}^{3}$),
* $V_{\text{pond}}$ is the ponded water volume available for seepage ($\text{m}^{3}$),
* $A_{\text{wet}}$ is the wetted surface area (ha; equal to HRU area for a paddy),
* $K_{\text{puddle}}$ is the effective saturated hydraulic conductivity of the puddled layer (mm/h), and
* $\Delta t$ is the daily time step (24 h), with factor 10 converting mm over ha to $\text{m}^{3}$.

Puddling also resets the suspended-sediment mass in ponded water from a specified concentration:

$$
M_{\text{sed}} = 10^{-6}\,C_{\text{sed}}\,V_{\text{pond}}
$$

where:

* $M_{\text{sed}}$ is the suspended-sediment mass in ponded water (metric tons),
* $C_{\text{sed}}$ is the target suspended-sediment concentration (ppm, treated as mg/L), and
* $V_{\text{pond}}$ is the ponded water volume at puddling ($\text{m}^{3}$).

When ponding exceeds 1 mm, wet tillage mixes soil layers within the tillage depth using the implement mixing efficiency:

$$
f_i = e_{\text{mix}}\,\frac{L_{\text{worked},i}}{L_i}, \qquad M_{\text{mix}} = \sum_i f_i\,M_i
$$

where:

* $f_i$ is the fraction of soil layer $i$ mixed (dimensionless),
* $e_{\text{mix}}$ is the implement mixing efficiency (dimensionless),
* $L_{\text{worked},i}$ is the thickness of layer $i$ inside the tillage depth (mm),
* $L_i$ is the total thickness of layer $i$ (mm),
* $M_i$ is the initial soil stock of the constituent in layer $i$ (kg/ha), and
* $M_{\text{mix}}$ is the combined mixed soil stock across worked layers (kg/ha).

For constituents shared between ponded water and soil, the ponded share equals the ratio of ponding depth to combined ponding and tillage depth:

$$
M_{\text{pond,new}} = A\,M_{\text{mix}}\,\frac{h}{D + h}
$$

where:

* $M_{\text{pond,new}}$ is the constituent mass assigned to ponded water (kg),
* $A$ is the HRU area (ha),
* $M_{\text{mix}}$ is the mixed constituent stock (kg/ha),
* $h$ is the ponded water depth (mm), and
* $D$ is the tillage mixing depth (mm).

### Weir and Spillway Settings

Adjusting the weir crest height updates the principal spillway storage volume and imposes a minimum emergency spillway storage volume:

$$
V_{\text{principal}} = 10\,A\,H_{\text{crest}}, \qquad V_{\text{emergency,new}} = \max\!\left(V_{\text{emergency,old}},\;\alpha\,V_{\text{principal}}\right)
$$

where:

* $V_{\text{principal}}$ is the storage volume at the weir crest ($\text{m}^{3}$),
* $A$ is the HRU area (ha),
* $H_{\text{crest}}$ is the weir crest height above the bottom (mm),
* $V_{\text{emergency,new}}$ and $V_{\text{emergency,old}}$ are the updated and previous emergency storage volumes ($\text{m}^{3}$), and
* $\alpha$ is the minimum emergency-to-principal storage ratio (dimensionless; 1.1 for scheduled adjustments and 1.2 for decision-table wetland adjustments).

### Continuous Paddy Irrigation

Under continuous paddy irrigation, refill activates when ponding depth falls below 90% of the target depth. Daily precipitation offsets the requested volume, floored at zero:

$$
V_{\text{request}} = 10\,A\,\max\!\left(0,\;H_{\text{target}} - h - P\right)
$$

where:

* $V_{\text{request}}$ is the requested daily irrigation volume ($\text{m}^{3}$),
* $A$ is the HRU area (ha),
* $H_{\text{target}}$ is the target ponding depth (mm),
* $h$ is the current ponded water depth (mm), and
* $P$ is daily precipitation (mm).

Withdrawn water is partitioned into applied irrigation depth and surface runoff depth using irrigation efficiency and the runoff fraction:

$$
I_{\text{applied}} = \frac{V_{\text{withdrawn}}}{10\,A}\,\eta\,(1 - f_{\text{runoff}}), \qquad I_{\text{runoff}} = \frac{V_{\text{withdrawn}}}{10\,A}\,\eta\,f_{\text{runoff}}
$$

where:

* $I_{\text{applied}}$ is the applied irrigation depth added to ponding (mm),
* $I_{\text{runoff}}$ is the irrigation surface runoff depth (mm),
* $V_{\text{withdrawn}}$ is the withdrawn water volume ($\text{m}^{3}$),
* $A$ is the HRU area (ha),
* $\eta$ is the irrigation application efficiency (dimensionless), and
* $f_{\text{runoff}}$ is the fraction of applied irrigation lost to runoff (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Potential seepage $V_{\text{seep,pot}}$ | Unnumbered | Direct in [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L105) (before saturation checks at `#L110-L135`). |
| Puddling sediment mass $M_{\text{sed}}$ | Unnumbered | Direct in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L600) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L971-L974). |
| Wet tillage mixing and pond stock | Unnumbered | Modified in [`mgt_newtillmix_wet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L190); clears initial pond pool, uses `mp%act` for `solp`, and misweights partial layer. |
| Weir crest and emergency floor | Unnumbered | Direct in [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L515) ($\alpha = 1.1$) and [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L939-L953) ($\alpha = 1.2$). |
| Refill demand and delivery | Unnumbered | Direct in [`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L25-L28) and [`#L109-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L109-L110); `irrig%eff` reset and `irr_isc` overwrite disrupt multi-day refills. |

#### Puddling, wet tillage, and weir excerpts

[`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L105)

```fortran
          wet_wat_d(j)%seep = min(wet(j)%flo, hru(j)%wet_hc * 24. * wet_wat_d(j)%area_ha * 10.) !m3
```

Scheduled `pudl` ([`mgt_sched.f90#L589-L619`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L589-L619)) and decision-table `puddle` ([`actions.f90#L959-L995`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L959-L995)) overwrite `hru(j)%wet_hc` when `wet_hc > 0`, compute `wet(j)%sed`, and call `mgt_newtillmix_wet` whenever `wet_ob(j)%depth > 0.001` m (falling back to dry tillage otherwise). Inside [`mgt_newtillmix_wet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L190), `smix` is loaded from ponded water (`#L77-L81`) and then zeroed (`#L88`); `dtil < 10.` is raised to `11.` after `tdep` was already calculated (`#L74`, `#L92`); the partial-layer branch uses `tdep - phys(l-1)%d` instead of `dtil - phys(l-1)%d` and indexes `phys(0)%d` if layer 1 exceeds `dtil` (`#L102-L106`); and ponded `solp` draws from `smix(7)` (`mp%act`) instead of `smix(4)` (`mp%lab`, [`#L119-L122`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L119-L122)):

[`mgt_newtillmix_wet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L169-L174)

```fortran
        ! update nutreint amount in the ponding water
        wet(jj)%no3  = smix(1) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha !kg
        wet(jj)%nh3  = smix(3) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%solp = smix(7) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%orgn = smix(8) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
        wet(jj)%sedp = smix(9) * wet_ob(jj)%depth * 1000. / tdep * hru(jj)%area_ha
```

[`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L510-L515)

```fortran
            !! set weir height and adjust principal spillway storage and depth
            wet_ob(j)%weir_hgt = mgt%op3 / 1000. !weir height, m
            wet_ob(j)%pvol = hru(j)%area_ha * wet_ob(j)%weir_hgt * 10000. !m3
            if (wet_ob(j)%evol < wet_ob(j)%pvol*1.1) then
              wet_ob(j)%evol = wet_ob(j)%pvol * 1.1
            endif
```

For `hyd == "paddy"`, [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L180-L183) dispatches outflow to `res_weir_release`.

#### Continuous paddy irrigation excerpts

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L328-L332) triggers `wet_irrp` when `paddy_irr > 0` and `wet_ob(j)%depth < irr_hmin / 1000.`. Finite channel and reservoir withdrawals are capped at `0.99` of storage (`0.` if storage `<= 0.001` $\text{m}^{3}$, [`wet_irrp.f90#L61-L86`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L86)), falling back to unlimited demand when `isrc == 0`:

[`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L25-L28)

```fortran
      wsa1 = hru(j)%area_ha * 10.

      !! store initial values
      irrig(j)%demand = max(0., hru(j)%irr_hmax - wet_ob(j)%depth*1000. - w%precip) * wsa1 !m3
```

[`wet_irrp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L110)

```fortran
      !irrig(j)%eff = irrop_db(mgt%op1)%eff
      !irrig(j)%frac_surq = irrop_db(mgt%op1)%surq
      irrig(j)%applied = irrig(j)%water%flo / wsa1 * irrig(j)%eff * (1. - irrig(j)%frac_surq) !mm
      irrig(j)%runoff = irrig(j)%water%flo / wsa1 * irrig(j)%eff * irrig(j)%frac_surq !mm
```

Four suspected defects affect continuous paddy irrigation (tracked in [Model issues](../../../../MODEL_ISSUES.md)):

1. [`mgt_sched.f90#L531`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L531) copies target ponding depth `mgt%op3` into `hru(j)%irr_isc`, which `wet_irrp` reads as the source object index whenever `> 0` ([`wet_irrp.f90#L44-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L44-L55)).
2. [`time_control.f90#L238`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L238) zeroes `irrig(:)%eff` daily while [`wet_irrp.f90#L107-L108`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L107-L108) leaves the reload commented out, so subsequent refill days withdraw source water while applying `0.` mm.
3. [`wet_irrp.f90#L88-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L88-L97) compares and deducts demand ($\text{m}^{3}$) directly against aquifer storage `aqu_d(isrc)%stor` (mm).
4. Scheduled `irpm` ([`mgt_sched.f90#L572-L580`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L572-L580)) has no crosswalk in [`read_mgtops.f90#L94-L105`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L94-L105) (leaving `op1 == 0`) and omits `eff` from `irrig(j)%runoff`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\text{seep,pot}}$ | `wet_wat_d(j)%seep` | Computed in [`wetland_control.f90#L105`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L105) |
| $V_{\text{pond}}$ | `wet(j)%flo` | Ponded water volume ($\text{m}^{3}$) |
| $A_{\text{wet}}$, $A$ | `wet_wat_d(j)%area_ha`, `hru(j)%area_ha` | Paddy/HRU area (ha) |
| $K_{\text{puddle}}$ | `hru(j)%wet_hc` | Set from [wet_hc](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md) in `puddle.ops` when `> 0` |
| $\Delta t$ | `24.` | Hours per day (built-in) |
| $M_{\text{sed}}$ | `wet(j)%sed` | Set at puddling (metric tons) |
| $C_{\text{sed}}$ | `pudl_db(ipud)%sed` | [sed](../../../introduction-1/landuse-and-management/puddle.ops/sed.md) in `puddle.ops` |
| $f_i$, $e_{\text{mix}}$, $L_{\text{worked},i}$, $L_i$, $M_i$, $M_{\text{mix}}$ | `frac_mixed`, `emix`, intersected/`thick`, `smix` | [mix_eff](../../../introduction-1/databases/tillage.til/mix_eff.md) and soil layer pools in `mgt_newtillmix_wet` |
| $M_{\text{pond,new}}$, $h$, $D$ | `wet%no3`/`nh3`/`solp`/`orgn`/`sedp`, `depth*1000.`, `dtil` | [mix_dp](../../../introduction-1/databases/tillage.til/mix_dp.md) in `tillage.til`; `tdep = depth*1000. + dtil` |
| $V_{\text{principal}}$, $V_{\text{emergency}}$, $H_{\text{crest}}$, $\alpha$ | `wet_ob%pvol`, `%evol`, `op3` / `const`, `1.1` / `1.2` | Scheduled `weir` or decision-table `weir_height` |
| $V_{\text{request}}$, $H_{\text{target}}$, $P$ | `irrig(j)%demand`, `irr_hmax`, `w%precip` | [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md) in `management.sch` and daily precipitation |
| $I_{\text{applied}}$, $I_{\text{runoff}}$, $V_{\text{withdrawn}}$, $\eta$, $f_{\text{runoff}}$ | `irrig%applied`, `%runoff`, `%water%flo`, `%eff`, `%frac_surq` | Computed in [`wet_irrp.f90#L109-L110`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L109-L110) |

### Changes from SWAT 2009

* Adds named puddling operations reducing upper-layer seepage conductivity and resetting ponded suspended sediment, alongside wet tillage coupling soil and ponded water nutrients.
* Adds adjustable paddy weir crest heights (with 1.1× or 1.2× emergency storage floors) and continuous refill irrigation triggered below 90% of target ponding depth.

### Related literature

* Arnold, J. G., K. Bieger, M. J. White, R. Srinivasan, J. D. Dunbar, and P. M. Allen. (2018). Use of decision tables to simulate management in SWAT+. *Water*, 10(6), 713. [DOI](https://doi.org/10.3390/w10060713)
* Choi, S. K., J. Jeong, and M. K. Kim. (2017). Simulating the effects of agricultural management on water quality dynamics in rice paddies for sustainable rice production: Model development and validation. *Water*, 9(11), 869. [DOI](https://doi.org/10.3390/w9110869)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.6 (p. 360), §6:2 (p. 374), and §8:1.3 (p. 529). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=558)
