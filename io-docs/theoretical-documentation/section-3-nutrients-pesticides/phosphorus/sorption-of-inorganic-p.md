# Sorption of Inorganic P

After soluble P fertilizer is applied, solution P concentration drops quickly through reaction with the soil, and then declines much more slowly over several years (Barrow and Shaw, 1975; Munns and Fox, 1976; Rajan and Fox, 1972; Sharpley, 1982). SWAT+ represents the fast reaction as a rapid equilibrium between the solution (labile) pool and an "active" mineral pool, and the slow reaction as a slow equilibrium between the active and a "stable" mineral pool. The pool structure follows Jones et al. (1984). SWAT+ offers two parameterizations of these exchanges: a static model that uses a user-supplied phosphorus availability index, and the optional Vadas and White (2010) dynamic model.

Equilibration between the solution and active pools is governed by the phosphorus availability index, the fraction of added fertilizer P that remains in solution after the rapid reaction period. Jones et al. (1984) recommend the incubation method of Sharpley et al. (1984): various amounts of phosphorus are added in solution to the soil as $\text{K}_{2}\text{HPO}_{4}$. The soil is wetted to field capacity and then dried slowly at $25\,^\circ\text{C}$. When dry, it is rewetted with deionized water. The soil goes through several wetting and drying cycles over a six-month incubation period, and solution P is then extracted with anion exchange resin. The index is:

$$pai = \frac{P_{\text{solution},f} - P_{\text{solution},i}}{fert_{\text{min,P}}} \qquad \text{3:2.3.1}$$

where:

* $pai$ is the phosphorus availability index (dimensionless),
* $P_{\text{solution},f}$ is the solution P after incubation,
* $P_{\text{solution},i}$ is the solution P before fertilization, and
* $fert_{\text{min,P}}$ is the soluble P fertilizer added to the sample (all three in the same mass units).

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

### Dynamic Sorption Model

The Vadas and White (2010) option replaces the fixed availability index with a value that depends on soil properties and solution P concentration:

$$pai^{*} = 0.43 - 0.045\ln(\text{clay}) + 0.001\,C_{\text{sol}} - 0.035\,\text{orgC}$$

where:

* $pai^{*}$ is the instantaneous phosphorus availability index (dimensionless),
* $\text{clay}$ is the clay content ($\%$),
* $C_{\text{sol}}$ is the solution P concentration ($\text{mg P}\,\text{kg}^{-1}$), and
* $\text{orgC}$ is the soil organic carbon content ($\%$).

Soil with no clay uses a fixed index of $0.4$. The instantaneous index is smoothed with a 30-day exponential moving average:

$$pai_{t} = \frac{29\,pai_{t-1} + pai^{*}}{30}$$

where:

* $pai_{t}$ is the smoothed phosphorus availability index on day $t$ (dimensionless),
* $pai_{t-1}$ is the smoothed index on day $t - 1$ (dimensionless), and
* $pai^{*}$ is today's instantaneous index (dimensionless).

Defining the disequilibrium $R_{ly} = P_{\text{solution},ly} - \text{minP}_{\text{act},ly}\,pai_{t}/(1 - pai_{t})$, the solution–active transfer is scaled by a directional rate factor and a soil-water factor $f_{w}$:

$$P_{\text{sol}|\text{act},ly} = \begin{cases} k_{\text{in}}\,f_{w}\,R_{ly}, & R_{ly} \ge 0 \\ k_{\text{out}}\,f_{w}\,R_{ly}, & R_{ly} < 0 \end{cases}$$

where:

* $P_{\text{sol}|\text{act},ly}$ is the P transferred between the solution and active pools ($\text{kg P}\,\text{ha}^{-1}$),
* $k_{\text{in}}$ is the dimensionless transfer fraction for movement into the active pool,
* $k_{\text{out}}$ is the dimensionless transfer fraction for movement out of the active pool,
* $f_{w}$ is the ratio of soil water to field capacity (dimensionless, slowing transformations in dry soil), and
* $R_{ly}$ is the solution–active P imbalance ($\text{kg P}\,\text{ha}^{-1}$).

The directional transfer fractions are calculated as:

$$k_{\text{in}} = \alpha\,n^{-0.238\ln\alpha - 1.126}, \qquad \alpha = 0.918\,e^{-4.603\,pai_{t}}, \qquad k_{\text{out}} = \left(0.79 - 1.08\,pai_{t}\right)e^{-0.29}$$

where:

* $k_{\text{in}}$ is the sorption transfer fraction into the active pool (dimensionless),
* $\alpha$ is the day-1 sorption rate coefficient (dimensionless),
* $n$ is the number of earlier consecutive days that solution P has been in excess, with a minimum of $1$,
* $k_{\text{out}}$ is the desorption transfer fraction out of the active pool (dimensionless), and
* $pai_{t}$ is the smoothed phosphorus availability index (dimensionless).

The active–stable exchange uses a stable-to-active ratio that depends on active P and a rate constant that depends on calcium carbonate:

$$ssp^{*} = 25.044\left[\text{minP}_{\text{act}}'\left(1 + \frac{pai_{t}}{1 - pai_{t}}\right)\right]^{-0.3833}, \qquad ssp_{t} = \frac{ssp^{*} + 99\,ssp_{t-1}}{100}$$

where:

* $ssp^{*}$ is the instantaneous stable-to-(active + equilibrium solution) P ratio (dimensionless),
* $\text{minP}_{\text{act}}'$ is the active mineral P concentration ($\text{mg P}\,\text{kg}^{-1}$),
* $pai_{t}$ is the smoothed phosphorus availability index (dimensionless),
* $ssp_{t}$ is the 100-day smoothed ratio on day $t$ (dimensionless), and
* $ssp_{t-1}$ is the smoothed ratio on day $t - 1$ (dimensionless).

$$k_{\text{as}} = 0.0023\,\text{CaCO}_{3} + 0.005, \qquad P_{\text{act}|\text{sta},ly} = k_{\text{as}}\,f_{w}\left[ssp_{t}\,\text{minP}_{\text{act},ly}\left(1 + \frac{pai_{t}}{1 - pai_{t}}\right) - \text{minP}_{\text{sta},ly}\right]$$

where:

* $k_{\text{as}}$ is the active–stable rate constant ($\text{d}^{-1}$),
* $\text{CaCO}_{3}$ is the calcium carbonate content ($\%$),
* $P_{\text{act}|\text{sta},ly}$ is the P transferred between the active and stable pools ($\text{kg P}\,\text{ha}^{-1}$),
* $f_{w}$ is the soil-water factor (dimensionless),
* $ssp_{t}$ is the smoothed stable-to-active ratio (dimensionless),
* $\text{minP}_{\text{act},ly}$ is active mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$),
* $pai_{t}$ is the smoothed availability index (dimensionless), and
* $\text{minP}_{\text{sta},ly}$ is stable mineral P in layer $ly$ ($\text{kg P}\,\text{ha}^{-1}$).

A total mineral P concentration above a threshold suspends transformations, and a water-soluble pool equal to one fifth of the solution pool is diagnosed after the exchange.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Phosphorus availability index | 3:2.3.1 | Conceptual laboratory definition (Sharpley et al., 1984); supplied as input [`p\_avail`](../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in static mode or estimated by regression in dynamic mode. |
| Static solution–active exchange | 3:2.3.2, 3:2.3.3 | Direct (with upper pool cap). `nut_pminrl` caps positive `rmp1` at `mp(l)%lab` (`Min(rmp1, lab)`), leaves negative release uncapped by `mp(l)%act`, and floors all pools at `0.`. |
| Static active–stable exchange | 3:2.3.4, 3:2.3.5 | Modified rate constant. `nut_pminrl` sets `bk = 0.01` ($\text{d}^{-1}$) instead of SWAT 2009's `0.0006` and caps `roc` at `mp(l)%act` (`Min(roc, act)`). |
| Dynamic Vadas & White (2010) model | — | SWAT+ addition (`soil_p == 1`). `nut_pminrl2` adds smoothed `psp` (`[0.1, 0.7]`) and `ssp` (`[0.7, 10.]`), bounded `k_in` (`[0.1, 0.5]`), `k_out` (`[0.1, 1.0]`), `k_as` (`[0.002, 0.05]`), moisture scaling (`[0.25, 1.0]`), a `10000. mg/kg` total-P cutoff, and `watp = lab / 5.`. |

Routine selection via [`soil\_p`](../../../introduction-1/basin-1/codes.bsn/soil_p.md) in `hru_control` (`nut_pminrl2` when `sol_P_model == 1`, otherwise `nut_pminrl`) is shown in the [Phosphorus overview](README.md).

**Static model.** The exchange runs across all soil layers each day in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L34-L58), using the module parameter `bk = 0.01` ([`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20)). Notice that `hru(j)%nut%psp` is copied from `bsn_prm%psp` during `proc_hru` ([`hrudb_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hrudb_init.f90#L32)) before `proc_cal` ([`main.f90.in`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L71), [`main.f90.in`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L121)), so basin-level `psp` calibration ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L420-L422)) leaves `hru(j)%nut%psp` unchanged; only HRU-level `psp_h` ([`cal_parm_select.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L362-L364)) updates `hru(j)%nut%psp`. A negative solution–active transfer has no cap tied to `mp(l)%act`, so when `psp` exceeds roughly `0.625` the release can exceed `mp(l)%act` and the zero floor then creates P (a suspected model defect, from source reading):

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

**Dynamic model.** In [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L46-L53), pools are floored at `1.e-6` `kg P/ha` and converted to `mg P/kg`:

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L46-L53)

```fortran
    if (soil1(j)%mp(l)%lab <= 1.e-6) soil1(j)%mp(l)%lab = 1.e-6
    if (soil1(j)%mp(l)%act <= 1.e-6) soil1(j)%mp(l)%act = 1.e-6
      if (soil1(j)%mp(l)%sta <= 1.e-6) soil1(j)%mp(l)%sta = 1.e-6

!! Convert kg/ha to ppm so that it is more meaningful to compare between soil layers
      solp = soil1(j)%mp(l)%lab / soil(j)%phys(l)%conv_wt
      actpp = soil1(j)%mp(l)%act / soil(j)%phys(l)%conv_wt
      stap = soil1(j)%mp(l)%sta / soil(j)%phys(l)%conv_wt
```

The availability index is computed, bounded to `[0.1, 0.7]`, smoothed, and stored in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L57-L74):

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L57-L74)

```fortran
      !! Dynamic PSP Ratio
        !!PSP = -0.045*log (% clay) + 0.001*(Solution P, mg kg-1) - 0.035*(% Organic C) + 0.43
        if (soil(j)%phys(l)%clay > 0.) then
          psp = -0.045 * log(soil(j)%phys(l)%clay)+ (0.001 * solp)
          psp = psp - (0.035  * soil1(j)%cbn(l)) + 0.43
        else
          psp = 0.4
        end if
        !! Limit PSP range
        if (psp < .1) psp = 0.1 ! limits on PSP
        if (psp > 0.7) psp = 0.7

        !! Calculate smoothed PSP average
      if (soil(j)%ly(l)%psp_store > 0.) then
        psp = (soil(j)%ly(l)%psp_store * 29. + psp * 1.) / 30.
      end if
        !! Store PSP for tomrrows smoothing calculation
      soil(j)%ly(l)%psp_store = psp
```

The solution–active transfer is computed in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L78-L118). The coefficient `arate` ($k_{\text{in}}$) is bounded to `[0.1, 0.5]` (the source comment states `0.05` to `.5`), `varc` ($k_{\text{out}}$) to `[0.1, 1.0]`, and `b_days` is incremented without ever being read. The caps `Max(rmp1, (-1 * lab))` (in the `>= 0.` branch) and `Min(rmp1, act)` (in the `< 0.` branch) have no effect on $R_{ly}$ as written (a suspected model defect, from source reading):

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L78-L118)

```fortran
      !! on day 1 just set to a value of zero
      if ((time%day == 1) .and. (time%yrs == 1)) then
        soil(j)%ly(l)%a_days = 0 !! days since P Application
        soil(j)%ly(l)%b_days = 0 !! days since P deficit
      end if

      !! Calculate P balance
      rto = psp / (1. - psp)
      rmp1 = soil1(j)%mp(l)%lab - soil1(j)%mp(l)%act * rto !! P imbalance

      !! Move P between the soluble and active pools based on Vadas et al., 2006
        if (rmp1 >= 0.) then !! Net movement from soluble to active
          rmp1 = Max(rmp1, (-1 * soil1(j)%mp(l)%lab))
          !! Calculate Dynamic Coefficant
          vara = 0.918 * (exp(-4.603 * psp))
          varb = (-0.238 * ALOG(vara)) - 1.126
          if (soil(j)%ly(l)%a_days >0) then
            arate = vara * (soil(j)%ly(l)%a_days ** varb)
          else
            arate = vara * (1) ** varb
          end if
          !! limit rate coeff from 0.05 to .5 helps on day 1 when a_days is zero
          if (arate > 0.5) arate  = 0.5
          if (arate < 0.1) arate  = 0.1
          rmp1 = arate * rmp1
          soil(j)%ly(l)%a_days = soil(j)%ly(l)%a_days  + 1 !! add a day to the imbalance counter
          soil(j)%ly(l)%b_days = 0
        end if

        if (rmp1 < 0.) then !! Net movement from Active to Soluble
          rmp1 = Min(rmp1, soil1(j)%mp(l)%act)
          !! Calculate Dynamic Coefficant
          base = (-1.08 * psp) + 0.79
          varc = base * (exp (-0.29))
           !! limit varc from 0.1 to 1
          if (varc > 1.0) varc  = 1.0
          if (varc < 0.1) varc  = 0.1
          rmp1 = rmp1 * varc
          soil(j)%ly(l)%a_days = 0
          soil(j)%ly(l)%b_days = soil(j)%ly(l)%b_days  + 1 !! add a day to the imbalance counter
        End if
```

The active–stable transfer is computed in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L121-L143); `as_p_coeff` ($k_{\text{as}}$) is bounded to `[0.002, 0.05]`, `ssp` to `[0.7, 10.]`, and no pool-size cap is applied to `roc`:

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L121-L143)

```fortran
        !! Estimate active stable transformation rate coeff
      !! original value was .0006
        !! based on linear regression rate coeff = 0.005 @ 0% CaCo3 0.05 @ 20% CaCo3
          as_p_coeff = 0.0023 * soil(j)%ly(l)%cal + 0.005
          if (as_p_coeff > 0.05) as_p_coeff = 0.05
         if (as_p_coeff < 0.002) as_p_coeff = 0.002
        !! Estimate active/stable pool ratio
        !! Generated from sharpley 2003
        ssp = 25.044 * (actpp + (actpp * rto))** (-0.3833)
      ! limit ssp to range in measured data
      if (ssp > 10.) ssp = 10.
      if (ssp < 0.7) ssp = 0.7

      ! Smooth ssp, no rapid changes
         if (soil(j)%ly(l)%ssp_store > 0.) then
            ssp = (ssp + soil(j)%ly(l)%ssp_store * 99.)/100.
         end if

         roc = ssp * (soil1(j)%mp(l)%act + soil1(j)%mp(l)%act * rto)
         roc = roc - soil1(j)%mp(l)%sta
         roc = as_p_coeff * roc
         !! Store todays ssp for tomarrows calculation
         soil(j)%ly(l)%ssp_store = ssp
```

The soil-water factor `wetness` is bounded to `[0.25, 1.]` in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L146-L150):

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L146-L150)

```fortran
         wetness = (soil(j)%phys(l)%st/soil(j)%phys(l)%fc) !! range from 0-1 1 = field cap
         if (wetness >1.)  wetness = 1.
         if (wetness <0.25)  wetness = 0.25
         rmp1 = rmp1 * wetness
         roc  = roc  * wetness
```

The pools are updated only when total mineral P concentration (`solp + actpp + stap`) is below `10000.` `mg P/kg`, while `soil(j)%ly(l)%watp` and the daily balance outputs [`lab\_min\_p`](../../../swat+-output-files/nutrient-balance/lab_min_p.md) and [`act\_sta\_p`](../../../swat+-output-files/nutrient-balance/act_sta_p.md) are updated unconditionally in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L153-L167). The outputs therefore report transfers even when the pools are not changed (a suspected model defect, from source reading):

[`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L153-L167)

```fortran
       If ((solp + actpp + stap) < 10000.) then
          !! Allow P Transformations
          soil1(j)%mp(l)%sta = soil1(j)%mp(l)%sta + roc
          if (soil1(j)%mp(l)%sta < 0.) soil1(j)%mp(l)%sta = 0.
          soil1(j)%mp(l)%act = soil1(j)%mp(l)%act - roc + rmp1
          if (soil1(j)%mp(l)%act < 0.) soil1(j)%mp(l)%act = 0.
          soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab - rmp1
          if (soil1(j)%mp(l)%lab < 0.) soil1(j)%mp(l)%lab = 0.
       end if

!! Add water soluble P pool assume 1:5 ratio based on sharpley 2005 et al
    soil(j)%ly(l)%watp = soil1(j)%mp(l)%lab / 5.

    hnb_d(j)%lab_min_p = hnb_d(j)%lab_min_p + rmp1
    hnb_d(j)%act_sta_p = hnb_d(j)%act_sta_p + roc
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pai$ | `hru(j)%nut%psp` | Copied from `bsn_prm%psp` ([`p\_avail`](../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn`, default `0.40`; calibratable via `psp_h`) |
| $P_{\text{solution},f}$, $P_{\text{solution},i}$, $fert_{\text{min,P}}$ | Conceptual incubation variables | Defined in Sharpley et al. (1984) laboratory resin-extraction procedure (not simulated dynamically) |
| $pai^{*}$, $pai_{t}$, $pai_{t-1}$ | `psp`, `soil(j)%ly(l)%psp_store` | Computed daily in `nut_pminrl2`, clamped to `[0.1, 0.7]`, and smoothed over `30` days (`0.4` if `clay <= 0.`) |
| $P_{\text{solution},ly}$, $\text{minP}_{\text{act},ly}$, $\text{minP}_{\text{sta},ly}$ | `soil1(j)%mp(l)%lab`, `%act`, `%sta` | Soil mineral P pools ($\text{kg P}\,\text{ha}^{-1}$) |
| $C_{\text{sol}}$, $\text{minP}_{\text{act}}'$ | `solp`, `actpp` | `mp(l)%lab` and `mp(l)%act` divided by `soil(j)%phys(l)%conv_wt` ($\text{mg P}\,\text{kg}^{-1}$) |
| $\text{clay}$ | `soil(j)%phys(l)%clay` | [`clay`](../../../introduction-1/soils/soils.sol/clay.md) in `soils.sol` ($\%$) |
| $\text{orgC}$ | `soil1(j)%cbn(l)` | [`carbon`](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` ($\%$, floored at `0.001%`) |
| $\text{CaCO}_{3}$ | `soil(j)%ly(l)%cal` | [`caco3`](../../../introduction-1/soils/soils.sol/caco3.md) in `soils.sol` ($\%$) |
| $\beta_{\text{eqP}}$ | `bk` (`0.01`) | Built-in constant in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20) ($\text{d}^{-1}$) |
| $R_{ly}$ | `rmp1` (before rate scaling) | Solution–active P imbalance `mp(l)%lab - mp(l)%act * rto` ($\text{kg P}\,\text{ha}^{-1}$) |
| $k_{\text{in}}$, $\alpha$, $n$, $k_{\text{out}}$ | `arate`, `vara`, `soil(j)%ly(l)%a_days`, `varc` | Dynamic directional sorption/desorption transfer terms in `nut_pminrl2` |
| $f_{w}$ | `wetness` (`st / fc`) | Soil-water ratio clamped to `[0.25, 1.]` using [`awc`](../../../introduction-1/soils/soils.sol/awc.md)-derived `fc` |
| $ssp^{*}$, $ssp_{t}$, $ssp_{t-1}$ | `ssp`, `soil(j)%ly(l)%ssp_store` | Computed daily in `nut_pminrl2`, clamped to `[0.7, 10.]`, and smoothed over `100` days |
| $k_{\text{as}}$ | `as_p_coeff` | Active–stable rate constant clamped to `[0.002, 0.05]` ($\text{d}^{-1}$) |
| $P_{\text{sol}|\text{act},ly}$, $P_{\text{act}|\text{sta},ly}$ | `rmp1`, `roc` | Daily inter-pool transfers summed into [`lab\_min\_p`](../../../swat+-output-files/nutrient-balance/lab_min_p.md) and [`act\_sta\_p`](../../../swat+-output-files/nutrient-balance/act_sta_p.md) ($\text{kg P}\,\text{ha}^{-1}$) |

### Changes from SWAT 2009

* The slow active–stable rate constant is $0.01\ \text{d}^{-1}$ in the static model instead of $0.0006\ \text{d}^{-1}$, and both positive transfers are capped by the source pool (equations 3:2.3.2–3:2.3.5 are otherwise retained).
* The optional Vadas and White (2010) dynamic model (`soil_p = 1`) is new and has no SWAT 2009 equivalent; it adds smoothed availability and stable-pool ratios, time- and moisture-dependent transfer coefficients, and a $10{,}000\ \text{mg}\,\text{kg}^{-1}$ total-P cutoff.

### Related literature

* Barrow, N. J., and T. C. Shaw. (1975). The slow reactions between soil and anions. 2. Effect of time and temperature on the decrease in phosphate concentration in soil solution. *Soil Science*, 119, 167–177.
* Jones, C. A., C. V. Cole, A. N. Sharpley, and J. R. Williams. (1984). A simplified soil and plant phosphorus model. I. Documentation. *Soil Science Society of America Journal*, 48, 800–805.
* Munns, D. N., and R. L. Fox. (1976). The slow reaction which continues after phosphate adsorption: Kinetics and equilibrium in some tropical soils. *Soil Science Society of America Journal*, 40, 46–51.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:2.3, Eqs. 3:2.3.1–3:2.3.5, pp. 214–216. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=238)
* Rajan, S. S. S., and R. L. Fox. (1972). Phosphate adsorption by soils. 1. Influence of time and ionic environment on phosphate adsorption. *Communications in Soil Science and Plant Analysis*, 3, 493–504.
* Sharpley, A. N. (1982). A prediction of the water extractable phosphorus content of soil following a phosphorus addition. *Journal of Environmental Quality*, 11, 166–170.
* Sharpley, A. N., C. Gray, C. A. Jones, and C. V. Cole. (1984). A simplified soil and plant phosphorus model. II. Prediction of labile, organic, and sorbed P amounts. *Soil Science Society of America Journal*, 48, 805–809.
* Vadas, P. A., and M. J. White. (2010). Validating soil phosphorus routines in the SWAT model. *Transactions of the ASABE*, 53(5), 1469–1476.
