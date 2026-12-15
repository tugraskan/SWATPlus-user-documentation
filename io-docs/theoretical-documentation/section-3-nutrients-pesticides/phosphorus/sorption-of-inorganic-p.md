# Sorption of Inorganic P

After soluble P fertilizer is applied, solution P concentration drops quickly through reaction with the soil, and then declines much more slowly over several years (Barrow and Shaw, 1975; Munns and Fox, 1976; Rajan and Fox, 1972; Sharpley, 1982). SWAT+ represents the fast reaction as a rapid equilibrium between the solution (labile) pool and an "active" mineral pool, and the slow reaction as a slow equilibrium between the active and a "stable" mineral pool. The pool structure follows Jones et al. (1984). SWAT+ offers two parameterizations of these exchanges: a static model that uses a user-supplied phosphorus availability index, and the optional Vadas and White (2010) dynamic model.

Equilibration between the solution and active pools is governed by the phosphorus availability index, the fraction of added fertilizer P that remains in solution after the rapid reaction period. Jones et al. (1984) recommend the incubation method of Sharpley et al. (1984): soluble P is added to the soil as K$_2$HPO$_4$, the soil is repeatedly wetted and dried over about six months, and solution P is then extracted with anion exchange resin. The index is

$$pai=\frac{P_{solution,f}-P_{solution,i}}{fert_{min,P}} \qquad \text{3:2.3.1}$$

where $pai$ is the phosphorus availability index (dimensionless), $P_{solution,f}$ and $P_{solution,i}$ are the solution P after incubation and before fertilization, and $fert_{min,P}$ is the soluble P fertilizer added to the sample (all in the same mass units).

### Static Sorption Model

Exchange between the solution and active pools is driven by the departure of solution P from its equilibrium with the active pool:

$$P_{sol|act,ly}=0.1\left(P_{solution,ly}-minP_{act,ly}\frac{pai}{1-pai}\right) \quad \text{if } P_{solution,ly}>minP_{act,ly}\frac{pai}{1-pai} \qquad \text{3:2.3.2}$$

$$P_{sol|act,ly}=0.6\left(P_{solution,ly}-minP_{act,ly}\frac{pai}{1-pai}\right) \quad \text{if } P_{solution,ly}<minP_{act,ly}\frac{pai}{1-pai} \qquad \text{3:2.3.3}$$

where $P_{sol|act,ly}$ is the P transferred between the solution and active pools (kg P/ha), $P_{solution,ly}$ is solution P (kg P/ha), $minP_{act,ly}$ is active mineral P (kg P/ha), and $pai$ is the availability index. A positive value moves P from solution to the active pool, and a negative value moves P from the active pool to solution. The transfer is 10 % of the imbalance when solution P is in excess and 60 % when solution P is deficient, so release from the active pool to solution is six times faster than uptake into it.

The slow reaction assumes that at equilibrium the stable pool is four times the active pool:

$$P_{act|sta,ly}=\beta_{eqP}\left(4\,minP_{act,ly}-minP_{sta,ly}\right) \quad \text{if } minP_{sta,ly}<4\,minP_{act,ly} \qquad \text{3:2.3.4}$$

$$P_{act|sta,ly}=0.1\,\beta_{eqP}\left(4\,minP_{act,ly}-minP_{sta,ly}\right) \quad \text{if } minP_{sta,ly}>4\,minP_{act,ly} \qquad \text{3:2.3.5}$$

where $P_{act|sta,ly}$ is the P transferred between the active and stable pools (kg P/ha), $\beta_{eqP}$ is the slow equilibration rate constant (d$^{-1}$), $minP_{act,ly}$ and $minP_{sta,ly}$ are the active and stable mineral P (kg P/ha). A positive value moves P from the active to the stable pool; reverse flow is one tenth as fast. The rate constant is 0.01 d$^{-1}$ in SWAT+, not the 0.0006 d$^{-1}$ of SWAT 2009.

### Dynamic Sorption Model

The Vadas and White (2010) option replaces the fixed availability index with a value that depends on soil properties and solution P concentration (concentrations in mg P/kg soil):

$$pai^{*}=0.43-0.045\ln\left(clay\right)+0.001\,C_{sol}-0.035\,orgC$$

$$pai_{t}=\frac{29\,pai_{t-1}+pai^{*}}{30}$$

where $pai^{*}$ is the instantaneous availability index, $clay$ is clay content (%), $C_{sol}$ is solution P concentration (mg P/kg), $orgC$ is soil organic carbon (%), and $pai_{t}$ and $pai_{t-1}$ are the 30-day exponentially smoothed index today and yesterday. Soil with no clay uses a fixed index of 0.4.

With the imbalance $R_{ly}=P_{solution,ly}-minP_{act,ly}\,pai_{t}/(1-pai_{t})$, the solution–active transfer is scaled by a coefficient that depends on the direction of the imbalance and a soil-water factor $f_{w}$:

$$P_{sol|act,ly}=k_{in}\,f_{w}\,R_{ly} \quad (R_{ly}\ge 0), \qquad P_{sol|act,ly}=k_{out}\,f_{w}\,R_{ly} \quad (R_{ly}<0)$$

$$k_{in}=\alpha\,n^{\,-0.238\ln\alpha-1.126}, \qquad \alpha=0.918\,e^{-4.603\,pai_{t}}, \qquad k_{out}=\left(0.79-1.08\,pai_{t}\right)e^{-0.29}$$

where $k_{in}$ and $k_{out}$ are the dimensionless transfer fractions for movement into and out of the active pool, $n$ is the number of consecutive days that solution P has been in excess (1 when the count is zero), $f_{w}$ is the ratio of soil water to field capacity (dimensionless, so that transformations slow in dry soil), and the remaining symbols are as above.

The active–stable exchange uses a stable-to-active ratio that depends on active P and a rate constant that depends on calcium carbonate:

$$ssp^{*}=25.044\left[minP_{act}'\left(1+\frac{pai_{t}}{1-pai_{t}}\right)\right]^{-0.3833}, \qquad ssp_{t}=\frac{ssp^{*}+99\,ssp_{t-1}}{100}$$

$$k_{as}=0.0023\,CaCO_{3}+0.005, \qquad P_{act|sta,ly}=k_{as}\,f_{w}\left[ssp_{t}\,minP_{act,ly}\left(1+\frac{pai_{t}}{1-pai_{t}}\right)-minP_{sta,ly}\right]$$

where $ssp^{*}$ and $ssp_{t}$ are the instantaneous and 100-day smoothed stable-to-active ratios (dimensionless), $minP_{act}'$ is active mineral P concentration (mg P/kg), $CaCO_{3}$ is calcium carbonate content (%), $k_{as}$ is the active–stable rate constant (d$^{-1}$), and the other symbols are as above. Total soil P above a threshold suspends transformations, and a water-soluble pool equal to one fifth of the solution pool is diagnosed after the exchange.

### Source Code Implementation

**Classification: Modified.** The static model keeps the structure of 3:2.3.2–3:2.3.5 but uses a different slow rate constant and bounds the transfers. The dynamic model is a SWAT+ addition without a SWAT 2009 equation number. The routine selection via [`soil_p`](../../../introduction-1/basin-1/codes.bsn/soil_p.md) in `hru_control` (`nut_pminrl2` when `sol_P_model == 1`, otherwise `nut_pminrl`) is shown in the [Phosphorus overview](README.md).

**Static model.** The exchange is applied to every soil layer each day in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L34-L58), with the slow rate constant declared in [`nut_pminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20). The solution-to-active transfer is capped at the solution pool, the active-to-stable transfer is capped at the active pool, and each pool is floored at zero after the update. A negative solution–active transfer has no cap tied to the active pool, so when the availability index exceeds about 0.625 the release can exceed the active pool and the zero floor then creates P (source reading, not run-confirmed):

[nut_pminrl.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L20-L20)

```fortran
      real, parameter :: bk = 0.01      !              |was .0006
```

[nut_pminrl.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl.f90#L34-L58)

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

**Dynamic model.** In [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L46-L53) pools are floored at $10^{-6}$ kg P/ha and converted to mg P/kg:

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L46-L53)

```fortran
    if (soil1(j)%mp(l)%lab <= 1.e-6) soil1(j)%mp(l)%lab = 1.e-6
    if (soil1(j)%mp(l)%act <= 1.e-6) soil1(j)%mp(l)%act = 1.e-6
      if (soil1(j)%mp(l)%sta <= 1.e-6) soil1(j)%mp(l)%sta = 1.e-6

!! Convert kg/ha to ppm so that it is more meaningful to compare between soil layers
      solp = soil1(j)%mp(l)%lab / soil(j)%phys(l)%conv_wt
      actpp = soil1(j)%mp(l)%act / soil(j)%phys(l)%conv_wt
      stap = soil1(j)%mp(l)%sta / soil(j)%phys(l)%conv_wt
```

The availability index is computed, bounded to 0.1–0.7, smoothed and stored in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L57-L74):

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L57-L74)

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

The solution–active transfer is computed in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L78-L118). The coefficient $k_{in}$ is bounded to 0.1–0.5 (the in-code comment says 0.05–0.5), $k_{out}$ to 0.1–1, and the day counter of the deficit branch is stored but never read. The caps `Max(rmp1, -lab)` and `Min(rmp1, act)` cannot change $R_{ly}$ as written:

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L78-L118)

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

The active–stable transfer is in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L121-L143); $k_{as}$ is bounded to 0.002–0.05, $ssp^{*}$ to 0.7–10, and no cap on the transfer is applied:

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L121-L143)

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

The soil-water factor is bounded to 0.25–1 in [`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L146-L150):

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L146-L150)

```fortran
         wetness = (soil(j)%phys(l)%st/soil(j)%phys(l)%fc) !! range from 0-1 1 = field cap
         if (wetness >1.)  wetness = 1.
         if (wetness <0.25)  wetness = 0.25
         rmp1 = rmp1 * wetness
         roc  = roc  * wetness
```

The pools are updated only when total P is below 10,000 mg P/kg; the diagnostic sums are accumulated either way ([`nut_pminrl2.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L153-L167)):

[nut_pminrl2.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_pminrl2.f90#L153-L167)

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
| $pai$ (static) | `hru(j)%nut%psp` | [`p_avail`](../../../introduction-1/basin-1/parameters.bsn/p_avail.md) in `parameters.bsn` |
| $pai_{t}$, $pai^{*}$ | `psp`, `soil(j)%ly(l)%psp_store` | Computed daily; initialized as in [Initialization of Soil Phosphorus Levels](phosphorus-cycle/initialization-of-soil-phosphorus-levels.md) |
| $P_{solution}$, $minP_{act}$, $minP_{sta}$ | `soil1(j)%mp(l)%lab`, `%act`, `%sta` | Soil P pools (kg P/ha) |
| $C_{sol}$, $minP_{act}'$ | `solp`, `actpp` | Pools divided by `soil(j)%phys(l)%conv_wt` (mg P/kg) |
| $clay$ | `soil(j)%phys(l)%clay` | [`clay`](../../../introduction-1/soils/soils.sol/clay.md) in `soils.sol` |
| $orgC$ | `soil1(j)%cbn(l)` | [`carbon`](../../../introduction-1/soils/soils.sol/carbon.md) in `soils.sol` |
| $CaCO_{3}$ | `soil(j)%ly(l)%cal` | [`caco3`](../../../introduction-1/soils/soils.sol/caco3.md) in `soils.sol` |
| $\beta_{eqP}$ (static) | `bk` | Built-in constant 0.01 |
| $ssp_{t}$, $ssp_{t-1}$ | `ssp`, `soil(j)%ly(l)%ssp_store` | Computed daily |
| $n$, $f_{w}$ | `a_days`, `wetness` | Day counter and soil-water ratio |
| $P_{sol|act,ly}$, $P_{act|sta,ly}$ | `rmp1`, `roc` | Reported as [`lab_min_p`](../../../swat+-output-files/nutrient-balance/lab_min_p.md) and [`act_sta_p`](../../../swat+-output-files/nutrient-balance/act_sta_p.md) |

### Changes from SWAT 2009

* The slow active–stable rate constant is 0.01 d$^{-1}$ in the static model instead of 0.0006 d$^{-1}$, and both exchanges are capped by the source pool (3:2.3.2–3:2.3.5 otherwise retained).
* The optional Vadas and White (2010) dynamic model is new and has no SWAT 2009 equivalent; it adds smoothed availability and stable-pool ratios, time- and moisture-dependent transfer coefficients, and a total-P cut-off.

### Related literature

* Jones et al. (1984) and Sharpley et al. (1984) give the three-pool structure and the availability index used by the static model.
* Vadas and White (2010) give the dynamic model.
* Barrow and Shaw (1975), Munns and Fox (1976), Rajan and Fox (1972) and Sharpley (1982) describe the fast and slow P sorption reactions.
