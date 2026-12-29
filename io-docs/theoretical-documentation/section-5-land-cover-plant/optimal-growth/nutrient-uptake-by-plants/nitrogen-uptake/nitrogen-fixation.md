# Nitrogen Fixation

When soil nitrate uptake is insufficient to meet the nitrogen demand of a legume, SWAT+ allows the plant to acquire additional nitrogen via symbiotic fixation. Daily fixation is governed by unsatisfied plant demand, growth stage, soil nitrate concentration, and soil water availability:

$$N_{\text{fix}} = N_{\text{demand}}\,f_{\text{gr}}\,\min\!\left(f_{\text{sw}},\,f_{\text{no3}},\,1\right) \qquad \text{5:2.3.9}$$

where $N_{\text{fix}}$ is nitrogen fixed on a given day ($\text{kg N/ha}$), $N_{\text{demand}}$ is plant nitrogen demand unmet by soil nitrate uptake ($\text{kg N/ha}$), $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$), $f_{\text{sw}}$ is the soil water factor ($0.0\text{–}1.0$), and $f_{\text{no3}}$ is the soil nitrate inhibition factor ($0.0\text{–}1.0$).

Growth stage follows a trapezoidal curve peaking between $30\%$ and $55\%$ of potential heat units:

$$f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} \le 0.15 \qquad \text{5:2.3.10}$$

$$f_{\text{gr}} = 6.67\,fr_{\text{PHU}} - 1 \qquad \text{when } 0.15 < fr_{\text{PHU}} \le 0.30 \qquad \text{5:2.3.11}$$

$$f_{\text{gr}} = 1 \qquad \text{when } 0.30 < fr_{\text{PHU}} \le 0.55 \qquad \text{5:2.3.12}$$

$$f_{\text{gr}} = 3.75 - 5\,fr_{\text{PHU}} \qquad \text{when } 0.55 < fr_{\text{PHU}} \le 0.75 \qquad \text{5:2.3.13}$$

$$f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} > 0.75 \qquad \text{5:2.3.14}$$

High root-zone nitrate inhibits fixation linearly between $100$ and $300\,\text{kg NO}_{3}\text{-N/ha}$:

$$f_{\text{no3}} = 1 \qquad \text{when } NO_3 \le 100 \qquad \text{5:2.3.15}$$

$$f_{\text{no3}} = 1.5 - 0.005\,NO_3 \qquad \text{when } 100 < NO_3 \le 300 \qquad \text{5:2.3.16}$$

$$f_{\text{no3}} = 0 \qquad \text{when } NO_3 > 300 \qquad \text{5:2.3.17}$$

Dry soil reduces fixation proportionally to profile water relative to $85\%$ of field capacity:

$$f_{\text{sw}} = \frac{SW}{0.85\,FC} \qquad \text{5:2.3.18}$$

where $SW$ and $FC$ are profile soil water and field capacity ($\text{mm H}_{2}\text{O}$). In SWAT+, the raw fixation amount is capped at $6\,\text{kg N/ha/day}$, blended with total unmet demand using crop fixation coefficient $nfix\_co$, and bounded by basin maximum daily fixation.

### Source Code Implementation

**Classification: Modified implementation (`pl_nfix` adds `nfix_co` blend and `nfixmx` basin cap).**

Symbiotic fixation executes when `pldb(idp)%nfix_co > 1.e-6` inside `pl_nup` (call site in [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L91-L93)). Inside [`pl_nfix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L48-L87), SWAT+ evaluates unmet demand `uno3l` and Equations 5:2.3.9–5:2.3.18, then blends `fixn` using `nfix_co` and applies `bsn_prm%nfixmx`:

```fortran
      if (uno3d(ipl) > nplnt(j)) then
        uno3l = uno3d(ipl) - nplnt(j)
      else
        !! if supply is being met, fixation=0 and return
        fixn = 0.
        return
      endif

!! compute fixation as a function of no3, soil water, and growth stage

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

      !! compute growth stage factor
      fxg = 0.
      if (pcom(j)%plcur(ipl)%phuacc > .15 .and. pcom(j)%plcur(ipl)%phuacc <= .30) then
          fxg = 6.67 * pcom(j)%plcur(ipl)%phuacc - 1.
      endif
      if(pcom(j)%plcur(ipl)%phuacc > .30 .and. pcom(j)%plcur(ipl)%phuacc <= .55) fxg = 1.
      if (pcom(j)%plcur(ipl)%phuacc > .55 .and. pcom(j)%plcur(ipl)%phuacc <= .75) then
         fxg = 3.75 - 5. * pcom(j)%plcur(ipl)%phuacc
      endif

      fxr = Min(1., fxw, fxn) * fxg
      fxr = Max(0., fxr)

      fixn = Min(6., fxr * uno3l)
      fixn = pldb(idp)%nfix_co * fixn + (1. - pldb(idp)%nfix_co) * uno3l
      fixn = Min(fixn, uno3l)
      fixn = Min(bsn_prm%nfixmx, fixn)
```

Note at line 68 that the code implements `1.5 - 0.005 * sumn` (`fxn = 0` at `300 kg NO3-N/ha`, correcting the `0.0005` typographical error in legacy text), and line 85 interpolates between environmentally limited `fixn` and full `uno3l` via `nfix_co` (`0.5` typical legume default).

Table: SWAT+ input variables that pertain to symbiotic nitrogen fixation.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Crop fixation coefficient | `pldb(idp)%nfix_co` | Triggers `pl_nfix` (`> 1.e-6`) and blends fixation weight (`0.5` default in `plants.plt`) |
| Max daily N fixation ($\text{kg N/ha/d}$) | `bsn_prm%nfixmx` | [n\_fix\_max](../../../../../introduction-1/basin-1/parameters.bsn/n_fix_max.md) in `parameters.bsn` |
| Daily fixed nitrogen ($\text{kg N/ha}$) | `fixn` | Computed in `pl_nfix` and added to plant N in `pl_nup` |

### Related literature

Legume nitrogen fixation response functions follow Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ triggers fixation via `pldb(idp)%nfix_co > 1.e-6` rather than integer legume `IDC` classes, blends `Min(6., fxr * uno3l)` with unmet demand `(1 - nfix_co) * uno3l`, and caps daily fixation by `bsn_prm%nfixmx` (`n_fix_max`).
