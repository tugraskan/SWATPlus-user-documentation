# Initialization of Soil Phosphorus Levels

Users may define the initial soluble (labile) phosphorus concentration and the humus carbon-to-phosphorus ratio for the soil layers at the beginning of the simulation. If the user does not supply a value, SWAT+ falls back on built-in defaults and derives the remaining phosphorus pools from them.

The concentration of solution phosphorus at the soil surface is set to a user-defined value, with a fallback of $5\ \text{mg}\,\text{kg}^{-1}$ soil. This concentration is representative of unmanaged land under native vegetation; about $25\ \text{mg}\,\text{kg}^{-1}$ soil in the plow layer is considered representative of cropland (Cope et al., 1981). Solution P decreases with depth through the same exponential attenuation factor used for nitrate in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md):

$$P_{\text{solution},ly} = C_{P,0}\, f_{\text{dep},ly}$$

where:

* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $C_{P,0}$ is the surface solution P concentration ($\text{mg}\,\text{kg}^{-1}$), and
* $f_{\text{dep},ly}$ is the exponential depth attenuation factor for the layer (dimensionless).

The concentration of phosphorus in the active mineral pool is initialized to (Jones et al., 1984):

$$\text{minP}_{\text{act},ly} = P_{\text{solution},ly}\,\frac{1 - pai}{pai} \qquad \text{3:2.1.1}$$

where:

* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $pai$ is the phosphorus availability index (dimensionless).

By default, $pai$ is a single user-defined value; SWAT+ optionally replaces it with a layer-specific regression estimate (Vadas and White, 2010):

$$pai_{ly} = 0.43 - 0.045\,\ln(\text{clay}_{ly}) + 0.001\,P_{\text{solution},ly} - 0.035\,\text{orgC}_{ly}$$

where:

* $pai_{ly}$ is the layer phosphorus availability index (dimensionless),
* $\text{clay}_{ly}$ is the clay content of layer $ly$ ($\%$),
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $\text{orgC}_{ly}$ is the soil organic carbon content of layer $ly$ ($\%$).

The concentration of phosphorus in the stable mineral pool is initialized to (Jones et al., 1984):

$$\text{minP}_{\text{sta},ly} = 4\,\text{minP}_{\text{act},ly} \qquad \text{3:2.1.2}$$

where:

* $\text{minP}_{\text{sta},ly}$ is the stable mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

In the optional dynamic model, the fixed factor $4$ is replaced by a ratio that declines with total inorganic P, following the regression from Sharpley et al. (2004) used by Vadas and White (2010):

$$ssp_{ly} = 25.044\left(\text{minP}_{\text{act},ly} + P_{\text{solution},ly}\right)^{-0.3833}$$

where:

* $ssp_{ly}$ is the stable-to-(active + solution) P ratio of layer $ly$ (dimensionless),
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

$$\text{minP}_{\text{sta},ly} = ssp_{ly}\left(\text{minP}_{\text{act},ly} + P_{\text{solution},ly}\right)$$

where:

* $\text{minP}_{\text{sta},ly}$ is the stable mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$),
* $ssp_{ly}$ is the stable-to-(active + solution) P ratio of layer $ly$ (dimensionless),
* $\text{minP}_{\text{act},ly}$ is the active mineral P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$), and
* $P_{\text{solution},ly}$ is the solution P concentration of layer $ly$ ($\text{mg}\,\text{kg}^{-1}$).

Organic phosphorus in the humus pools is obtained from humus carbon and a user-specified humus C:P ratio rather than from a fixed N:P ratio, and fresh organic phosphorus in surface residue is set from the initial residue mass assuming a carbon fraction and C:P ratio; both are documented in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md), as is the conversion of layer concentrations to areal mass ($\text{kg}\,\text{ha}^{-1}$) using bulk density and layer thickness. The pools of this chapter are described in [Phosphorus Cycle](README.md); with the Century-based carbon option, the organic P pools are initialized as described in [Carbon](../../carbon/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solution P depth profile | — | Generalized from SWAT 2009. Multiplies `solt_db(isolt)%lab_p` (fallback `5.` when `<= 1.e-9`) by `dep_frac` and converts concentration to `kg P/ha` via `wt1`. |
| Active mineral P initialization | 3:2.1.1 | Direct (default `sol_P_model == 0`) using `psp = hru(ihru)%nut%psp`; Modified (`sol_P_model == 1`) using the Vadas and White (2010) natural-log regression clamped to `[0.10, 0.7]`. |
| Stable mineral P initialization | 3:2.1.2 | Direct (default `sol_P_model == 0`) with `4. * act`; Modified (`sol_P_model == 1`) using `ssp = 25.044 * (actp + solp)**(-0.3833)` clamped to `[1., 7.]`. |
| Organic P and unit conversion | — | Relocated to [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) (superseding SWAT 2009 Eqs. 3:2.1.3–3:2.1.5). |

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

In the dynamic branch (`bsn_cc%sol_P_model == 1`), local `psp` is initialized to `0.` at [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L29) and the regression is evaluated only when `clay > 0.`; for a zero-clay layer, `psp` retains the previous layer's value (or `0.` clamped up to `0.10` on layer 1). In the static branch, `hru(ihru)%nut%psp` is copied from `bsn_prm%psp` during `proc_hru` ([`hrudb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L32)) before `proc_cal` ([`main.f90.in`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L71), [`main.f90.in`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)), so basin calibration of `psp` ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L420-L422)) does not update `hru(:)%nut%psp`; only HRU-level `psp_h` ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L362-L364)) affects `soil_nutcarb_init` ([`main.f90.in`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L126)). Likewise, calibrating `lab_p` ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L1128-L1131), which also loops over `jj` while indexing `ly`) runs in `proc_cal` before `soil_nutcarb_init` overwrites `mp(ly)%lab`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{P,0}$ | `solt_db(isolt)%lab_p` | [`lab\_p`](../../../../introduction-1/soils/nutrients.sol/lab_p.md) in `nutrients.sol` ($\text{mg}\,\text{kg}^{-1}$, fallback `5.` when `<= 1.e-9`) |
| $f_{\text{dep},ly}$ | `dep_frac` | Exponential depth attenuation using [`exp\_co`](../../../../introduction-1/soils/nutrients.sol/exp_co.md) in `nutrients.sol`; owned by [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) |
| $P_{\text{solution},ly}$ | `solp` (`soil1(ihru)%mp(ly)%lab / wt1`) | Solution P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%lab` stored in $\text{kg P}\,\text{ha}^{-1}$ using `wt1 = conv_wt`) |
| $pai$ | `hru(ihru)%nut%psp` | Copied from `bsn_prm%psp` ([`p\_avail`](../../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn`, default `0.40`; calibratable via `psp_h`) |
| $pai_{ly}$ | `psp` (dynamic branch) | Daily/initial regression with constants `-0.045`, `0.001`, `-0.035`, `0.43`, clamped to `[0.10, 0.7]` |
| $\text{clay}_{ly}$ | `soil(ihru)%phys(ly)%clay` | [`clay`](../../../../introduction-1/soils/soils.sol/clay.md) in `soils.sol` ($\%$) |
| $\text{orgC}_{ly}$ | `soil1(ihru)%cbn(ly)` | [`carbon`](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` ($\%$, floored at `0.001%`) |
| $\text{minP}_{\text{act},ly}$ | `actp` (`soil1(ihru)%mp(ly)%act / wt1`) | Active mineral P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%act` stored in $\text{kg P}\,\text{ha}^{-1}$) |
| $ssp_{ly}$ | `ssp` (dynamic branch) | Regression with constants `25.044`, `-0.3833`, clamped to `[1., 7.]` |
| $\text{minP}_{\text{sta},ly}$ | `soil1(ihru)%mp(ly)%sta / wt1` | Stable mineral P concentration ($\text{mg}\,\text{kg}^{-1}$; `mp(ly)%sta` stored in $\text{kg P}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* SWAT 2009 read initial solution and humic organic P (`SOL_SOLP`, `SOL_ORGP`) from `.chm`, with `SOL_ORGP` computed from an $8:1$ N:P ratio when absent. SWAT+ reads `lab_p`, `exp_co`, and `hum_c_p` (default `80`) from `nutrients.sol`, and surface solution P decays exponentially with depth.
* The availability index `psp` is read from `parameters.bsn` (`p_avail`) rather than `.bsn`, and an optional dynamic regression (`soil_p = 1`) computes layer-specific `psp` and stable-pool ratio `ssp`.
* Fresh organic P in surface residue is initialized per plant from initial residue in `plant.ini` ($0.42$ carbon fraction, C:P of $100$) rather than $0.03\%$ of residue in the top $10\ \text{mm}$ soil layer.

### Related literature

* Cope, J. T., C. E. Evans, and H. C. Williams. (1981). Soil test fertility recommendations for Alabama crops. *Alabama Agric. Station Circular*, No. 251.
* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.1, Eqs. 3:2.1.1–3:2.1.5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model. II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48, 805–809.
* Sharpley, A. N., R. W. McDowell, and P. J. A. Kleinman. (2004). Amounts, forms, and solubility of phosphorus in soils receiving manure. *Soil Science Society of America Journal*, 68(6), 2048–2057.
* Vadas, P. A., and M. J. White. (2010). Validating soil phosphorus routines in the SWAT model. *Transactions of the ASABE*, 53(5), 1469–1476.
