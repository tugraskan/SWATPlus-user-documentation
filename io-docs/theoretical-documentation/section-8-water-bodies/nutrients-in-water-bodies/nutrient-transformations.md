# Nutrient Transformations

When calculating nutrient transformations in a water body, SWAT+ assumes the system is completely mixed. As nutrients enter the water body they are instantaneously distributed throughout the volume, ignoring lake stratification and intensification of phytoplankton in the epilimnion.

The initial mass of nitrogen or phosphorus on a given day is calculated by summing the incoming mass with the mass already present:

$$M_{\text{initial}} = M_{\text{stored}} + M_{\text{flowin}} \qquad \text{8:3.1.1}$$

where $M_{\text{initial}}$ is the initial mass of nutrient in the water body ($\text{kg}$), $M_{\text{stored}}$ is the mass at the end of the previous day ($\text{kg}$), and $M_{\text{flowin}}$ is the mass entering on the given day ($\text{kg}$). Similarly, initial water volume is:

$$V_{\text{initial}} = V_{\text{stored}} + V_{\text{flowin}} \qquad \text{8:3.1.2}$$

where $V_{\text{initial}}$ is the initial volume of water ($\text{m}^3$), $V_{\text{stored}}$ is the stored volume from the end of the previous day ($\text{m}^3$), and $V_{\text{flowin}}$ is the incoming volume ($\text{m}^3$). Initial concentration is initial mass divided by initial volume.

Nutrient transformations simulated in water bodies remove nutrients from the water column without modeling kinetic reactions among pools (such as $\text{NO}_{3}^- \iff \text{NO}_{2}^- \iff \text{NH}_{4}^+$). Settling losses can be conceptualized as a flux across the sediment-water interface (Figure 8:3-1; Chapra, 1997):

![Figure 8:3-1: Settling losses calculated as flux of mass across the sediment-water interface.](../../../.gitbook/assets/Picture2.png)

$$M_{\text{settling}} = v \cdot c \cdot A_s \cdot dt \qquad \text{8:3.1.3}$$

where $M_{\text{settling}}$ is the mass lost via settling on a day ($\text{kg}$), $v$ is the apparent settling velocity ($\text{m/day}$), $A_s$ is the sediment-water interface area ($\text{m}^2$), $c$ is the initial nutrient concentration ($\text{kg/m}^3$), and $dt$ is the time step ($1\text{ day}$).

Apparent settling velocities are entered in $\text{m/year}$ (Chapra, 1997; Panuska and Robertson, 1999; Higgins and Kim, 1981; Walker and Kiihner, 1978; Nürnberg, 1984). Typical phosphorus ranges from Panuska and Robertson (1999) are summarized in Table 8:3-1, and SWAT+ parameters allow two seasonal periods (a defined mid-year settling window vs. the remainder of the year). After losses are deducted, outflow nutrient mass equals the outflow water volume multiplied by the remaining concentration.

Table 8:3-1: Recommended apparent settling velocity values for phosphorus (Panuska and Robertson, 1999).

| Nutrient Dynamics | Range in settling velocity values ($\text{m/year}$) |
| --- | --- |
| Shallow water bodies with high net internal phosphorus flux | $v \le 0$ |
| Water bodies with moderate net internal phosphorus flux | $1 < v < 5$ |
| Water bodies with minimal net internal phosphorus flux | $5 < v < 16$ |
| Water bodies with high net internal phosphorus removal | $v > 16$ |

### Source Code Implementation

**Classification: Significantly modified (`res_nutrient` replaces area-flux Equation 8:3.1.3 with an Ikenberry concentration-excess fractional loss clamped to `[0, 1]`, adds soluble N and P loss factors scaled by `soln_stl_fr`/`solp_stl_fr = 0.2`, and repurposes `chla_co` and `secchi_co` columns in `nutrients.res` as `nsolr` and `psolr`).**

In [res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90), seasonal settling rates (`nsetlr`, `psetlr`) are selected by comparing `time%mo` to `ires1` and `ires2`, soluble N and P loss rates (`nsolr`, `psolr`) are read from `wbody_prm%nut`, and daily fractional loss factors `nitrok`, `phosk`, `nitrosolk`, and `phossolk` are computed from `(conc - conc_min) * Theta(rate, theta, tave)`, clamped to `[0., 1.]`, and multiplied onto `solp`, `sedp`, `orgn`, `no3`, `nh3`, and `no2`:

[res_nutrient.f90#L58-L98](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L58-L98)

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

Because `nitrok` and `phosk` are clamped below at `0.`, entering negative apparent settling velocities cannot produce internal nutrient release in `res_nutrient`. Note also that [res_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_nut.f90) divides all six annual rate inputs by `365.` (`m/yr -> m/day`), while [res_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90) and [wet_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90) assign fixed default soluble settling fractions `soln_stl_fr = 0.2` and `solp_stl_fr = 0.2`:

[res_read_nut.f90#L64-L71](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read_nut.f90#L64-L71)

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

[res_read.f90#L145-L146](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_read.f90#L145-L146)

```fortran
             res_prm(ires)%soln_stl_fr = 0.2
             res_prm(ires)%solp_stl_fr = 0.2
```

[wet_initial.f90#L102-L103](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_initial.f90#L102-L103)

```fortran
                  wet_prm(iihru)%soln_stl_fr = 0.2
                  wet_prm(iihru)%solp_stl_fr = 0.2
```

Table 8:3-2 reconciles legacy `.pnd`/`.lwq` variable names against the current `nutrients.res` schema (`res_nut`) in SWAT+.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `IPND1` / `IRES1` | `wbody_prm%nut%ires1` | [mid\_start](../../../introduction-1/reservoirs/nutrients.res/mid_start.md) in `nutrients.res` |
| `IPND2` / `IRES2` | `wbody_prm%nut%ires2` | [mid\_end](../../../introduction-1/reservoirs/nutrients.res/mid_end.md) in `nutrients.res` |
| `NSETL1` / `NSETLW1` / `NSETLR1` (`1/yr`) | `wbody_prm%nut%nsetlr1` (`/ 365.`) | [mid\_n\_stl](../../../introduction-1/reservoirs/nutrients.res/mid_n_stl.md) in `nutrients.res` |
| `NSETL2` / `NSETLW2` / `NSETLR2` (`1/yr`) | `wbody_prm%nut%nsetlr2` (`/ 365.`) | [n\_stl](../../../introduction-1/reservoirs/nutrients.res/n_stl.md) in `nutrients.res` |
| `PSETL1` / `PSETLW1` / `PSETLR1` (`1/yr`) | `wbody_prm%nut%psetlr1` (`/ 365.`) | [mid\_p\_stl](../../../introduction-1/reservoirs/nutrients.res/mid_p_stl.md) in `nutrients.res` |
| `PSETL2` / `PSETLW2` / `PSETLR2` (`1/yr`) | `wbody_prm%nut%psetlr2` (`/ 365.`) | [p\_stl](../../../introduction-1/reservoirs/nutrients.res/p_stl.md) in `nutrients.res` |
| `nsolr` (column `chla_co`, `1/yr`) | `wbody_prm%nut%nsolr` (`/ 365.`) | [chla\_co](../../../introduction-1/reservoirs/nutrients.res/chla_co.md) in `nutrients.res` |
| `psolr` (column `secchi_co`, `1/yr`) | `wbody_prm%nut%psolr` (`/ 365.`) | [secchi\_co](../../../introduction-1/reservoirs/nutrients.res/secchi_co.md) in `nutrients.res` |
| $\theta_N$, $\theta_P$ | `wbody_prm%nut%theta_n`, `theta_p` | [theta\_n](../../../introduction-1/reservoirs/nutrients.res/theta_n.md), [theta\_p](../../../introduction-1/reservoirs/nutrients.res/theta_p.md) in `nutrients.res` |
| $c_{\text{min},N}$, $c_{\text{min},P}$ (`mg/L`) | `wbody_prm%nut%conc_nmin`, `conc_pmin` | [n\_min\_stl](../../../introduction-1/reservoirs/nutrients.res/n_min_stl.md), [p\_min\_stl](../../../introduction-1/reservoirs/nutrients.res/p_min_stl.md) in `nutrients.res` |
| Soluble N/P loss fractions | `soln_stl_fr = 0.2`, `solp_stl_fr = 0.2` | Fixed in `res_read` and `wet_initial` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Higgins, J.M., and B.R. Kim. 1981. Phosphorus retention models for the Tennessee Valley Authority reservoirs. *Water Resour. Res.* 17:571-576.
- Nürnberg, G.K. 1984. The prediction of internal phosphorus load in lakes with anoxic hypolimnia. *Limnol. Oceanogr.* 29:111-124.
- Panuska, J.C., and D.M. Robertson. 1999. Estimating phosphorus concentration following alum treatment using apparent settling velocity. *Lake and Reserv. Manage.* 15:28-38.
- Walker, W.W., and J. Kiihner. 1978. An empirical analysis of factors controlling eutrophication in midwestern impoundments.

### Changes from SWAT 2009

SWAT+ replaces the separate pond/wetland/reservoir nutrient routines and apparent settling velocity calculation ($v \cdot c \cdot A_s$) with unified `res_nutrient` concentration-excess fractional settling across organic and soluble N and P pools, repurposing `chla_co`/`secchi_co` columns in `nutrients.res` as soluble N and P loss rates (`nsolr`, `psolr`).
