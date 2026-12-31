# Nitrogen Fixation

If nitrate levels in the root zone are insufficient to meet the demand of a legume, SWAT+ allows the plant to obtain additional nitrogen through nitrogen fixation. Nitrogen fixation is calculated as a function of soil water, soil nitrate content and growth stage of the plant.

$$N_{\text{fix}} = N_{\text{demand}}\,f_{\text{gr}}\,\min\!\left(f_{\text{sw}},\,f_{\text{no3}},\,1\right) \qquad \text{5:2.3.9}$$

where:

- $N_{\text{fix}}$ is the amount of nitrogen added to the plant biomass by fixation (kg N/ha)
- $N_{\text{demand}}$ is the plant nitrogen demand not met by uptake from the soil (kg N/ha)
- $f_{\text{gr}}$ is the growth stage factor (0.0–1.0)
- $f_{\text{sw}}$ is the soil water factor
- $f_{\text{no3}}$ is the soil nitrate factor (0.0–1.0)

The maximum amount of nitrogen that can be fixed by the plant on a given day is $N_{\text{demand}}$.

Growth stage exerts the greatest impact on the ability of the plant to fix nitrogen. The growth stage factor is calculated:

$$f_{\text{gr}} = 0 \qquad \text{if } fr_{\text{PHU}} \le 0.15 \qquad \text{5:2.3.10}$$

where:

- $f_{\text{gr}}$ is the growth stage factor
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated for the plant

$$f_{\text{gr}} = 6.67\,fr_{\text{PHU}} - 1 \qquad \text{if } 0.15 < fr_{\text{PHU}} \le 0.30 \qquad \text{5:2.3.11}$$

where:

- $f_{\text{gr}}$ is the growth stage factor
- $fr_{\text{PHU}}$ is the fraction of potential heat units

$$f_{\text{gr}} = 1 \qquad \text{if } 0.30 < fr_{\text{PHU}} \le 0.55 \qquad \text{5:2.3.12}$$

where:

- $f_{\text{gr}}$ is the growth stage factor
- $fr_{\text{PHU}}$ is the fraction of potential heat units

$$f_{\text{gr}} = 3.75 - 5\,fr_{\text{PHU}} \qquad \text{if } 0.55 < fr_{\text{PHU}} \le 0.75 \qquad \text{5:2.3.13}$$

where:

- $f_{\text{gr}}$ is the growth stage factor
- $fr_{\text{PHU}}$ is the fraction of potential heat units

$$f_{\text{gr}} = 0 \qquad \text{if } fr_{\text{PHU}} > 0.75 \qquad \text{5:2.3.14}$$

where:

- $f_{\text{gr}}$ is the growth stage factor
- $fr_{\text{PHU}}$ is the fraction of potential heat units

The growth stage factor is designed to reflect the buildup and decline of nitrogen fixing bacteria in the plant roots during the growing season.

The soil nitrate factor inhibits nitrogen fixation as the presence of nitrate in the soil goes up. The soil nitrate factor is calculated:

$$f_{\text{no3}} = 1 \qquad \text{if } NO3 \le 100 \qquad \text{5:2.3.15}$$

where:

- $f_{\text{no3}}$ is the soil nitrate factor
- $NO3$ is the nitrate content of the soil profile (kg NO₃-N/ha)

$$f_{\text{no3}} = 1.5 - 0.005\,NO3 \qquad \text{if } 100 < NO3 \le 300 \qquad \text{5:2.3.16}$$

where:

- $f_{\text{no3}}$ is the soil nitrate factor
- $NO3$ is the nitrate content of the soil profile (kg NO₃-N/ha)

$$f_{\text{no3}} = 0 \qquad \text{if } NO3 > 300 \qquad \text{5:2.3.17}$$

where:

- $f_{\text{no3}}$ is the soil nitrate factor
- $NO3$ is the nitrate content of the soil profile (kg NO₃-N/ha)

The soil water factor inhibits nitrogen fixation as the soil dries out. The soil water factor is calculated:

$$f_{\text{sw}} = \frac{SW}{0.85\,FC} \qquad \text{5:2.3.18}$$

where:

- $f_{\text{sw}}$ is the soil water factor
- $SW$ is the amount of water in the soil profile (mm H₂O)
- $FC$ is the water content of the soil profile at field capacity (mm H₂O)

SWAT+ then combines this estimate with the unmet demand, using the fixation coefficient of the species. The estimate from equation 5:2.3.9 is limited to 6 kg N/ha in a day:

$$N_{\text{fixed}} = c_{\text{fix}}\,\min\!\left(N_{\text{fix}},\,6\right) + \left(1 - c_{\text{fix}}\right)\,N_{\text{demand}} \qquad \text{5:2.3.19}$$

where:

- $N_{\text{fixed}}$ is the nitrogen supplied by fixation on a given day (kg N/ha)
- $c_{\text{fix}}$ is the nitrogen fixation coefficient of the plant species
- $N_{\text{fix}}$ is the estimate from equation 5:2.3.9 (kg N/ha)
- $N_{\text{demand}}$ is the unmet plant nitrogen demand (kg N/ha)

The result is never more than the unmet demand or the maximum daily fixation set for the basin. Growth stage, soil water, and soil nitrate therefore control only the share $c_{\text{fix}}$; the rest of the unmet demand is supplied regardless of them.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Fixation estimate | 5:2.3.9 | Implemented |
| Growth stage factor | 5:2.3.10–5:2.3.14 | Implemented |
| Soil nitrate factor | 5:2.3.15–5:2.3.17 | Implemented |
| Soil water factor | 5:2.3.18 | Implemented |
| Blend with unmet demand | 5:2.3.19 | SWAT+ equation, not in the SWAT 2009 report; see known implementation issues below |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $N_{\text{fix}}$ | `fxr * uno3l` | Calculated in `pl_nfix` |
| $N_{\text{fixed}}$ | `fixn` | Calculated in `pl_nfix` |
| $N_{\text{demand}}$ | `uno3l` | Demand less the nitrogen [taken from the soil](README.md) |
| $f_{\text{gr}}$ | `fxg` | Calculated in `pl_nfix` |
| $f_{\text{sw}}$ | `fxw` | Calculated in `pl_nfix` |
| $f_{\text{no3}}$ | `fxn` | Calculated in `pl_nfix` |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | Heat unit fraction, for perennials too |
| $NO3$ | `sumn` | Sum of layer nitrate after the plant's uptake |
| $SW$, $FC$ | `soil(j)%sw`, `soil(j)%sumfc` | Profile water above wilting point |
| $c_{\text{fix}}$ | `pldb(idp)%nfix_co` | [nfix_co](../../../../../introduction-1/databases/plants.plt/nfix_co.md) |
| maximum daily fixation | `bsn_prm%nfixmx` | [n_fix_max](../../../../../introduction-1/basin-1/parameters.bsn/n_fix_max.md); 20 when left at zero |

**When it runs.** Fixation is calculated for plants whose [fixation coefficient is above zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L91-L93), and those plants are given [no nitrogen stress](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L104-L105). [pl_nfix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L48-L54):

```fortran
      if (uno3d(ipl) > nplnt(j)) then
        uno3l = uno3d(ipl) - nplnt(j)
      else
        !! if supply is being met, fixation=0 and return
        fixn = 0.
        return
      endif
```

**Water and nitrate factors.** [pl_nfix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L58-L69):

```fortran
      !! compute soil water factor
      fxw = soil(j)%sw / (.85 * soil(j)%sumfc)

      !! compute no3 factor
      sumn = 0.
      fxn = 0.
      do l = 1, soil(j)%nly
        sumn = sumn + soil1(j)%mn(l)%no3
      end do
      if (sumn > 300.) fxn = 0.
      if (sumn > 100. .and. sumn <= 300.) fxn = 1.5 - .005 * sumn
      if (sumn <= 100.) fxn = 1.
```

**Growth stage factor.** [pl_nfix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L72-L79):

```fortran
      fxg = 0.
      if (pcom(j)%plcur(ipl)%phuacc > .15 .and. pcom(j)%plcur(ipl)%phuacc <= .30) then
          fxg = 6.67 * pcom(j)%plcur(ipl)%phuacc - 1.
      endif
      if(pcom(j)%plcur(ipl)%phuacc > .30 .and. pcom(j)%plcur(ipl)%phuacc <= .55) fxg = 1.
      if (pcom(j)%plcur(ipl)%phuacc > .55 .and. pcom(j)%plcur(ipl)%phuacc <= .75) then
         fxg = 3.75 - 5. * pcom(j)%plcur(ipl)%phuacc
      endif
```

**Fixed nitrogen.** [pl_nfix.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L81-L87):

```fortran
      fxr = Min(1., fxw, fxn) * fxg
      fxr = Max(0., fxr)

      fixn = Min(6., fxr * uno3l)
      fixn = pldb(idp)%nfix_co * fixn + (1. - pldb(idp)%nfix_co) * uno3l
      fixn = Min(fixn, uno3l)
      fixn = Min(bsn_prm%nfixmx, fixn)
```

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Fixed nitrogen passed to later plants:** The value `fixn` is cleared once a day and is added after every plant's uptake ([`pl_nup.f90#L95`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L95)), including plants that do not fix nitrogen. A non-fixing plant processed after a legume therefore also receives the legume's fixed nitrogen (from source reading).

</details>

### Changes from SWAT 2009

- The fixed amount blends the estimate with the unmet demand, using a fixation coefficient for each species.
- The estimate is limited to 6 kg N/ha in a day, and the result to a basin maximum.
- Fixation is turned on by the fixation coefficient instead of the plant's land cover class.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 5:2.3.1.1, Equations 5:2.3.9–5:2.3.18, pp. 333–334. The report prints equation 5:2.3.16 with 0.0005 in place of 0.005. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=359)
