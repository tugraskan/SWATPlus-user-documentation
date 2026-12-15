# Initialization of Soil Phosphorus Levels

Users may define the initial soluble (labile) phosphorus concentration and the humus carbon-to-phosphorus ratio for the soil layers at the beginning of the simulation. If the user does not supply a value, SWAT+ falls back on built-in defaults and derives the remaining phosphorus pools from them.

The concentration of solution phosphorus at the soil surface is set to a user-defined value, with a fallback of 5 mg/kg soil. This concentration is representative of unmanaged land under native vegetation; about 25 mg/kg soil in the plow layer is considered representative of cropland (Cope et al., 1981). Solution P decreases with depth through the same exponential attenuation factor used for nitrate in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md):

$$P_{solution,ly}=C_{P,0}\,f_{dep,ly}$$

where $P_{solution,ly}$ is the solution P concentration of layer $ly$ (mg/kg), $C_{P,0}$ is the surface solution P concentration (mg/kg), and $f_{dep,ly}$ is the dimensionless depth attenuation factor for the layer.

The concentration of phosphorus in the active mineral pool is initialized to (Jones et al., 1984):

$$minP_{act,ly}=P_{solution,ly}\,\frac{1-pai}{pai} \qquad \text{3:2.1.1}$$

where $minP_{act,ly}$ is the active mineral P concentration (mg/kg), $P_{solution,ly}$ is the solution P concentration (mg/kg), and $pai$ is the phosphorus availability index (dimensionless). By default $pai$ is a single user-defined value; SWAT+ optionally replaces it with a layer-specific regression estimate (Vadas and White, 2010):

$$pai_{ly}=0.43-0.045\,\ln(clay_{ly})+0.001\,P_{solution,ly}-0.035\,orgC_{ly}$$

where $pai_{ly}$ is the layer availability index (dimensionless), $clay_{ly}$ is the clay content (%), $P_{solution,ly}$ is the solution P concentration (mg/kg), and $orgC_{ly}$ is the soil organic carbon content (%).

The concentration of phosphorus in the stable mineral pool is initialized to (Jones et al., 1984):

$$minP_{sta,ly}=4\,minP_{act,ly} \qquad \text{3:2.1.2}$$

where $minP_{sta,ly}$ is the stable mineral P concentration (mg/kg) and $minP_{act,ly}$ is the active mineral P concentration (mg/kg). In the optional dynamic model, the fixed factor 4 is replaced by a ratio that declines with total inorganic P, following the regression from Sharpley et al. (2004) used by Vadas and White (2010):

$$ssp_{ly}=25.044\,\left(minP_{act,ly}+P_{solution,ly}\right)^{-0.3833}$$

$$minP_{sta,ly}=ssp_{ly}\left(minP_{act,ly}+P_{solution,ly}\right)$$

where $ssp_{ly}$ is the stable-to-(active + solution) P ratio (dimensionless), and the pool concentrations are in mg/kg.

Organic phosphorus in the humus pools is obtained from the humus carbon and a user-specified humus C:P ratio rather than from a fixed N:P ratio, and the fresh organic phosphorus in surface residue is set from the initial residue mass assuming a carbon fraction and C:P ratio; both are documented in [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md), as is the conversion of layer concentrations to areal mass (kg/ha) using bulk density and layer thickness. The pools of this chapter are described in [Phosphorus Cycle](README.md); with the Century-based carbon option, the organic P pools are initialized as described in [Carbon](../../carbon/README.md).

### Source Code Implementation

**Classification: Modified.** Equations 3:2.1.1 and 3:2.1.2 are retained for the default soil P model. SWAT+ adds a depth-attenuated solution P, and an optional dynamic availability-index and stable-pool model selected by [soil\_p](../../../../introduction-1/basin-1/codes.bsn/soil_p.md) = 1. The legacy humic organic P equation (3:2.1.3), fresh P equation (3:2.1.4) and unit conversion (3:2.1.5) are owned by [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) in current SWAT+ form.

| Process / Equation | Relationship to current SWAT+ code |
| --- | --- |
| Solution P profile | **Generalized** — surface value `lab_p` (fallback `5.` when `<= 1.e-9`) multiplied by `dep_frac` and converted to kg/ha. |
| **3:2.1.1** (Active mineral P) | **Direct (default)** — `act = lab * (1 - psp) / psp` with `psp = hru(ihru)%nut%psp`. **Modified (`sol_P_model == 1`)** — `psp` from the regression, using the natural logarithm, clamped to `[0.10, 0.70]`. |
| **3:2.1.2** (Stable mineral P) | **Direct (default)** — `sta = 4. * act`. **Modified (`sol_P_model == 1`)** — `ssp = 25.044 * (actp + solp)**(-0.3833)` clamped to `[1., 7.]`. |

Initial mineral phosphorus is set in [`soil_nutcarb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L66-L110):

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

In the dynamic branch the regression is evaluated only when the clay content is positive; for a layer with zero clay, `psp` keeps the value from the previous layer (or its initial value of zero, which the clamp raises to `0.10`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $C_{P,0}$ | `solt_db(isolt)%lab_p` (fallback `5.` if `<= 1.e-9`) | [`lab\_p`](../../../../introduction-1/soils/nutrients.sol/lab_p.md) in `nutrients.sol` (mg/kg) |
| $f_{dep,ly}$ | `dep_frac = exp(-exp_co * d)` | [`exp\_co`](../../../../introduction-1/soils/nutrients.sol/exp_co.md) in `nutrients.sol`; owned by [3:1.1.1](../../chapter-3-1-nitrogen/3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md) |
| $P_{solution,ly}$ | `soil1(ihru)%mp(ly)%lab` (kg/ha; `solp` = `lab / wt1` in mg/kg) | Derived from `lab_p` |
| $pai$ | `hru(ihru)%nut%psp` (copied from `bsn_prm%psp`, default `0.40`) | [`p\_avail`](../../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn` |
| $pai_{ly}$ | local `psp` (dynamic branch) | Regression with fixed constants `-0.045`, `0.001`, `-0.035`, `0.43`; selected by [`soil\_p`](../../../../introduction-1/basin-1/codes.bsn/soil_p.md) |
| $clay_{ly}$ | `soil(ihru)%phys(ly)%clay` | [`clay`](../../../../introduction-1/soils/soils.sol/clay.md) in `soils.sol` (%) |
| $orgC_{ly}$ | `soil1(ihru)%cbn(ly)` | [`carbon`](../../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` (%, floored at `0.001`) |
| $minP_{act,ly}$, $minP_{sta,ly}$ | `soil1(ihru)%mp(ly)%act`, `%sta` (kg/ha) | Derived pools |
| $ssp_{ly}$ | local `ssp` | Fixed constants `25.044`, `-0.3833`; clamp `[1., 7.]` |

### Changes from SWAT 2009

* SWAT 2009 read initial solution and humic organic P (`SOL_SOLP`, `SOL_ORGP`) from the `.chm` file, with `SOL_ORGP` computed from an 8:1 N:P ratio when absent. SWAT+ reads `lab_p`, `exp_co` and `hum_c_p` (default 80) from `nutrients.sol`, and the surface solution P decays exponentially with depth.
* The availability index `PSP` is read from the basin parameters rather than the `.bsn` file, and an optional dynamic regression for `psp` and the stable-pool ratio is available.
* Fresh organic P in surface residue is set per plant from the initial residue in `plant.ini` (0.42 carbon fraction, C:P of 100) rather than 0.03% of residue in the top 10 mm.

### Related literature

* Neitsch et al. (2011), Section 3:2.1, give the SWAT 2009 initialization of solution, active and stable mineral P (3:2.1.1, 3:2.1.2) and humic and fresh organic P (3:2.1.3–3:2.1.5).
* Jones et al. (1984) and Sharpley et al. (1984) describe the availability-index and stable-pool approach; Vadas and White (2010) and Sharpley et al. (2004) form the basis of the dynamic regressions.
