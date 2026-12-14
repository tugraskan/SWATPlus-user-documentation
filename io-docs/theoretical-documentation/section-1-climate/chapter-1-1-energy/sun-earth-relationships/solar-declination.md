---
icon: angle
---

# 1:1.1.2 Solar Declination

The solar declination is the earth's latitude at which incoming solar rays are normal to the earth's surface. The solar declination is zero at the spring and fall equinoxes, approximately +23½° at the northern hemisphere summer solstice, and approximately -23½° at the northern hemisphere winter solstice. A simple formula to calculate solar declination from Perrin de Brichambaut (1975) is:

$$\delta = \sin^{-1} \{0.4\sin [ (2 \pi /365) (d_n - 82) ]\} \qquad \text{1:1.1.2}$$

where $\delta$ is the solar declination ($\text{rad}$) and $d_n$ is the day of year ($\text{d}$).

### Source Code Implementation

**Classification: Direct approximation with a rounded divisor.** [cli_clgen.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L70) evaluates

$$\mathrm{sd}=\sin^{-1}\!\left[0.4\sin\left(\frac{d_n-82}{58.09}\right)\right]$$

where $\mathrm{sd}$ is the code value of $\delta$ ($\text{rad}$) and $d_n$ is the day of year ($\text{d}$).

The divisor 58.09 approximates $365/(2\pi)$. The result `sd` is calculated from `time%day`; it is not a user-entered parameter. The starting day comes from [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) in `time.sim`. The coefficients 0.4, 82, and 58.09 are built into the code.

The [Fortran calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L70) is:

```fortran
sd = Asin(.4 * Sin((Real(time%day) - 82.) / 58.09))  !!365/2pi = 58.09
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Day of year $d_n$ | `time%day` | Simulation date; [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) sets the first day |
| Declination coefficients and scale | `0.4`, `82`, and `58.09` | Built-in constants; not user inputs |
| Solar declination $\delta$ | `sd` | Calculated result in radians; not a user input |

### Changes from SWAT 2009

The description specifies the hemisphere for each solstice. The solar declination equation retains its SWAT 2009 form.
