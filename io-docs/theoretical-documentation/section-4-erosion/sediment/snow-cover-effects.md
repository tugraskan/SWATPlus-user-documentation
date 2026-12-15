# Snow Cover Effects

The erosive power of rain and runoff is reduced when snow cover protects the soil surface. When snow cover is present in an HRU, SWAT theoretical formulation reduces daily MUSLE sediment yield exponentially with snowpack water equivalent:

$$sed = \frac{sed'}{\exp\!\left(\dfrac{3\,SNO}{25.4}\right)} \qquad \text{4:1.3.1}$$

where $sed$ is the snow-adjusted daily sediment yield (metric tons), $sed'$ is the unadjusted daily MUSLE sediment yield (metric tons), and $SNO$ is the water content of the snow cover ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Unreachable in active code (from source reading).** Although `ero_ysed` retains Equation 4:1.3.1 in an `else` branch, the leading condition `if (hru(j)%sno_mm > 0.)` intercepts every positive snow water equivalent and only floors `sedyld(j) < 1.e-6` to `0.0`, preventing both the `> 100.` zeroing branch and the exponential reduction (`4:1.3.1`) from executing when snow cover exists.

Snow-cover sediment adjustment appears in [`ero_ysed.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L64-L71):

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
| $sed$ (metric tons) | `sedyld(j)` | Modified in `ero_ysed` (unattenuated for positive `sno_mm` due to branch order) |
| $SNO$ ($\text{mm H}_{2}\text{O}$) | `hru(j)%sno_mm` | HRU snowpack water equivalent; see [Snow Cover](../../section-1-climate/chapter-1-2-atmospheric-water/1-2.4-snow-cover.md) |

### Related literature

Equation 4:1.3.1 carries over the exponential snow-protection relationship from SWAT 2009 / SWRRB (Arnold et al., 1990).

### Changes from SWAT 2009

While SWAT 2009 applied Equation 4:1.3.1 whenever snow was present (`sno_mm <= 100.`) and set sediment yield to zero above 100 mm, SWAT+ inserts `if (hru(j)%sno_mm > 0.)` ahead of both `else if` and `else`, making the exponential snow-cover attenuation unreachable in active execution (from source reading).
