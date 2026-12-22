---
icon: people-arrows
---

# 1:1.1.1 Distance between Earth and Sun

The mean Earth–Sun distance is about $1.496 \times 10^8\ \text{km}$, or one astronomical unit ($\text{AU}$). Because the orbit is elliptical, the distance varies through the year. Incoming solar radiation varies approximately with the inverse square of that distance. For most engineering applications, a simple expression used by Duffie and Beckman (1980) is adequate. The [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) gives it for the Earth–Sun distance factor, $E_0$, also called the eccentricity correction factor:

$$E_0=\left(\frac{r_0}{r}\right)^2\approx 1+0.033\cos\left(\frac{2\pi d_n}{365}\right) \qquad \text{1:1.1.1}$$

where:

* $r_0$ is the mean Earth–Sun distance ($\text{AU}$ or $\text{km}$),
* $r$ is the Earth–Sun distance on day $d_n$ ($\text{AU}$ or $\text{km}$), and
* $d_n$ is the day of year ($\text{d}$).

SWAT+ uses the actual day of year, including day 366 in leap years, while the approximation keeps a fixed 365-day scale without forcing February to have 28 days. See **Source Code Implementation** below for the SWAT+ constants and input mappings.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Earth–Sun distance factor | 1:1.1.1 | Direct approximation using built-in divisor `58.09` ($\approx 365 / (2\pi)$) in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L72-L73) |

[`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L72-L73) calculates the factor as:

$$\mathrm{dd}=1+0.033\cos\left(\frac{d_n}{58.09}\right)$$

where:

* $\mathrm{dd}$ is the code value of $E_0$ (dimensionless), and
* $d_n$ is the day of year ($\text{d}$).

The divisor 58.09 approximates $365/(2\pi)$. The code stores the factor as `dd` and uses it in [maximum possible solar radiation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L90-L94); it does not calculate $r$ or $r_0$ separately. $d_n$ comes from the simulation date, whose starting day is set by [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) in `time.sim`. The coefficient `0.033` and divisor `58.09` are built into the code.

[`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L73)

```fortran
      dd = 1.0 + 0.033 * Cos(Real(time%day) / 58.09)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Day of year $d_n$ | `time%day` | Simulation date; [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) sets the first day |
| Earth–Sun distance factor $E_0$ | `dd` | Calculated result used for maximum possible solar radiation |
| Distances $r$ and $r_0$ | No separate code values | Represented by the calculated factor `dd` |

### Related literature

* Allen, R. G., R. Trezza, and M. Tasumi. (2006). Analytical integrated functions for daily solar radiation on slopes. *Agricultural and Forest Meteorology*, 139(1–2), 55–73, p. 56, Eq. 2. [DOI](https://doi.org/10.1016/j.agrformet.2006.05.012) (gives the reciprocal form $d^2=1/\left[1+0.033\cos\left(2\pi\,\mathrm{DOY}/365\right)\right]$ where $1/d^2=E_0$, citing Duffie and Beckman, 1991).
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:1.1, Eq. 1:1.1.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
