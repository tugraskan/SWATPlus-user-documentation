---
icon: angle
---

# 1:1.1.2 Solar Declination

The solar declination is the Earth's latitude at which incoming solar rays are normal to the Earth's surface. The solar declination is zero at the spring and fall equinoxes, approximately +23½° at the northern hemisphere summer solstice, and approximately -23½° at the northern hemisphere winter solstice. Together with latitude, it determines the length of the day and the amount of solar radiation reaching a location. A simple formula to calculate solar declination from Perrin de Brichambaut (1975) is:

$$\delta = \sin^{-1} \{0.4\sin [ (2 \pi /365) (d_n - 82) ]\} \qquad \text{1:1.1.2}$$

where:

* $\delta$ is the solar declination ($\text{rad}$), and
* $d_n$ is the day of year ($\text{d}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Solar declination | 1:1.1.2 | Direct approximation with rounded divisor `58.09` ($\approx 365 / (2\pi)$) in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L70) |

The divisor `58.09` approximates $365/(2\pi)$. The result `sd` is calculated from `time%day` and used for daylength and maximum possible solar radiation; the same formula is repeated when [initial plant dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L107) and [plant heat units](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L225) are set up. It is not a user-entered parameter. The starting day comes from [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) in `time.sim`. The coefficients `0.4`, `82`, and `58.09` are built into the code.

Simplified HRUs also calculate a [monthly declination with different constants](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_lte_control.f90#L149-L160), but the daylength angle derived from it is not used, so it has no effect on results.

[`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L70)

```fortran
      sd = Asin(.4 * Sin((Real(time%day) - 82.) / 58.09))  !!365/2pi = 58.09
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Day of year $d_n$ | `time%day` | Simulation date; [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) sets the first day |
| Solar declination $\delta$ | `sd` | Calculated result in radians; not a user input |

### Changes from SWAT 2009

* The equation is unchanged.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:1.1.2, Eq. 1:1.1.2, pp. 30–31. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=52)
* Perrin de Brichambaut, Chr. (1975). *Cahiers A.F.E.D.E.S.*, supplément au no. 1. Editions Européennes Thermique et Industrie, Paris.
