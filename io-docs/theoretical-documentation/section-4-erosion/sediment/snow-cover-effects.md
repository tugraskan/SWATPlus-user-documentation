# Snow Cover Effects

The erosive power of rain and runoff will be less when snow cover is present than when there is no snow cover. During periods when snow is present in an HRU, the sediment yield is modified using the following relationship:

$$sed = \frac{sed'}{\exp\!\left(\dfrac{3\,SNO}{25.4}\right)} \qquad \text{4:1.3.1}$$

where:

* $sed$ is the sediment yield on a given day (metric tons),
* $sed'$ is the sediment yield calculated with MUSLE (metric tons), and
* $SNO$ is the water content of the snow cover (mm H2O).

A snow cover holding 10 mm of water reduces the sediment yield by about 70 percent, and one holding 20 mm by about 90 percent.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Snow cover adjustment | 4:1.3.1 | In the code, but not applied; see known implementation issues below. |

The adjustment comes just after the [MUSLE](musle/README.md) sediment yield is calculated:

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $sed$ (metric tons) | `sedyld(j)` after the adjustment | Calculated from the equation above |
| $sed'$ (metric tons) | `sedyld(j)` before the adjustment | Calculated by [MUSLE](musle/README.md) |
| $SNO$ (mm H2O) | `hru(j)%sno_mm` | Tracked daily; see [Snow Cover](../../section-1-climate/chapter-1-2-atmospheric-water/1-2.4-snow-cover.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Snow cover does not reduce sediment yield:** the [first test](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_ysed.f90#L65-L66) catches every day with snow and leaves the sediment yield unchanged, except that values below 0.000001 metric tons become zero. The equation is reached only when there is no snow, where it has no effect. A rule that sets sediment yield to zero when the snow holds more than 100 mm of water is never reached. Erosion on snow-covered days is therefore overestimated (from source reading).

</details>

### Changes from SWAT 2009

* The equation is the same.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.3, Eq. 4:1.3.1, p. 263. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=288)
