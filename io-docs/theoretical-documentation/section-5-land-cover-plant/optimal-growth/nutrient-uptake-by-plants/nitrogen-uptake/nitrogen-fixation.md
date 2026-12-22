# Nitrogen Fixation

When soil nitrate uptake is insufficient to meet the nitrogen demand of a legume, SWAT+ allows the plant to acquire additional nitrogen via symbiotic fixation. Daily fixation is governed by unsatisfied plant demand, growth stage, soil nitrate concentration, and soil water availability:

$$
N_{\text{fix}} = N_{\text{demand}}\,f_{\text{gr}}\,\min\!\left(f_{\text{sw}},\,f_{\text{no3}},\,1\right) \qquad \text{5:2.3.9}
$$

where:

- $N_{\text{fix}}$ is nitrogen fixed on a given day ($\text{kg N/ha}$).
- $N_{\text{demand}}$ is plant nitrogen demand unmet by soil nitrate uptake ($\text{kg N/ha}$).
- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $f_{\text{sw}}$ is the soil water factor ($0.0\text{–}1.0$).
- $f_{\text{no3}}$ is the soil nitrate inhibition factor ($0.0\text{–}1.0$).

Growth stage follows a trapezoidal curve peaking between $30\%$ and $55\%$ of potential heat units:

$$
f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} \le 0.15 \qquad \text{5:2.3.10}
$$

where:

- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).

$$
f_{\text{gr}} = 6.67\,fr_{\text{PHU}} - 1 \qquad \text{when } 0.15 < fr_{\text{PHU}} \le 0.30 \qquad \text{5:2.3.11}
$$

where:

- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).

$$
f_{\text{gr}} = 1 \qquad \text{when } 0.30 < fr_{\text{PHU}} \le 0.55 \qquad \text{5:2.3.12}
$$

where:

- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).

$$
f_{\text{gr}} = 3.75 - 5\,fr_{\text{PHU}} \qquad \text{when } 0.55 < fr_{\text{PHU}} \le 0.75 \qquad \text{5:2.3.13}
$$

where:

- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).

$$
f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} > 0.75 \qquad \text{5:2.3.14}
$$

where:

- $f_{\text{gr}}$ is the growth stage factor ($0.0\text{–}1.0$).
- $fr_{\text{PHU}}$ is the fraction of potential heat units accumulated by the plant on a given day (dimensionless).

High profile nitrate inhibits fixation linearly between $100$ and $300\,\text{kg NO}_{3}\text{-N/ha}$:

$$
f_{\text{no3}} = 1 \qquad \text{when } NO_3 \le 100 \qquad \text{5:2.3.15}
$$

where:

- $f_{\text{no3}}$ is the soil nitrate inhibition factor ($0.0\text{–}1.0$).
- $NO_3$ is the nitrate content of the soil profile ($\text{kg NO}_{3}\text{-N/ha}$).

$$
f_{\text{no3}} = 1.5 - 0.005\,NO_3 \qquad \text{when } 100 < NO_3 \le 300 \qquad \text{5:2.3.16}
$$

where:

- $f_{\text{no3}}$ is the soil nitrate inhibition factor ($0.0\text{–}1.0$).
- $NO_3$ is the nitrate content of the soil profile ($\text{kg NO}_{3}\text{-N/ha}$).

$$
f_{\text{no3}} = 0 \qquad \text{when } NO_3 > 300 \qquad \text{5:2.3.17}
$$

where:

- $f_{\text{no3}}$ is the soil nitrate inhibition factor ($0.0\text{–}1.0$).
- $NO_3$ is the nitrate content of the soil profile ($\text{kg NO}_{3}\text{-N/ha}$).

Dry soil reduces fixation proportionally to profile water relative to $85\%$ of field capacity:

$$
f_{\text{sw}} = \frac{SW}{0.85\,FC} \qquad \text{5:2.3.18}
$$

where:

- $f_{\text{sw}}$ is the soil water factor ($0.0\text{–}1.0$).
- $SW$ is the amount of water in the soil profile ($\text{mm H}_{2}\text{O}$).
- $FC$ is the water content of the soil profile at field capacity ($\text{mm H}_{2}\text{O}$).

SWAT+ limits this amount to 6 kg N/ha per day and then blends it with the unmet demand, using a fixation coefficient for the crop:

$$
N_{\text{fix,adj}} = c_{\text{fix}}\,N_{\text{fix}} + \left(1 - c_{\text{fix}}\right)\,N_{\text{demand}} \qquad \text{5:2.3.19}
$$

where:

- $N_{\text{fix,adj}}$ is the nitrogen added to the plant by fixation ($\text{kg N/ha}$).
- $c_{\text{fix}}$ is the nitrogen fixation coefficient of the crop (dimensionless).
- $N_{\text{fix}}$ is nitrogen fixed on a given day ($\text{kg N/ha}$).
- $N_{\text{demand}}$ is plant nitrogen demand unmet by soil nitrate uptake ($\text{kg N/ha}$).

A crop with a coefficient of 1 fixes only what the environment allows, while a coefficient near 0 meets most of the shortfall. The result cannot exceed the unmet demand or the basin maximum daily fixation.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.3.9 Nitrogen fixation | $N_{\text{fix}} = N_{\text{demand}}\,f_{\text{gr}}\,\min\!\left(f_{\text{sw}},\,f_{\text{no3}},\,1\right)$ | **Exact match in `pl_nfix`** (`fxr * uno3l`), then limited to `6.` kg N/ha |
| 5:2.3.10 Growth stage factor before 15% | $f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} \le 0.15$ | **Implicit in `pl_nfix`** (`fxg = 0.` default) |
| 5:2.3.11 Growth stage factor, rising | $f_{\text{gr}} = 6.67\,fr_{\text{PHU}} - 1 \qquad \text{when } 0.15 < fr_{\text{PHU}} \le 0.30$ | **Exact match in `pl_nfix`** |
| 5:2.3.12 Growth stage factor, peak | $f_{\text{gr}} = 1 \qquad \text{when } 0.30 < fr_{\text{PHU}} \le 0.55$ | **Exact match in `pl_nfix`** |
| 5:2.3.13 Growth stage factor, falling | $f_{\text{gr}} = 3.75 - 5\,fr_{\text{PHU}} \qquad \text{when } 0.55 < fr_{\text{PHU}} \le 0.75$ | **Exact match in `pl_nfix`** |
| 5:2.3.14 Growth stage factor after 75% | $f_{\text{gr}} = 0 \qquad \text{when } fr_{\text{PHU}} > 0.75$ | **Implicit in `pl_nfix`** (`fxg = 0.` default) |
| 5:2.3.15 Low-nitrate factor | $f_{\text{no3}} = 1 \qquad \text{when } NO_3 \le 100$ | **Exact match in `pl_nfix`** |
| 5:2.3.16 Mid-range nitrate factor | $f_{\text{no3}} = 1.5 - 0.005\,NO_3 \qquad \text{when } 100 < NO_3 \le 300$ | **Exact match in `pl_nfix`** |
| 5:2.3.17 High-nitrate factor | $f_{\text{no3}} = 0 \qquad \text{when } NO_3 > 300$ | **Exact match in `pl_nfix`** |
| 5:2.3.18 Soil water factor | $f_{\text{sw}} = \frac{SW}{0.85\,FC}$ | **Exact match in `pl_nfix`** |
| 5:2.3.19 Crop-weighted fixation | $N_{\text{fix,adj}} = c_{\text{fix}}\,N_{\text{fix}} + \left(1 - c_{\text{fix}}\right)\,N_{\text{demand}}$ | **Added in `pl_nfix`**; limited to `uno3l` and `bsn_prm%nfixmx` |

Symbiotic fixation executes when `pldb(idp)%nfix_co > 1.e-6` inside `pl_nup` (see [Section 3 Fixation](../../../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md) for the call site). Inside [`pl_nfix.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nfix.f90#L48-L87), SWAT+ evaluates unmet demand `uno3l` and Equations 5:2.3.9–5:2.3.18, then blends `fixn` using `nfix_co` and applies `bsn_prm%nfixmx`:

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

Other inputs and state used here: max daily N fixation ($\text{kg N/ha/d}$), held in `bsn_prm%nfixmx` ([n\_fix\_max](../../../../../introduction-1/basin-1/parameters.bsn/n_fix_max.md) in `parameters.bsn`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $c_{\text{fix}}$ | `pldb(idp)%nfix_co` | Fixation coefficient in [plants.plt](../../../../../introduction-1/databases/plants.plt/README.md); fixation runs only when it exceeds `1.e-6` |
| $N_{\text{demand}}$ (kg N/ha) | `uno3l` | `uno3d(ipl) - nplnt(j)` in `pl_nfix` |
| $N_{\text{fix}}$, $N_{\text{fix,adj}}$ (kg N/ha) | `fixn` | Successive values in `pl_nfix` |
| $f_{\text{gr}}$, $f_{\text{sw}}$, $f_{\text{no3}}$ | `fxg`, `fxw`, `fxn` | Computed in `pl_nfix` |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | See [Heat Units](../../../growth-cycle/heat-units/README.md) |
| $NO_3$ (kg N/ha) | `sumn` | Sum of `soil1(j)%mn(l)%no3` over all layers |
| $SW$, $FC$ ($\text{mm H}_{2}\text{O}$) | `soil(j)%sw`, `soil(j)%sumfc` | Profile totals |

### Changes from SWAT 2009

SWAT+ triggers fixation via `pldb(idp)%nfix_co > 1.e-6` rather than integer legume `IDC` classes, blends `Min(6., fxr * uno3l)` with unmet demand `(1 - nfix_co) * uno3l`, and caps daily fixation by `bsn_prm%nfixmx` (`n_fix_max`).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.3.1, Eqs. 5:2.3.9–5:2.3.18 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
