# Initialization of Soil Phosphorus Levels

Users may define the initial soluble (labile) phosphorus concentration and the humus carbon-to-phosphorus ratio for the soil layers at the beginning of the simulation. If the user does not supply a value, SWAT+ falls back on built-in defaults and derives the remaining phosphorus pools from them.

The concentration of solution phosphorus at the soil surface is set to a user-defined value, with a fallback of $5\ \text{mg}\,\text{kg}^{-1}$ soil. This concentration is representative of unmanaged land under native vegetation; about $25\ \text{mg}\,\text{kg}^{-1}$ soil in the plow layer is considered representative of cropland (Cope et al., 1981). Solution P decreases with depth through the same exponential attenuation factor used for nitrate in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md):

$$P_{\text{solution},ly} = C_{P,0}\, f_{\text{dep},ly} \qquad \text{3:2.1.1}$$

where:

* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $C_{P,0}$ is the surface solution P concentration ($\text{mg}\,\text{kg}^{-1}$), and
* $f_{\text{dep},ly}$ is the exponential depth attenuation factor for the layer (dimensionless).

The concentration of phosphorus in the active mineral pool is initialized to (Jones et al., 1984):

$$\text{minP}_{\text{act},ly} = P_{\text{solution},ly}\,\frac{1 - pai}{pai} \qquad \text{3:2.1.2}$$

where:

* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $pai$ is the phosphorus availability index (dimensionless).

By default, $pai$ is a single user-defined value; SWAT+ optionally replaces it with a layer-specific regression estimate (Vadas and White, 2010):

$$pai_{ly} = 0.43 - 0.045\,\ln(\text{clay}_{ly}) + 0.001\,P_{\text{solution},ly} - 0.035\,\text{orgC}_{ly} \qquad \text{3:2.1.3}$$

where:

* $pai_{ly}$ is the layer phosphorus availability index (dimensionless),
* $\text{clay}_{ly}$ is the clay content of layer $ly$ ($\%$),
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $\text{orgC}_{ly}$ is the soil organic carbon content of layer $ly$ ($\%$).

The concentration of phosphorus in the stable mineral pool is initialized to (Jones et al., 1984):

$$\text{minP}_{\text{sta},ly} = 4\,\text{minP}_{\text{act},ly} \qquad \text{3:2.1.4}$$

where:

* $\text{minP}_{\text{sta},ly}$ is the stable mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

In the optional dynamic model, the fixed factor $4$ is replaced by a ratio that declines with total inorganic P, following the regression from Sharpley et al. (2004) used by Vadas and White (2010):

$$ssp_{ly} = 25.044\left(\text{minP}_{\text{act},ly} + P_{\text{solution},ly}\right)^{-0.3833} \qquad \text{3:2.1.5}$$

where:

* $ssp_{ly}$ is the stable-to-(active + solution) P ratio of layer $ly$ (dimensionless),
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

$$\text{minP}_{\text{sta},ly} = ssp_{ly}\left(\text{minP}_{\text{act},ly} + P_{\text{solution},ly}\right) \qquad \text{3:2.1.6}$$

where:

* $\text{minP}_{\text{sta},ly}$ is the stable mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $ssp_{ly}$ is the stable-to-(active + solution) P ratio of layer $ly$ (dimensionless),
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

With static carbon, the organic phosphorus in soil humus is calculated from the organic carbon content and the humus carbon-to-phosphorus ratio:

$$\text{orgP}_{\text{hum},ly} = 10^{4}\,\frac{\text{orgC}_{ly}}{r_{\text{C:P}}} \qquad \text{3:2.1.7}$$

where:

* $\text{orgP}_{\text{hum},ly}$ is the humus organic phosphorus concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $\text{orgC}_{ly}$ is the soil organic carbon content of layer $ly$ ($\%$), and
* $r_{\text{C:P}}$ is the humus carbon-to-phosphorus ratio (dimensionless).

The humus phosphorus is divided between the active and stable organic pools in the same proportions as the humus carbon.

Fresh organic phosphorus in surface residue is set for each plant from its initial residue mass, assuming a carbon fraction of $0.42$ and a carbon-to-phosphorus ratio of $100$:

$$\text{orgP}_{\text{rsd,surf}} = \frac{0.42\, \text{rsd}_{\text{in}}}{100} = 0.0042\, \text{rsd}_{\text{in}} \qquad \text{3:2.1.8}$$

where:

* $\text{orgP}_{\text{rsd,surf}}$ is the phosphorus in the surface residue of a plant ($\text{kg P}\,\text{ha}^{-1}$), and
* $\text{rsd}_{\text{in}}$ is the initial surface residue of that plant ($\text{kg}\,\text{ha}^{-1}$).

The conversion of layer concentrations to mass per area ($\text{kg}\,\text{ha}^{-1}$) using bulk density and layer thickness is described in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md). The pools of this chapter are described in [Phosphorus Cycle](README.md); with the Century-based carbon option, the organic P pools are initialized as described in [Carbon](../../carbon/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solution P depth profile | 3:2.1.1 | Generalized from SWAT 2009. Multiplies `solt_db(isolt)%lab_p` (fallback `5.` when `<= 1.e-9`) by `dep_frac` and converts concentration to `kg P/ha` via `wt1`. |
| Active mineral P initialization | 3:2.1.2, 3:2.1.3 | Direct (default `sol_P_model == 0`) using `psp = hru(ihru)%nut%psp`; Modified (`sol_P_model == 1`) using the Vadas and White (2010) natural-log regression clamped to `[0.10, 0.7]`; see known implementation issues below. |
| Stable mineral P initialization | 3:2.1.4–3:2.1.6 | Direct (default `sol_P_model == 0`) with `4. * act`; Modified (`sol_P_model == 1`) using `ssp = 25.044 * (actp + solp)**(-0.3833)` clamped to `[1., 7.]`. |
| Humus organic P | 3:2.1.7 | Changed from SWAT 2009 (replaces SWAT 2009 Eq. 3:2.1.3). Divides active and stable humus carbon by `hum_c_p` when `cswat == 0`. |
| Surface residue organic P | 3:2.1.8 | Changed from SWAT 2009 (replaces SWAT 2009 Eq. 3:2.1.4). Computed per plant from `rsdin` as `0.42 * rsdin / 100.`. |
| Unit conversion | — | Owned by [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) (SWAT 2009 Eq. 3:2.1.5). |

Initial mineral phosphorus is computed in [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L66-L110) after nitrate initialization, with dynamic-model selection controlled by [`soil\_p`](../../../../introduction-1/basin-1/codes.bsn/soil_p.md) (`bsn_cc%sol_P_model`):

[`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L66-L110)

```fortran
        !set initial labile P pool
        if (solt_db(isolt)%lab_p > 1.e-9) then
          soil1(ihru)%mp(ly)%lab = solt_db(isolt)%lab_p * dep_frac
        else
          !! assume initial concentration of 5 mg/kg
          soil1(ihru)%mp(ly)%lab = 5. * dep_frac
        end if
        soil1(ihru)%mp(ly)%lab = soil1(ihru)%mp(ly)%lab * wt1   !! mg/kg => kg/ha

        !! set active mineral P pool based on dynamic PSP MJW
        if (bsn_cc%sol_P_model == 1) then
          !! Allow Dynamic PSP Ratio
          !! convert to concentration
          solp = soil1(ihru)%mp(ly)%lab / wt1
          !! PSP = -0.045*log (% clay) + 0.001*(Solution P, mg kg-1) - 0.035*(% Organic C) + 0.43
          if (soil(ihru)%phys(ly)%clay > 0.) then
            psp = -0.045 * log(soil(ihru)%phys(ly)%clay) + (0.001 * solp)
            psp = psp - (0.035 * soil1(ihru)%cbn(ly)) + 0.43
          endif
          !! Limit PSP range
          if (psp < .10) then
            psp = 0.10
          else if (psp > 0.7) then
            psp = 0.7
          end if
        else
          psp = hru(ihru)%nut%psp
        end if
        soil1(ihru)%mp(ly)%act = soil1(ihru)%mp(ly)%lab * (1. - psp) / psp

        !! Set Stable pool based on dynamic coefficient
        if (bsn_cc%sol_P_model == 1) then  !! From White et al 2009
          !! convert to concentration for ssp calculation
          actp = soil1(ihru)%mp(ly)%act / wt1
          solp = soil1(ihru)%mp(ly)%lab / wt1
          !! estimate Total Mineral P in this soil based on data from sharpley 2004
          ssp = 25.044 * (actp + solp)** (-0.3833)
          !!limit SSP Range
          if (ssp > 7.) ssp = 7.
          if (ssp < 1.) ssp = 1.
          soil1(ihru)%mp(ly)%sta = ssp * (soil1(ihru)%mp(ly)%act + soil1(ihru)%mp(ly)%lab)
        else
          !! the original code
          soil1(ihru)%mp(ly)%sta = 4. * soil1(ihru)%mp(ly)%act
        end if
```

In the dynamic branch (`bsn_cc%sol_P_model == 1`), local `psp` is initialized to `0.` at [`soil_nutcarb_init.f90#L29`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L29) and the regression is evaluated only when `clay > 0.`. In the static branch, `hru(ihru)%nut%psp` is copied from `bsn_prm%psp` during `proc_hru` ([`hrudb_init.f90#L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L32)).

In static-carbon mode, humus organic P is set for the active and stable pools in:

[`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L133-L143)

```fortran
          !initialize active humus pool
          soil1(ihru)%hact(ly)%m = frac_hum_active * soil1(ihru)%tot(ly)%m
          soil1(ihru)%hact(ly)%c = frac_hum_active * soil1(ihru)%tot(ly)%c
          soil1(ihru)%hact(ly)%n = soil1(ihru)%hact(ly)%c / solt_db(isolt)%hum_c_n
          soil1(ihru)%hact(ly)%p = soil1(ihru)%hact(ly)%c / solt_db(isolt)%hum_c_p

          !initialize stable humus pool
          soil1(ihru)%hsta(ly)%m = (1. - frac_hum_active) * soil1(ihru)%tot(ly)%m
          soil1(ihru)%hsta(ly)%c = (1. - frac_hum_active) * soil1(ihru)%tot(ly)%c
          soil1(ihru)%hsta(ly)%n = soil1(ihru)%hsta(ly)%c / solt_db(isolt)%hum_c_n
          soil1(ihru)%hsta(ly)%p = soil1(ihru)%hsta(ly)%c / solt_db(isolt)%hum_c_p
```

Surface residue P is set for each plant in the community from the initial residue in [`plant.ini`](../../../../introduction-1/landuse-and-management/plant.ini/README.md):

[`plant_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L136-L139)

```fortran
          pl_mass(j)%abg_rsd(ipl)%m = pl_mass(j)%abg_rsd(ipl)%m + pcomdb(icom)%pl(ipl)%rsdin
          pl_mass(j)%abg_rsd(ipl)%c = pl_mass(j)%abg_rsd(ipl)%c + 0.42 * pcomdb(icom)%pl(ipl)%rsdin
          pl_mass(j)%abg_rsd(ipl)%n = pl_mass(j)%abg_rsd(ipl)%n + 0.42 * pcomdb(icom)%pl(ipl)%rsdin / 10.
          pl_mass(j)%abg_rsd(ipl)%p = pl_mass(j)%abg_rsd(ipl)%p + 0.42 * pcomdb(icom)%pl(ipl)%rsdin / 100.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{P,0}$ | `solt_db(isolt)%lab_p` | [`lab\_p`](../../../../introduction-1/soils/nutrients.sol/lab_p.md) in `nutrients.sol` ($\text{mg}\,\text{kg}^{-1}$, fallback `5.` when `<= 1.e-9`) |
| $f_{\text{dep},ly}$ | `dep_frac` | Exponential depth attenuation using [`exp\_co`](../../../../introduction-1/soils/nutrients.sol/exp_co.md) in `nutrients.sol`; owned by [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) |
| $P_{\text{solution},ly}$ | `solp` (`soil1(ihru)%mp(ly)%lab / wt1`) | Solution P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%lab` stored in $\text{kg P}\,\text{ha}^{-1}$ using `wt1 = conv_wt`) |
| $pai$ | `hru(ihru)%nut%psp` | Copied from `bsn_prm%psp` ([`p\_avail`](../../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn`, default `0.40`; calibratable via `psp_h`) |
| $pai_{ly}$ | `psp` (dynamic branch) | Daily/initial regression with constants `-0.045`, `0.001`, `-0.035`, `0.43`, clamped to `[0.10, 0.7]` |
| $\text{clay}_{ly}$ | `soil(ihru)%phys(ly)%clay` | [`clay`](../../../../introduction-1/soils/soils.sol/clay.md) in `soils.sol` ($\%$) |
| $\text{orgC}_{ly}$ | `soil1(ihru)%cbn(ly)` | [`carbon`](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` ($\%$, floored at `0.001%`) |
| $\text{orgP}_{\text{hum},ly}$, $r_{\text{C:P}}$ | `hact(ly)%p + hsta(ly)%p`, `solt_db(isolt)%hum_c_p` | [`hum\_c\_p`](../../../../introduction-1/soils/nutrients.sol/hum_c_p.md) in `nutrients.sol` (default `80`) |
| $\text{orgP}_{\text{rsd,surf}}$, $\text{rsd}_{\text{in}}$ | `pl_mass(j)%abg_rsd(ipl)%p`, `pcomdb(icom)%pl(ipl)%rsdin` | [`rsd_init`](../../../../introduction-1/landuse-and-management/plant.ini/rsd_init.md) in `plant.ini` |
| $\text{minP}_{\text{act},ly}$ | `actp` (`soil1(ihru)%mp(ly)%act / wt1`) | Active mineral P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%act` stored in $\text{kg P}\,\text{ha}^{-1}$) |
| $ssp_{ly}$ | `ssp` (dynamic branch) | Regression with constants `25.044`, `-0.3833`, clamped to `[1., 7.]` |
| $\text{minP}_{\text{sta},ly}$ | `soil1(ihru)%mp(ly)%sta / wt1` | Stable mineral P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%sta` stored in $\text{kg P}\,\text{ha}^{-1}$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Zero-clay layers reuse another layer's index:** With the dynamic model, [`soil_nutcarb_init.f90#L81-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L81-L84) skips the regression when `clay <= 0.`, so `psp` keeps the previous value (or `0.`, raised to `0.10`, for the first layer calculated) (from source reading).
* **Initial phosphorus calibration is overwritten:** `proc_cal` runs before `soil_nutcarb_init` ([`main.f90.in#L121-L127`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121-L127)), which sets `mp%lab`, `hact%p`, and `hsta%p` again. The `lab_p` ([`cal_parm_select.f90#L1128-L1131`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L1128-L1131)) and `hum_c_p` ([`cal_parm_select.f90#L1138-L1141`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L1138-L1141)) changes are therefore lost; both also loop over `jj` while indexing `ly`, and `hum_c_p` changes only `hact%p` (from source reading).

</details>

### Changes from SWAT 2009

* Initial solution phosphorus decreases with depth instead of being uniform.
* Humus phosphorus comes from a humus C:P ratio (default 80) instead of an N:P ratio of $8:1$.
* The dynamic option calculates the availability index and the stable-pool ratio for each layer.
* Surface residue phosphorus is set for each plant from its initial residue (carbon fraction $0.42$, C:P of 100) instead of $0.03\%$ of the residue in the top soil layer.

### Related literature

* Cope, J. T., C. E. Evans, and H. C. Williams. (1981). Soil test fertility recommendations for Alabama crops. *Alabama Agric. Station Circular*, No. 251.
* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.1.1, Eqs. 3:2.1.1–3:2.1.5, pp. 208–210. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=232)
* Sharpley, A. N., R. W. McDowell, and P. J. A. Kleinman. (2004). Amounts, forms, and solubility of phosphorus in soils receiving manure. *Soil Science Society of America Journal*, 68(6), 2048–2057.
* Vadas, P. A., and M. J. White. (2010). Validating soil phosphorus routines in the SWAT model. *Transactions of the ASABE*, 53(5), 1469–1476.
