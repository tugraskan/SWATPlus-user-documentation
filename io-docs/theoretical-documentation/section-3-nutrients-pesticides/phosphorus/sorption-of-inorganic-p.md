# Sorption of Inorganic P

After soluble P fertilizer is applied, solution P concentration drops quickly through reaction with the soil, and then declines much more slowly over several years (Barrow and Shaw, 1975; Munns and Fox, 1976; Rajan and Fox, 1972; Sharpley, 1982). SWAT+ represents the fast reaction as a rapid equilibrium between the solution (labile) pool and an "active" mineral pool, and the slow reaction as a slow equilibrium between the active and a "stable" mineral pool. The pool structure follows Jones et al. (1984). SWAT+ offers two parameterizations of these exchanges: a static model that uses a user-supplied phosphorus availability index, and the optional Vadas and White (2010) dynamic model.

Equilibration between the solution and active pools is governed by the phosphorus availability index, the fraction of added fertilizer P that remains in solution after the rapid reaction period. Jones et al. (1984) recommend the incubation method of Sharpley et al. (1984): various amounts of phosphorus are added in solution to the soil as $\text{K}_{2}\text{HPO}_{4}$. The soil is wetted to field capacity and then dried slowly at $25\,^\circ\text{C}$. When dry, it is rewetted with deionized water. The soil goes through several wetting and drying cycles over a six-month incubation period, and solution P is then extracted with anion exchange resin. The index is:

$$pai = \frac{P_{\text{solution},f} - P_{\text{solution},i}}{fert_{\text{min,P}}} \qquad \text{3:2.3.1}$$

where:

* $pai$ is the phosphorus availability index (dimensionless),
* $P_{\text{solution},f}$ is the solution P after incubation,
* $P_{\text{solution},i}$ is the solution P before fertilization, and
* $fert_{\text{min,P}}$ is the soluble P fertilizer added to the sample (all three in the same mass units).

This page covers the static model. The optional parameterization is described on [Dynamic Sorption Model](sorption-of-inorganic-p-dynamic-model.md).

### Static Sorption Model

Exchange between the solution and active pools is driven by the departure of solution P from its equilibrium with the active pool:

$$P_{\text{sol}|\text{act},ly} = 0.1\left(P_{\text{solution},ly} - \text{minP}_{\text{act},ly}\frac{pai}{1 - pai}\right) \qquad \text{if } P_{\text{solution},ly} > \text{minP}_{\text{act},ly}\frac{pai}{1 - pai} \qquad \text{3:2.3.2}$$

where:

* $P_{\text{sol}|\text{act},ly}$ is the P transferred between the solution and active pools ($\text{kg P}\,\text{ha}^{-1}$),
* $P_{\text{solution},ly}$ is solution P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$),
* $\text{minP}_{\text{act},ly}$ is active mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$), and
* $pai$ is the phosphorus availability index (dimensionless).

$$P_{\text{sol}|\text{act},ly} = 0.6\left(P_{\text{solution},ly} - \text{minP}_{\text{act},ly}\frac{pai}{1 - pai}\right) \qquad \text{if } P_{\text{solution},ly} < \text{minP}_{\text{act},ly}\frac{pai}{1 - pai} \qquad \text{3:2.3.3}$$

where:

* $P_{\text{sol}|\text{act},ly}$ is the P transferred between the solution and active pools ($\text{kg P}\,\text{ha}^{-1}$),
* $P_{\text{solution},ly}$ is solution P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$),
* $\text{minP}_{\text{act},ly}$ is active mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$), and
* $pai$ is the phosphorus availability index (dimensionless).

A positive value moves P from solution to the active pool, and a negative value moves P from the active pool to solution. The transfer is $10\%$ of the imbalance when solution P is in excess and $60\%$ when solution P is deficient, so release from the active pool to solution is six times faster than uptake into it.

The slow reaction assumes that at equilibrium the stable pool is four times the active pool:

$$P_{\text{act}|\text{sta},ly} = \beta_{\text{eqP}}\left(4\,\text{minP}_{\text{act},ly} - \text{minP}_{\text{sta},ly}\right) \qquad \text{if } \text{minP}_{\text{sta},ly} < 4\,\text{minP}_{\text{act},ly} \qquad \text{3:2.3.4}$$

where:

* $P_{\text{act}|\text{sta},ly}$ is the P transferred between the active and stable pools ($\text{kg P}\,\text{ha}^{-1}$),
* $\beta_{\text{eqP}}$ is the slow equilibration rate constant ($0.01\ \text{d}^{-1}$),
* $\text{minP}_{\text{act},ly}$ is active mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$), and
* $\text{minP}_{\text{sta},ly}$ is stable mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$).

$$P_{\text{act}|\text{sta},ly} = 0.1\,\beta_{\text{eqP}}\left(4\,\text{minP}_{\text{act},ly} - \text{minP}_{\text{sta},ly}\right) \qquad \text{if } \text{minP}_{\text{sta},ly} > 4\,\text{minP}_{\text{act},ly} \qquad \text{3:2.3.5}$$

where:

* $P_{\text{act}|\text{sta},ly}$ is the P transferred between the active and stable pools ($\text{kg P}\,\text{ha}^{-1}$),
* $\beta_{\text{eqP}}$ is the slow equilibration rate constant ($0.01\ \text{d}^{-1}$),
* $\text{minP}_{\text{act},ly}$ is active mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$), and
* $\text{minP}_{\text{sta},ly}$ is stable mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$).

A positive value moves P from the active to the stable pool; reverse flow is one tenth as fast.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Phosphorus availability index | 3:2.3.1 | Conceptual laboratory definition (Sharpley et al., 1984); supplied as input [`p\_avail`](../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in static mode or estimated by regression in dynamic mode. |
| Static solution–active exchange | 3:2.3.2, 3:2.3.3 | Direct (with upper pool cap). `nut_pminrl` caps positive `rmp1` at `mp(l)%lab` (`Min(rmp1, lab)`), leaves negative release uncapped by `mp(l)%act`, and floors all pools at `0.`; see known implementation issues below. |
| Static active–stable exchange | 3:2.3.4, 3:2.3.5 | Modified rate constant. `nut_pminrl` sets `bk = 0.01` ($\text{d}^{-1}$) instead of SWAT 2009's `0.0006` and caps `roc` at `mp(l)%act` (`Min(roc, act)`). |

Routine selection via [`soil\_p`](../../../introduction-1/basin-1/codes.bsn/soil_p.md) in `hru_control` (`nut_pminrl2` when `sol_P_model == 1`, otherwise `nut_pminrl`) is shown in the [Phosphorus overview](README.md).

**Static model.** The exchange runs across all soil layers each day in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L34-L58), using the module parameter `bk = 0.01` ([`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20)). `hru(j)%nut%psp` is copied from `bsn_prm%psp` during `proc_hru` ([`hrudb_init.f90#L32`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L32)):

[`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L34-L58)

```fortran
      rto = hru(j)%nut%psp / (1. - hru(j)%nut%psp)

      do l = 1, soil(j)%nly
        rmp1 = (soil1(j)%mp(l)%lab - soil1(j)%mp(l)%act * rto)
        !! mike changed/added per isabelle beaudin"s email from 01/21/09
        if (rmp1 > 0.) rmp1 = rmp1 * 0.1
        if (rmp1 < 0.) rmp1 = rmp1 * 0.6
        !! mike changed/added per isabelle beaudin"s email from 01/21/09
        rmp1 = Min(rmp1, soil1(j)%mp(l)%lab)

        roc = bk * (4. * soil1(j)%mp(l)%act - soil1(j)%mp(l)%sta)
        if (roc < 0.) roc = roc * .1
        roc = Min(roc, soil1(j)%mp(l)%act)

        soil1(j)%mp(l)%sta = soil1(j)%mp(l)%sta + roc
        if (soil1(j)%mp(l)%sta < 0.) soil1(j)%mp(l)%sta = 0.

        soil1(j)%mp(l)%act = soil1(j)%mp(l)%act - roc + rmp1
        if (soil1(j)%mp(l)%act < 0.) soil1(j)%mp(l)%act = 0.

        soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab - rmp1
        if (soil1(j)%mp(l)%lab < 0.) soil1(j)%mp(l)%lab = 0.

        hnb_d(j)%lab_min_p = hnb_d(j)%lab_min_p + rmp1
        hnb_d(j)%act_sta_p = hnb_d(j)%act_sta_p + roc
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pai$ | `hru(j)%nut%psp` | Copied from `bsn_prm%psp` ([`p\_avail`](../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn`, default `0.40`; calibratable via `psp_h`) |
| $P_{\text{solution},f}$, $P_{\text{solution},i}$, $fert_{\text{min,P}}$ | Conceptual incubation variables | Defined in Sharpley et al. (1984) laboratory resin-extraction procedure (not simulated dynamically) |
| $P_{\text{solution},ly}$, $\text{minP}_{\text{act},ly}$, $\text{minP}_{\text{sta},ly}$ | `soil1(j)%mp(l)%lab`, `%act`, `%sta` | Soil mineral P pools ($\text{kg P}\,\text{ha}^{-1}$) |
| $\beta_{\text{eqP}}$ | `bk` (`0.01`) | Built-in constant in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20) ($\text{d}^{-1}$) |
| $P_{\text{sol}|\text{act},ly}$, $P_{\text{act}|\text{sta},ly}$ | `rmp1`, `roc` | Daily inter-pool transfers summed into [`lab\_min\_p`](../../../swat+-output-files/nutrient-balance/lab_min_p.md) and [`act\_sta\_p`](../../../swat+-output-files/nutrient-balance/act_sta_p.md) ($\text{kg P}\,\text{ha}^{-1}$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Basin `psp` calibration does not reach the HRUs:** `hru%nut%psp` is copied from `bsn_prm%psp` in `proc_hru` before `proc_cal` runs ([`main.f90.in#L71`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L71), [`main.f90.in#L121`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)), so calibrating `psp` ([`cal_parm_select.f90#L420-L422`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L420-L422)) leaves the HRU values unchanged, both here and in the static initialization; only the HRU-level `psp_h` ([`cal_parm_select.f90#L362-L364`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L362-L364)) has an effect (from source reading).
* **Release from the active pool is not capped:** [`nut_pminrl.f90#L37-L54`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L37-L54) does not limit a negative solution–active transfer to `mp(l)%act`. When `psp` exceeds roughly `0.625`, the release can exceed the active pool, and the zero floor then creates phosphorus (from source reading).

</details>

### Changes from SWAT 2009

* The slow active–stable rate constant is $0.01\ \text{d}^{-1}$ in the static model instead of $0.0006\ \text{d}^{-1}$, and both positive transfers are capped by the source pool (equations 3:2.3.2–3:2.3.5 are otherwise retained).

### Related literature

* Barrow, N. J., and T. C. Shaw. (1975). The slow reactions between soil and anions. 2. Effect of time and temperature on the decrease in phosphate concentration in soil solution. *Soil Science*, 119, 167–177.
* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Munns, D. N., and R. L. Fox. (1976). The slow reaction which continues after phosphate adsorption: Kinetics and equilibrium in some tropical soils. *Soil Science Society of America Journal*, 40, 46–51.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.3, Eqs. 3:2.3.1–3:2.3.5, pp. 214–216. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=238)
* Rajan, S. S. S., and R. L. Fox. (1972). Phosphate adsorption by soils. 1. Influence of time and ionic environment on phosphate adsorption. *Communications in Soil Science and Plant Analysis*, 3, 493–504.
* Sharpley, A. N. (1982). A prediction of the water extractable phosphorus content of soil following a phosphorus addition. *Journal of Environmental Quality*, 11, 166–170.
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model. II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48, 805–809.
* Vadas, P. A., and M. J. White. (2010). Validating soil phosphorus routines in the SWAT model. *Transactions of the ASABE*, 53(5), 1469–1476.
