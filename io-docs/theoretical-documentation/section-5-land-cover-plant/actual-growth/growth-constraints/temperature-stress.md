# Temperature Stress

Temperature stress is a function of the daily average air temperature and the optimal temperature for plant growth. Near the optimal temperature the plant will not experience temperature stress. However, as the air temperature diverges from the optimum, the plant will begin to experience stress.

Stress is zero at the optimal temperature and rises along a sine curve on both sides of it. It reaches 1.0 at the base temperature and at the same distance above the optimum:

$$tstrs = \begin{cases} 1 - \sin\!\left(1.5707\,\dfrac{\overline{T}_{\text{av}} - T_{\text{base}}}{T_{\text{opt}} - T_{\text{base}}}\right) & \text{when } T_{\text{base}} < \overline{T}_{\text{av}} < 2\,T_{\text{opt}} - T_{\text{base}} \\[2ex] 1 & \text{otherwise} \end{cases} \qquad \text{5:3.1.7}$$

where:

- $tstrs$ is the temperature stress for a given day.
- $\overline{T}_{\text{av}}$ is the mean air temperature for the day (°C).
- $T_{\text{base}}$ is the plant's base, or minimum, temperature for growth (°C).
- $T_{\text{opt}}$ is the plant's optimal temperature for growth (°C).

Figure 5:3-1 shows the fraction of optimal growth, one minus the stress, for a plant with a base temperature of 0 °C and an optimal temperature of 15 °C.

![Figure 5:3-1: Fraction of optimal growth rises along a sine curve from zero at 0 degrees Celsius to one at 15 degrees, then falls back to zero at 30 degrees](../../../../.gitbook/assets/Figure_5-3-1.svg)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Temperature stress | 5:3.1.7 | Sine curve in place of SWAT 2009 equations 5:3.1.2 to 5:3.1.5; see known implementation issues below |

SWAT+ stores one minus the stress, so that 1 means no stress. The routine `pl_tstr` first [calculates the SWAT 2009 exponential curve](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_tstr.f90#L48-L66), including a check for very low minimum temperatures, and then replaces that result with the sine curve in [`pl_tstr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_tstr.f90#L69-L77). The earlier result, including the low-temperature check, has no effect:

```fortran
      rto = (w%tave - pldb(idp)%t_base) / (pldb(idp)%t_opt - pldb(idp)%t_base)
      if (rto > 0. .or. rto < 2.) then
        pcom(j)%plstr(ipl)%strst = Sin(1.5707 * rto)
      else
        pcom(j)%plstr(ipl)%strst = 0.
      end if

      pcom(j)%plstr(ipl)%strst = max (0., pcom(j)%plstr(ipl)%strst)
      pcom(j)%plstr(ipl)%strst = amin1 (1., pcom(j)%plstr(ipl)%strst)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $tstrs$ | `1 - pcom(j)%plstr(ipl)%strst` | Calculated in `pl_tstr` |
| $\overline{T}_{\text{av}}$ | `w%tave` | Daily weather for the HRU |
| $T_{\text{base}}$ | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $T_{\text{opt}}$ | `pldb(idp)%t_opt` | [tmp\_opt](../../../../introduction-1/databases/plants.plt/untitled-6.md) in `plants.plt` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Growth allowed far below the base temperature:** The condition that should limit the sine curve is true for every value, so the sine is evaluated at all temperatures and then limited to the range 0 to 1 ([`pl_tstr.f90#L69-L77`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_tstr.f90#L69-L77)). The result matches the equation above for ordinary temperatures. Because the sine repeats, it becomes positive again far outside that range: for temperatures below the base by more than twice the difference between the optimum and the base, the model allows growth (from source reading).

</details>

### Changes from SWAT 2009

- Stress follows a sine curve instead of the exponential curve of equations 5:3.1.2 to 5:3.1.5, so it rises more gradually on each side of the optimum.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1.2, equations 5:3.1.2–5:3.1.5, pp. 347–348. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
