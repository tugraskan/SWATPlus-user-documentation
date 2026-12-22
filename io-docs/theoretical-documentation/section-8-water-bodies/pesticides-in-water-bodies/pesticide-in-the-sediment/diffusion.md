# Diffusion

Pesticide in the dissolved phase is available for diffusion, which transfers pesticide between the water and sediment layers. The direction of movement is controlled by the dissolved pesticide concentration, with pesticide moving from areas of higher dissolved concentration to areas of lower dissolved concentration. The amount of pesticide transferred between the water and sediment by diffusion is:

$$pst_{\text{dif}} = \left| v_d \cdot SA \cdot \left( \frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} - \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \right) \right| \qquad \text{8:4.2.13}$$

where:

- $pst_{\text{dif}}$ is the amount of pesticide transferred between the water and sediment by diffusion ($\text{mg pst}$),
- $v_d$ is the rate of diffusion or mixing velocity ($\text{m/day}$),
- $SA$ is the surface area of the water body ($\text{m}^2$),
- $F_{d,\text{sed}}$ is the fraction of total sediment pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lksed}}$ is the amount of pesticide in the sediment ($\text{mg pst}$),
- $V_{\text{tot}}$ is the volume of the sediment layer ($\text{m}^3$),
- $F_d$ is the fraction of total water-layer pesticide in the dissolved phase (dimensionless),
- $pst_{\text{lkwtr}}$ is the amount of pesticide in the water ($\text{mg pst}$), and
- $V$ is the volume of water in the water body ($\text{m}^3$).

If $\frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} > \frac{F_d \cdot pst_{\text{lkwtr}}}{V}$, $pst_{\text{dif}}$ is transferred from the sediment to the water layer. If $\frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} < \frac{F_d \cdot pst_{\text{lkwtr}}}{V}$, $pst_{\text{dif}}$ is transferred from the water to the sediment layer. The dissolved factors $F_{d,\text{sed}}$ and $F_d$ are defined in [solid-liquid partitioning](solid-liquid-partitioning.md) for the sediment layer and [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md) for the water layer.

The diffusive mixing velocity $v_d$ can be estimated from an empirical formula based on sediment porosity and molecular weight (Chapra, 1997):

$$v_d = \frac{69.35}{365} \cdot \phi \cdot MW^{-2/3} \qquad \text{8:4.2.14}$$

where:

- $v_d$ is the diffusive mixing velocity ($\text{m/day}$),
- $\phi$ is the sediment porosity (dimensionless), and
- $MW$ is the molecular weight of the pesticide compound ($\text{g/mol}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 8:4.2.13 Benthic–water diffusive exchange | $pst_{\text{dif}} = \left\lvert v_d \cdot SA \cdot \left( \frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} - \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \right) \right\rvert$ | **Implemented in `res_pest`** as a signed gradient flux canceling $SA$ (`res_ob%aq_mix * (fd2 * tpest2 / ben_act_dep - fd1 * tpest1 / depth)` at `#L124-L125`), capped at the donor compartment (`tpest2` or `tpest1`), using overwritten constant `fd2` |
| 8:4.2.14 Diffusive mixing velocity | $v_d = \frac{69.35}{365} \cdot \phi \cdot MW^{-2/3}$ | **Significantly altered in `res_initial`** (`aq_mix = mol_wt * (1. - res_sed(ires)%bd / 2.65)` at `#L113`), omitting `69.35 / 365` and the `-2/3` exponent, indexing `res_sed` by `ires`, and staying `0.` for delayed reservoirs |

In [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), diffusive exchange runs after settling and resuspension (`#L99-L121`), evaluates a signed gradient flux (`difus > 0.` transfers from sediment to water; `difus < 0.` transfers from water to sediment), caps transfer at the donor compartment mass, and records `respst_d(jres)%pest(ipst)%difus`:

[res_pest.f90#L123-L143](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L123-L143)

```fortran
        !! determine pesticide diffusing from sediment to water
        difus = res_ob(jres)%aq_mix(ipst) *                                 &
              (fd2 * tpest2 / pestdb(ipest_db)%ben_act_dep - fd1 * tpest1 / depth)
        if (difus > 0.) then
          if (difus > tpest2) then
            difus = tpest2
            tpest2 = 0.
          else
            tpest2 = tpest2 - Abs(difus)
          end if
          tpest1 = tpest1 + Abs(difus)
        else
          if (Abs(difus) > tpest1) then
            difus = -tpest1
            tpest1 = 0.
          else
            tpest1 = tpest1 - Abs(difus)
          end if
          tpest2 = tpest2 + Abs(difus)
        end if
        respst_d(jres)%pest(ipst)%difus = difus
```

During reservoir initialization, [`res_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90) populates initial water and benthic pesticide storage and assigns `res_ob(ires)%aq_mix(ipest)`:

[res_initial.f90#L106-L114](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L106-L114)

```fortran
          !! initialize pesticides in reservoir water and benthic from input data
          init = res_init(i)%pest
          do ipest = 1, cs_db%num_pests
            ipest_db = cs_db%pest_num(ipest)
            res_water(ires)%pest(ipest) = pest_water_ini(init)%water(ipest)
            res_benthic(ires)%pest(ipest) = pest_water_ini(init)%benthic(ipest)
            !! calculate mixing velocity using molecular weight and porosity
            res_ob(ires)%aq_mix(ipest) = pestdb(ipest_db)%mol_wt * (1. - res_sed(ires)%bd / 2.65)
          end do
```

By source reading, seven code-level behaviors and suspected defects govern reservoir diffusive exchange:

- **Signed flux, `SA` cancellation, donor caps, and overwritten `fd2`:** Substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ and $V = SA \cdot \text{depth}$ (`depth` computed at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52)) cancels $SA$ in [`res_pest.f90#L124-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L124-L125). Positive `difus` moves pesticide from `tpest2` to `tpest1` (capped at `tpest2`), whereas negative `difus` moves pesticide from `tpest1` to `tpest2` (capped at `-tpest1`). The water-column factor `fd1` is computed at [`res_pest.f90#L58-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L58-L59), while benthic `fd2` uses the overwritten hardcoded expression `amin1(1., 1. / (.8 + .026 * kd))` at [`res_pest.f90#L68-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68-L69).
- **Mixing velocity formula departure:** [`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113) computes `aq_mix = mol_wt * (1. - res_sed(ires)%bd / 2.65)` rather than `(69.35 / 365.) * porosity * mol_wt**(-2/3)` (compare channel initialization at [`sd_hydsed_init.f90#L268`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_hydsed_init.f90#L268)), causing `aq_mix` to increase linearly with `mol_wt` instead of decaying as $MW^{-2/3}$ and omitting the `69.35 / 365` factor.
- **Wrong `res_sed` index and porosity sign:** [`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113) indexes `res_sed(ires)%bd` by reservoir position `ires` instead of the reservoir's assigned sediment record `res_dat(idat)%sed` ([`res_read.f90#L139-L148`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L139-L148)). When `sediment.res` has fewer rows than reservoirs (or is `"null"`, allocating `res_sed(0:0)` in [`res_read_sed.f90#L27-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_sed.f90#L27-L28)), `res_sed(ires)%bd` reads past array bounds. If `bd > 2.65`, porosity becomes negative and reverses the diffusive flux direction.
- **Operational-delay zeroing:** [`res_allo.f90#L58`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_allo.f90#L58) allocates `res_ob(ires)%aq_mix` with `source = 0.`. When a reservoir becomes operational after simulation start (`iyres`/`mores`), [`res_initial.f90#L92-L93`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L92-L93) skips lines `94–172`, and [`res_control.f90#L43-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L43-L44) never recomputes `aq_mix` upon activation, leaving `aq_mix = 0.` and disabling diffusion for delayed reservoirs.
- **Missing zero and negative guards on `area_ha` (`depth`) and `ben_act_dep`:** [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) computes `depth = res(jres)%flo / (res_wat_d(jres)%area_ha * 10000.)` without a zero guard. Zero `br1` occurs both at [`res_initial.f90#L72-L74`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L72-L74) when `esa > psa` with `br2 > 0.9` and `psa == 0.` and at [`res_initial.f90#L80-L81`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L80-L81) when `psa == 0.` (with `pvol > 1.e-6`), yielding `area_ha = 0.` at [`res_control.f90#L203`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L203); because `res_pest` runs only when `res(jres)%flo > 1.` ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)), `depth = flo / 0.` evaluates to `+Inf`, making `fd1 * tpest1 / depth` evaluate to `0.`. At [`res_pest.f90#L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L125), dividing by `pestdb(ipest_db)%ben_act_dep` lacks a positive guard (`ben_act_dep == 0.` causes division by zero `Inf`/`NaN`, while `ben_act_dep < 0.` flips or corrupts the benthic gradient term).
- **Calibration support:** Both `pst_ben_act_dep` ([`cal_parm_select.f90#L678-L680`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L678-L680)) and `pst_koc` ([`cal_parm_select.f90#L634-L636`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L634-L636)) affect [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) directly; neither `pestdb%mol_wt` nor `res_sed%bd` is exposed in [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90).
- **Unit comment mismatch:** Comments in [`res_pest.f90#L16-L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L16-L17) and [`reservoir_module.f90#L9`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_module.f90#L9) label `tpest1`, `tpest2`, and `difus` as `mg pst`, whereas [`res_pesticide_module.f90#L14`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L14) and [`res_pesticide_module.f90#L54`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L54) declare and print `respst_d(jres)%pest(ipst)%difus` (`diffuse_kg`) in `kg` with no conversion factor.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{\text{dif}}$ | `respst_d(jres)%pest(ipst)%difus` (`difus`, signed, capped at donor `tpest2` or `-tpest1`) | Signed gradient exchange between `tpest2` and `tpest1` in [`res_pest.f90#L124-L143`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L124-L143) |
| $v_d$ | `res_ob(jres)%aq_mix(ipst)` (`pestdb(ipest_db)%mol_wt * (1. - res_sed(ires)%bd / 2.65)`, `0.` if delayed) | Precomputed at [`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113) (omits `69.35 / 365` and `**(-2/3)`) |
| $SA$ | Canceled algebraically (`res_wat_d(jres)%area_ha * 10000.` cancels in $SA / V_{\text{tot}}$ and $SA / V$) | Eliminated upon substituting $V_{\text{tot}} = SA \cdot D_{\text{sed}}$ and $V = SA \cdot \text{depth}$ in [`res_pest.f90#L124-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L124-L125) |
| $F_{d,\text{sed}}$ | `fd2 = amin1 (1., 1. / (.8 + .026 * kd))` | Overwritten hardcoded factor in [`res_pest.f90#L68-L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L68-L69); see [solid-liquid partitioning](solid-liquid-partitioning.md) |
| $pst_{\text{lksed}}$ | `tpest2` (after settling and resuspension) | Initialized from `res_benthic(jres)%pest(ipst)` at [`res_pest.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L49) and updated at [`res_pest.f90#L99-L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L99-L121) |
| $V_{\text{tot}}$ | Implicit `SA * pestdb(ipest_db)%ben_act_dep` (cancels $SA$) | Uses input column [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` at [`res_pest.f90#L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L125) |
| $F_d$ | `fd1 = amin1 (1., 1. / (1. + kd * sedmass_watervol))` | Water-column dissolved fraction at [`res_pest.f90#L58-L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L58-L59); see [water-column solid-liquid partitioning](../pesticide-in-the-water/solid-liquid-partitioning.md) |
| $pst_{\text{lkwtr}}$ | `tpest1` (after inflow, water-column decay, volatilization, settling, and resuspension) | Initialized at [`res_pest.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L48) and updated through [`res_pest.f90#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L121) |
| $V$ | Implicit `SA * depth` (`depth = res(jres)%flo / (res_wat_d(jres)%area_ha * 10000.)`) | Reservoir storage `res(jres)%flo` (`> 1.` cubic meters at [`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)); cancels $SA$ at [`res_pest.f90#L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L52) and `#L125` |
| $\phi$ | `1. - res_sed(ires)%bd / 2.65` | Input column [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) in `sediment.res` indexed by `ires` at [`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113) |
| $MW$ | `pestdb(ipest_db)%mol_wt` ($\text{g/mol}$) | Input column [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md) in `pesticide.pes` read at [`res_initial.f90#L113`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L113) |

### Changes from SWAT 2009

SWAT 2009 allowed diffusive mixing velocity to be entered directly in `.lwq` (`LKPST_MIX`) or estimated via Equation 8:4.2.14 (former SWAT 2009 Equation 8:4.2.13). SWAT+ computes `res_ob%aq_mix` during reservoir initialization from `pesticide.pes` `mol_wt` and `sediment.res` `bd` without the `69.35 / 365` factor or `-2/3` exponent, indexes `res_sed` by reservoir position `ires`, skips initialization for reservoirs with operational delays, uses signed `difus` in `res_pest` with donor-pool caps, and relies on the constant-overwritten benthic `fd2`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.2.4, Eqs. 8:4.2.12–8:4.2.13. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=587)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
