# Nutrient Transformations

When calculating nutrient transformations in a water body, SWAT+ assumes the system is completely mixed: incoming nutrients are instantaneously distributed throughout the stored water volume, ignoring thermal stratification and epilimnetic phytoplankton gradients. Nutrient transformations are limited to removal from the water column by settling, without modeling kinetic reactions among inorganic nitrogen pools (nitrate, nitrite, and ammonium).

Before settling is applied, SWAT+ computes the mixed concentration of each nutrient group from its stored mass and active water volume:

$$
c_p = \frac{1000\,M_p}{V} \qquad \text{8:3.1.1}
$$

where:

- $c_p$ is the pre-settling concentration of nutrient group $p$ ($\text{mg/L}$), evaluated separately for organic nitrogen, sediment-bound phosphorus, combined soluble inorganic nitrogen (nitrate, ammonium, and nitrite), and soluble phosphorus.
- $M_p$ is the stored mass of nutrient group $p$ entering the settling calculation ($\text{kg}$).
- $V$ is the active water volume in the water body ($\text{m}^3$).
- $1000$ converts kilograms per cubic meter to milligrams per liter.

Settling occurs only when a pool's concentration exceeds its minimum settling threshold. SWAT+ computes a daily concentration-excess removal factor adjusted for daily mean air temperature. The result is used directly as a daily fraction, limited to between 0 and 1.

$$
f_{\text{stl},p} = (c_p - c_{\min,p})\,k_{20,p}\,\theta_p^{(T_{\text{ave}} - 20)} \qquad \text{8:3.1.2}
$$

where:

- $f_{\text{stl},p}$ is the value used as the daily fractional removal for nutrient group $p$.
- $c_p$ is the pre-settling concentration of nutrient group $p$ ($\text{mg/L}$).
- $c_{\min,p}$ is the minimum concentration threshold below which settling stops ($\text{mg/L}$), specified separately for nitrogen and phosphorus.
- $k_{20,p}$ is the daily base removal rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$, converted from annual input by dividing by 365); organic nitrogen and sediment-bound phosphorus switch between a mid-year period rate and an off-season rate, whereas soluble nitrogen and soluble phosphorus each use a single year-round rate.
- $\theta_p$ is the temperature adjustment coefficient (dimensionless), specified separately for nitrogen and phosphorus.
- $T_{\text{ave}}$ is the daily mean air temperature ($^\circ\text{C}$).

For particulate pools (organic nitrogen and sediment-bound phosphorus), the daily removal factor is applied directly to stored mass:

$$
M_{p,\text{after}} = M_p\,(1 - f_{\text{stl},p}) \qquad \text{8:3.1.3}
$$

where:

- $M_{p,\text{after}}$ is the post-settling mass of particulate pool $p$ ($\text{kg}$).
- $M_p$ is the pre-settling mass of particulate pool $p$ ($\text{kg}$).
- $f_{\text{stl},p}$ is the daily fractional removal factor for pool $p$ (dimensionless).

For soluble pools (nitrate, ammonium, nitrite, and soluble phosphorus), the removal factor is scaled by a soluble settling fraction before updating stored mass:

$$
M_{p,\text{after}} = M_p\,(1 - \alpha_{\text{sol},p}\,f_{\text{stl},p}) \qquad \text{8:3.1.4}
$$

where:

- $M_{p,\text{after}}$ is the post-settling mass of soluble pool $p$ ($\text{kg}$).
- $M_p$ is the pre-settling mass of soluble pool $p$ ($\text{kg}$).
- $\alpha_{\text{sol},p}$ is the soluble settling fraction (dimensionless, defaulting to 0.2).
- $f_{\text{stl},p}$ is the daily fractional removal factor for the corresponding soluble nitrogen or soluble phosphorus group (dimensionless).

After settling updates are applied, outflow nutrient masses are partitioned proportionally with outflow volume as described in [Total Balance](total-balance.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Mixed pool concentration | 8:3.1.1 | Direct in `res_nutrient` using post-water-balance `wbody%flo` (skipped and zeroed when `wbody%flo < 1.e-6`; pool masses `< 1.e-30` snapped to `0.`) |
| Temperature-adjusted removal factor | 8:3.1.2 | Clamped to `[0., 1.]` in `res_nutrient` via `Theta`; negative rates cannot generate internal nutrient release; see known implementation issues below |
| Particulate nutrient settling | 8:3.1.3 | Direct in `res_nutrient` for `wbody%orgn` and `wbody%sedp` |
| Soluble nutrient settling | 8:3.1.4 | Direct in `res_nutrient` for `wbody%solp`, `wbody%no3`, `wbody%nh3`, and `wbody%no2` |

Before entering settling calculations, [`res_nutrient.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L35-L38) zeroes `wbody = resz` and returns whenever `wbody%flo < 1.e-6` m³, and [`res_nutrient.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L50-L56) snaps pool masses below `1.e-30` kg to `0.` to prevent denormal underflow. Because [`res_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L168-L214) calls `res_nutrient(iob)` after precipitation, outflow, evaporation, seepage, and surface-area updates (on both decision-table and `ctbl_*` branches), and [`wetland_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L75-L213) calls `res_nutrient(j)` after evaporation, rainfall, irrigation, seepage, and outflow deductions, `wbody%flo` represents post-water-balance storage in both callers.

Seasonal settling period boundaries are set by [`mid_start`](../../../introduction-1/reservoirs/nutrients.res/mid_start.md) (`ires1`) and [`mid_end`](../../../introduction-1/reservoirs/nutrients.res/mid_end.md) (`ires2`) in [`nutrients.res`](../../../introduction-1/reservoirs/nutrients.res/README.md). `res_nutrient` selects seasonal rates, evaluates concentrations and `[0., 1.]`-clamped removal factors, and updates all six nutrient pools:

[res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L58-L98)

```fortran
      !! if reservoir volume greater than 1 m^3, perform nutrient calculations
      if (time%mo >= wbody_prm%nut%ires1 .and. time%mo <= wbody_prm%nut%ires2) then
        nsetlr = wbody_prm%nut%nsetlr1
        psetlr = wbody_prm%nut%psetlr1
      else
        nsetlr = wbody_prm%nut%nsetlr2
        psetlr = wbody_prm%nut%psetlr2
      endif
      nsolr = wbody_prm%nut%nsolr
      psolr = wbody_prm%nut%psolr

      !! n and p concentrations kg/m3 * kg/1000 t * 1000000 ppp = 1000
      conc_n = 1000. * wbody%orgn / wbody%flo
      conc_p = 1000. * wbody%sedp / wbody%flo
      conc_soln = 1000. * (wbody%no3 + wbody%nh3 + wbody%no2) / wbody%flo
      conc_solp = 1000. * wbody%solp / wbody%flo

      !! new inputs thetn, thetap, conc_pmin, conc_nmin
      !! Ikenberry wetland eqs modified - not function of area - fraction of difference in concentrations
      iwst = ob(iob)%wst
      nitrok = (conc_n - wbody_prm%nut%conc_nmin) * Theta(nsetlr, wbody_prm%nut%theta_n, wst(iwst)%weat%tave)
      nitrok = amin1 (nitrok, 1.)
      nitrok = max (nitrok, 0.)
      phosk = (conc_p - wbody_prm%nut%conc_pmin) * Theta(psetlr, wbody_prm%nut%theta_p, wst(iwst)%weat%tave)
      phosk = amin1 (phosk, 1.)
      phosk = max (phosk, 0.)
      nitrosolk = (conc_soln - wbody_prm%nut%conc_nmin) * Theta(nsolr, wbody_prm%nut%theta_n, wst(iwst)%weat%tave)
      nitrosolk = amin1 (nitrosolk, 1.)
      nitrosolk = max (nitrosolk, 0.)
      phossolk = (conc_solp - wbody_prm%nut%conc_pmin) * Theta(psolr, wbody_prm%nut%theta_p, wst(iwst)%weat%tave)
      phossolk = amin1 (phossolk, 1.)
      phossolk = max (phossolk, 0.)

      !! remove nutrients from reservoir by settling - exclude soluble nutrients
      !! other part of equation 29.1.3 in SWAT manual
      wbody%solp = wbody%solp * (1. - phossolk * wbody_prm%solp_stl_fr)
      wbody%sedp = wbody%sedp * (1. - phosk)
      wbody%orgn = wbody%orgn * (1. - nitrok)
      wbody%no3 = wbody%no3 * (1. - nitrosolk * wbody_prm%soln_stl_fr)
      wbody%nh3 = wbody%nh3 * (1. - nitrosolk * wbody_prm%soln_stl_fr)
      wbody%no2 = wbody%no2 * (1. - nitrosolk * wbody_prm%soln_stl_fr)
```

Temperature adjustment is evaluated by `theta`:

[theta.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/theta.f90#L17)

```fortran
      theta = r20 * thk ** (tmp - 20.)
```

At input time, `res_read_nut` divides all six annual rate inputs by `365.` (note that the `chla_co` and `secchi_co` columns in `nutrients.res` map to `nsolr` and `psolr`):

[res_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_nut.f90#L64-L71)

```fortran
      do ires = 1, imax
        res_nut(ires)%psetlr1 = res_nut(ires)%psetlr1 / 365.         !m/yr -> m/day
        res_nut(ires)%psetlr2 = res_nut(ires)%psetlr2 / 365.
        res_nut(ires)%nsetlr1 = res_nut(ires)%nsetlr1 / 365.
        res_nut(ires)%nsetlr2 = res_nut(ires)%nsetlr2 / 365.
        res_nut(ires)%nsolr = res_nut(ires)%nsolr / 365.
        res_nut(ires)%psolr = res_nut(ires)%psolr / 365.
      end do
```

Default soluble settling fractions `soln_stl_fr = 0.2` and `solp_stl_fr = 0.2` are assigned at initialization in [`res_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L145-L146) and [`wet_initial.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L102-L103). For reservoirs, [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L838-L842) allows calibrating `soln_stl_fr` and `solp_stl_fr`, and [`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L892-L914) allows calibrating `psetlr1`, `psetlr2`, `nsetlr1`, `nsetlr2`, `nsolr`, and `psolr` directly (without re-dividing by `365.`). Because `nitrok`, `phosk`, `nitrosolk`, and `phossolk` are clamped to `[0., 1.]`, negative rate inputs cannot produce internal nutrient release.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Mixed pool concentration $c_p$ | `conc_n`, `conc_p`, `conc_soln`, `conc_solp` | `1000. * wbody%... / wbody%flo` in `res_nutrient` (mg/L) |
| Pre-settling pool mass $M_p$ | `wbody%orgn`, `wbody%sedp`, `wbody%no3` + `wbody%nh3` + `wbody%no2`, `wbody%solp` | Stored nutrient mass at `res_nutrient` entry (kg) |
| Active water volume $V$ | `wbody%flo` | Post-water-balance reservoir or wetland storage ($\text{m}^3$) |
| Daily removal factor $f_{\text{stl},p}$ | `nitrok`, `phosk`, `nitrosolk`, `phossolk` | Clamped to `[0., 1.]` in `res_nutrient` |
| Minimum concentration threshold $c_{\min,p}$ | `wbody_prm%nut%conc_nmin`, `conc_pmin` | [`n_min_stl`](../../../introduction-1/reservoirs/nutrients.res/n_min_stl.md), [`p_min_stl`](../../../introduction-1/reservoirs/nutrients.res/p_min_stl.md) in `nutrients.res` (mg/L) |
| Daily base rate $k_{20,p}$ | `nsetlr` (`nsetlr1`/`nsetlr2`), `psetlr` (`psetlr1`/`psetlr2`), `nsolr`, `psolr` | [`mid_n_stl`](../../../introduction-1/reservoirs/nutrients.res/mid_n_stl.md), [`n_stl`](../../../introduction-1/reservoirs/nutrients.res/n_stl.md), [`mid_p_stl`](../../../introduction-1/reservoirs/nutrients.res/mid_p_stl.md), [`p_stl`](../../../introduction-1/reservoirs/nutrients.res/p_stl.md), [`chla_co`](../../../introduction-1/reservoirs/nutrients.res/chla_co.md), [`secchi_co`](../../../introduction-1/reservoirs/nutrients.res/secchi_co.md) divided by `365.` in `res_read_nut` ($\text{day}^{-1}$) |
| Temperature adjustment factor $\theta_p$ | `wbody_prm%nut%theta_n`, `theta_p` | [`theta_n`](../../../introduction-1/reservoirs/nutrients.res/theta_n.md), [`theta_p`](../../../introduction-1/reservoirs/nutrients.res/theta_p.md) in `nutrients.res` (dimensionless) |
| Daily mean air temperature $T_{\text{ave}}$ | `wst(iwst)%weat%tave` | Weather station `iwst = ob(iob)%wst` ($^\circ\text{C}$) |
| Post-settling pool mass $M_{p,\text{after}}$ | Updated `wbody%orgn`, `sedp`, `solp`, `no3`, `nh3`, `no2` | Reduced mass before outflow partitioning in `res_nutrient` (kg) |
| Soluble settling fraction $\alpha_{\text{sol},p}$ | `wbody_prm%soln_stl_fr`, `wbody_prm%solp_stl_fr` | Default `0.2` in `res_read`/`wet_initial`; calibratable for reservoirs in `cal_parm_select` (dimensionless) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **The removal factor's units do not match:** the concentration excess (`mg/L`) is multiplied by a daily rate and used directly as a fraction, so the share removed grows with the number of `mg/L` above the threshold ([`res_nutrient.f90#L78-L89`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L78-L89)) (from source reading).
* **Wetlands use the wrong weather station:** `wetland_control` passes the HRU number `j` to `res_nutrient`, which expects the object number and reads `ob(iob)%wst` ([`wetland_control.f90#L213`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L213), [`res_nutrient.f90#L77`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L77)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 simulated water-body nutrient settling via separate pond, wetland, and reservoir routines using an apparent settling velocity across the sediment-water interface ($M_{\text{settling}} = v \cdot c \cdot A_s \cdot dt$, formerly Eq. 8:3.1.3), where negative settling velocities could represent internal sediment release.
- SWAT+ replaces that area-flux model with a unified concentration-excess fractional loss formulation (`res_nutrient`) with minimum concentration thresholds (`conc_nmin`, `conc_pmin`), Arrhenius temperature adjustment (`theta_n`, `theta_p`), and `[0, 1]` clamping (preventing internal release from negative rates).
- Soluble N and P loss factors are scaled by `soln_stl_fr` and `solp_stl_fr` using the repurposed `chla_co` and `secchi_co` columns in `nutrients.res`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:3.1, Eqs. 8:3.1.1–8:3.1.3, pp. 540–541. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=569)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
