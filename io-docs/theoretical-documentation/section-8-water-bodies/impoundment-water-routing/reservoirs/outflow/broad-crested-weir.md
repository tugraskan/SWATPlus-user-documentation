# Broad-Crested Weir Outflow

A broad-crested weir computes outflow from water depth above the weir crest. Only positive head above the crest contributes to discharge. The equations below give the requested release for one daily action acting alone; the [outflow water balance](README.md) limits final release to available water.

Water depth is estimated from current storage and a fixed surface area.

$$
h_{\text{above}} = \max\!\left(0, \frac{V}{10000 SA} - h_{\text{crest}}\right) \qquad \text{8:1.1.19}
$$

where:

- $h_{\text{above}}$ is head above the weir crest ($\text{m}$).
- $V$ is current storage ($\text{m}^3$).
- $SA$ is the positive carried water surface area ($\text{ha}$).
- $h_{\text{crest}}$ is crest height above the bottom ($\text{m}$).
- $10000$ converts hectares to square meters.

Instantaneous weir discharge scales with head raised to an empirical exponent.

$$
q_{\text{weir}} = 0.45\,SA\, C_d W h_{\text{above}}^k \qquad \text{8:1.1.20}
$$

where:

- $q_{\text{weir}}$ is instantaneous discharge ($\text{m}^3\,\text{s}^{-1}$).
- $SA$ is carried area entered numerically in hectares for the empirical multiplier $0.45\,SA$.
- $C_d$ is the discharge coefficient, with effective units $\text{m}^{2-k}\,\text{s}^{-1}$ when the area multiplier is treated as dimensionless.
- $W$ is crest width ($\text{m}$).
- $h_{\text{above}}$ is head above the crest ($\text{m}$).
- $k$ is the dimensionless head exponent.

The daily calculation sums up to 24 hourly releases, updating water depth after each hourly deduction.

$$
V_{\text{hour}} = \min(3600 q_{\text{weir}},\, 10000 SA h_{\text{above}}) \qquad \text{8:1.1.21}
$$

where:

- $V_{\text{hour}}$ is the hourly release volume ($\text{m}^3$).
- $q_{\text{weir}}$ is discharge at the start of the hour ($\text{m}^3\,\text{s}^{-1}$).
- $SA$ is the carried water surface area ($\text{ha}$).
- $h_{\text{above}}$ is head at the start of the hour ($\text{m}$).
- $3600$ converts hours to seconds and $10000$ converts hectares to square meters.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Head above crest | 8:1.1.19 | Direct in `res_hydro` (`case ("weir")`), but reads crest height from `wet_ob(jres)%weir_hgt` rather than `res_ob(ires)%weir_hgt`, and divides by `wsa1` without a `> 0.` guard |
| Weir discharge and hourly step | 8:1.1.20, 8:1.1.21 | Direct 24-hour loop on daily steps; subdaily `nstep > 1` overwrites `ht2%flo` with a single-step estimate and omits the `vol_above` cap |

[`dtbl_res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_res_read.f90#L80-L88) resolves the named `weir.res` record, and [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L30-L35) initializes `res_ob(ires)%weir_hgt` to principal depth (rather than reading `weir.res` `height`). However, `case ("weir")` computes head above crest using `wet_ob(jres)%weir_hgt` and divides `vol` by `wsa1` (`area_ha * 10000.` at [`res_hydro.f90#L78`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L78)) without checking `wsa1 > 0.`:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L192-L194)

```fortran
              iweir = d_tbl%act_typ(iac)
              res_h = vol / wsa1     !m
              hgt_above = max(0., res_h - wet_ob(jres)%weir_hgt)    !m
```

On daily steps (`nstep == 1`), up to 24 hourly weir releases are accumulated:

[res_hydro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L204-L221)

```fortran
                do ic = 1, 24
                  !---------------------------------------------------------------------------------------------------------------
                  !Weir discharge configured for 5m width and 100mm weir height to fully discharge in 3 days
                  vol_above = hgt_above * wsa1 !m3 water volume above weir height
                  qout = (wbody_wb%area_ha*0.45) * res_weir(iweir)%c * res_weir(iweir)%w * hgt_above ** res_weir(iweir)%k !m3/s Jaehak 2025 updated for Global Modeling
                  qout = 3600. * qout !m3
                  !---------------------------------------------------------------------------------------------------------------
                  if (qout > vol_above) then
                    ht2%flo = ht2%flo + vol_above !weir discharge volume for the day, m3
                    vol = vol - vol_above
                  else
                    ht2%flo = ht2%flo + qout
                    vol = vol - qout
                  end if
                  res_h = vol / wsa1 !m
                  hgt_above = max(0.,res_h - wet_ob(jres)%weir_hgt)  !m Jaehak 2022
                  if (vol_above<=0.001.or.hgt_above<=0.0001) exit
                end do
```

On subdaily steps (`nstep > 1`), [`res_hydro.f90#L195-L202`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L195-L202) overwrites `ht2%flo` with a single-step estimate rather than adding to prior accumulated releases and omits the `vol_above` cap. Note that [`res_hydro.f90#L223`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L223) also divides by `wsa1` without a `> 0.` guard.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Current storage $V$ | `vol` | Reservoir storage in `res_hydro` (m³) |
| Carried surface area $SA$ | `wbody_wb%area_ha` | Carried surface area from [Surface Area](../surface-area.md) (ha; `wsa1 = area_ha * 10000.` m²) |
| Crest height $h_{\text{crest}}$ | `wet_ob(jres)%weir_hgt` | Read from `wet_ob` rather than `res_ob` (principal depth in `res_initial`, not `weir.res` [height](../../../../../introduction-1/reservoirs/weir.res/vel_co.md), m) |
| Discharge coefficient $C_d$ | `res_weir(iweir)%c` | [linear_c](../../../../../introduction-1/reservoirs/weir.res/disch_co.md) |
| Crest width $W$ | `res_weir(iweir)%w` | [width](../../../../../introduction-1/reservoirs/weir.res/weir_wd.md) (m) |
| Head exponent $k$ | `res_weir(iweir)%k` | [exp_k](../../../../../introduction-1/reservoirs/weir.res/energy_co.md) |
| Head above crest $h_{\text{above}}$ | `hgt_above` | Computed in `case ("weir")` (m) |
| Instantaneous discharge & hourly volume $q_{\text{weir}}, V_{\text{hour}}$ | `qout` before/after `3600.` | Accumulated into `ht2%flo` up to `vol_above` (m³/s, m³) |
| Unit & empirical factors | `0.45`, `3600.`, `10000.` | Built-in constants in `res_hydro` |

### Changes from SWAT 2009

- SWAT 2009 did not include a broad-crested weir decision-table release option.
- SWAT+ adds `option = "weir"` using `weir.res` parameters and a 24-hour sub-step loop on daily runs. See also [Fixed-Rate and Inflow-Based Releases](average-annual-release-rate-for-uncontrolled-reservoir.md), [Drawdown and Emergency Spill Releases](drawdown-and-emergency-spill.md), and [Natural Lake Release](natural-lake-release.md).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5, p. 517. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
