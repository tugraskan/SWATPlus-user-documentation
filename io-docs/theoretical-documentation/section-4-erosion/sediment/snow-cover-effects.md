# Snow Cover Effects

The erosive power of rain and runoff is reduced when snow cover protects the soil surface. During periods when snow is present in an HRU, the theoretical formulation reduces daily MUSLE sediment yield exponentially with snowpack water equivalent:

$$sed = \frac{sed'}{\exp\!\left(\dfrac{3\,SNO}{25.4}\right)} \qquad \text{4:1.3.1}$$

where:

* $sed$ is the snow-adjusted daily sediment yield (metric tons),
* $sed'$ is the sediment yield calculated with MUSLE (metric tons), and
* $SNO$ is the water content of the snow cover (mm H2O).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Snow-cover sediment attenuation | 4:1.3.1 | Unreachable in active code (from source reading). `if (hru(j)%sno_mm > 0.)` intercepts all positive snow cover before the `> 100.` zeroing and exponential attenuation branches. |

Although [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L64-L71) retains Equation 4:1.3.1 in an `else` branch, the leading condition `if (hru(j)%sno_mm > 0.)` intercepts every positive snow water equivalent and only floors `sedyld(j) < 1.e-6` to `0.0`, preventing both the `> 100.` zeroing branch and the exponential reduction (`4:1.3.1`) from executing when snow cover exists:

[`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L64-L71)

```fortran
      !!adjust sediment yield for protection of snow cover
      if (hru(j)%sno_mm > 0.) then
        if (sedyld(j) < 1.e-6) sedyld(j) = 0.0
      else if (hru(j)%sno_mm > 100.) then
        sedyld(j) = 0.
      else
        sedyld(j) = sedyld(j) / Exp(hru(j)%sno_mm * 3. / 25.4)
      end if
```

Because `hru(j)%sno_mm` cannot be both `<= 0.` and `> 100.`, whenever snow is present (`sno_mm > 0.`) the first branch runs without attenuating `sedyld(j)`, whereas when `sno_mm == 0.` the final `else` branch divides by $\exp(0) = 1$.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` | Modified in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L65-L71) (unattenuated for positive `sno_mm` due to branch order) |
| $sed'$ (metric tons) | `sedyld(j)` prior to snow block | Computed by MUSLE in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L55); see [MUSLE](musle/README.md) |
| $SNO$ (mm H2O) | `hru(j)%sno_mm` | HRU snowpack water equivalent; see [Snow Cover](../../section-1-climate/chapter-1-2-atmospheric-water/1-2.4-snow-cover.md) |

### Changes from SWAT 2009

* The exponential snow-cover attenuation equation (Equation 4:1.3.1) is retained in the theoretical formulation, and SWAT+ includes an explicit `100` mm zero-yield branch and a `1.e-6` metric ton floor; the current branch ordering that affects execution is described under **Source Code Implementation** above.

### Related literature

* Arnold, J. G., J. R. Williams, A. D. Nicks, and N. B. Sammons. (1990). *SWRRB: A Basin Scale Simulation Model for Soil and Water Resources Management*. Texas A&M University Press, College Station, TX.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.3, Eq. 4:1.3.1, p. 263. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=288)
