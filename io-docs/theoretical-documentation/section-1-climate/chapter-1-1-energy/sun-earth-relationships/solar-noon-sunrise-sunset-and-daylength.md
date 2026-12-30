# 1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength

The angle between the line from an observer on the earth to the sun and a vertical line extending upward from the observer is called the zenith angle, $\theta_z$ (Figure 1:1-1a). Solar noon occurs when this angle is at its minimum value for the day.

<figure><img src="../../../../.gitbook/assets/Figure_1-1-1.svg" alt="Diagram of the zenith angle, and of the hour angle at sunrise and sunset seen from above the North Pole"><figcaption><p>Figure 1:1-1: (a) Zenith angle, <span class="math">\theta_z</span>. (b) Hour angle at sunrise and sunset, <span class="math">\omega_s</span>, seen from above the North Pole.</p></figcaption></figure>

For a given geographical position, the relationship between the sun and a horizontal surface on the earth's surface is:

$$\cos\theta_z = \sin\delta\sin\phi + \cos\delta \cos\phi\cos\omega t \qquad \text{1:1.1.3}$$

where:

* $\theta_z$ is the zenith angle ($\text{rad}$),
* $\delta$ is the solar declination ($\text{rad}$),
* $\phi$ is the geographic latitude ($\text{rad}$),
* $\omega$ is the angular velocity of the earth's rotation ($0.2618\ \text{rad h}^{-1}$, or $15^\circ\ \text{h}^{-1}$), and
* $t$ is the solar hour ($\text{h}$).

$t$ equals zero at solar noon, is a positive value in the morning, and is a negative value in the evening. The combined term $\omega t$ is referred to as the hour angle. The same relationship appears in Allen et al. (2006, Eq. 4), whose hour angle is negative in the morning.

Sunrise and sunset occur at equal times before and after solar noon, when the sun is on the horizon ($\theta_z=90^\circ$, so $\cos\theta_z=0$). Setting $\cos\theta_z$ to zero in equation 1:1.1.3 and solving gives the hour angle at sunrise and sunset, $\omega_s$ (Figure 1:1-1b):

$$\omega_s = \cos^{-1}[-\tan\delta \tan\phi] \qquad \text{1:1.1.4}$$

where:

* $\omega_s$ is the hour angle at sunrise and sunset ($\text{rad}$),
* $\delta$ is the solar declination ($\text{rad}$), and
* $\phi$ is the geographic latitude ($\text{rad}$).

The hour angle is $+\omega_s$ at sunrise and $-\omega_s$ at sunset. Allen et al. (2006, Eq. 8) and Allen (1996, Eq. 19a) give the same angle for sunset.

Total daylength, $T_{DL}$, is calculated as:

$$T_{DL} = 2\omega_s/\omega \qquad \text{1:1.1.5}$$

where:

* $T_{DL}$ is the daylength ($\text{h}$),
* $\omega_s$ is the hour angle at sunrise and sunset ($\text{rad}$), and
* $\omega$ is the angular velocity of the earth's rotation ($\text{rad h}^{-1}$).

At latitudes above $66.5^\circ$ or below $-66.5^\circ$, the absolute value of $-\tan\delta\tan\phi$ can exceed 1, placing the sunrise and sunset equation outside its domain. When this happens, there is either no sunrise (winter) or no sunset (summer) and $T_{DL}$ must be assigned a value of 0 or 24 hours, respectively.

To determine the minimum daylength that will occur during the year, equation 1:1.1.5 is solved with the solar declination set to $-23.5^\circ$ (-0.4102 radians) for the northern hemisphere or $+23.5^\circ$ (0.4102 radians) for the southern hemisphere.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Cosine of solar zenith angle | 1:1.1.3 | Direct for sampled solar position (`cosrho(ii)`, clamped at `0.`) in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L92-L113) |
| Sunrise/sunset hour angle | 1:1.1.4 | Direct with polar day/night branches (`h = 0.` or `3.1416`) in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L79-L87) |
| Daily daylength | 1:1.1.5 | Transformed using rounded constant `7.6394` ($\approx 2 / \omega$) in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L88) |
| Minimum annual daylength | Code form | Computed at weather-generator initialization (`daylmn`) in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L131-L133) |

For equation 1:1.1.3, [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L92-L113) evaluates the cosine of the zenith angle, not $\theta_z$ itself, once for each simulation step `ii` (out of `time%step` per day, set by [step in time.sim](../../../../introduction-1/simulation-settings/time.sim/step.md)). It sets nonpositive values to zero. The sampled hour angle is `hr_angle`, and `time%dtm` is minutes per step. The simulation day of year is `time%day`, starting from [day_start in time.sim](../../../../introduction-1/simulation-settings/time.sim/day_start.md). The constant `12.5` places the step midpoints around solar noon only for hourly steps (24 per day); for other step lengths the sampled angles are not centered on noon. These samples only feed the per-step radiation fractions described on [Hourly Solar Radiation](../solar-radiation/1-1.2.4-hourly-solar-radiation.md), which do not currently affect simulated results.

The routine first calculates the [latitude and declination terms](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L92-L93):

```fortran
      ys = wgn_pms(iwgn)%latsin * Sin(sd)
      yc = wgn_pms(iwgn)%latcos * Cos(sd)
```

Then the [time-step calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L109-L111) is:

```fortran
        hr_angle = (12.5 - Real(ii)) * 0.2618 * time%dtm / 60.   !!0.2618 rad/hr
        cosrho(ii) = ys + yc * Cos(hr_angle)
        if (cosrho(ii) <= 0.) cosrho(ii) = 0.
```

For equations 1:1.1.4 and 1:1.1.5, the same routine stores the sunrise and sunset hour angle $\omega_s$ as `h` and converts it to daylength with the constant `7.6394`, which approximates $2/\omega$. The 0 and 3.1416 branches handle polar night and polar day. This is [the calculation in the code](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L79-L88):

```fortran
sdlat = -wgn_pms(iwgn)%latsin * Tan(sd) / wgn_pms(iwgn)%latcos

if (sdlat > 1.) then    !! sdlat will be >= 1. if latitude exceeds +/- 66.5 deg in winter
  h = 0.
elseif (sdlat >= -1.) then
  h = Acos(sdlat)
else
  h = 3.1416         !! latitude exceeds +/- 66.5 deg in summer
endif
wst(iwst)%weat%daylength = 7.6394 * h
```

The same calculation is repeated when [initial plant dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L107-L117) and [plant heat units](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L225-L236) are set up.

SWAT+ also calculates a **minimum annual daylength** during weather-generator initialization. [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L123-L133) evaluates the following unnumbered code equivalent:

$$u=0.4348|\tan\phi|,\qquad h_{\min}=\begin{cases}\cos^{-1}(u),&u<1,\\0,&u\geq1,\end{cases}\qquad \mathrm{daylmn}=7.6394h_{\min}$$

where:

* $u$ is $\tan(23.5^\circ)\,|\tan\phi|$ (dimensionless),
* $h_{\min}$ is the sunset hour angle on the shortest day ($\text{rad}$), and
* $\mathrm{daylmn}$ is the minimum annual daylength ($\text{h}$).

This is used in [plant dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L29); it is separate from the daily `daylength` result. The coefficient `0.4348` approximates $\tan(23.5^\circ)$.

The [Fortran minimum-daylength calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L131-L133) is:

```fortran
x1 = .4348 * Abs(lattan)
if (x1 < 1.) x2 = Acos(x1)
wgn_pms(iwgn)%daylmn = 7.6394 * x2
```

Here `x2` starts at zero earlier in the routine, so it stays zero when `x1` is at least 1.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Latitude $\phi$ | `wgn(iwgn)%lat`, then `latsin` and `latcos` | [latitude in weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/latitude.md), converted from degrees to radians in [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L123-L125) |
| Declination $\delta$ | `sd` | Calculated from day of year by equation 1:1.1.2 |
| Zenith angle $\theta_z$ | `cosrho(ii)` holds $\cos\theta_z$ | Calculated for each simulation step; $\theta_z$ itself is not stored |
| Solar hour $t$ and hour angle $\omega t$ | `hr_angle` = `(12.5 - Real(ii)) * 0.2618 * time%dtm / 60.` | Calculated from the step counter `ii`; $t$ is not stored separately |
| Earth rotation rate $\omega$ | `0.2618` or folded into `7.6394` | Built-in constants |
| Sunrise and sunset hour angle $\omega_s$ | `h` | Calculated result; sunrise and sunset times are not separate outputs |
| Daylength $T_{DL}$ | `wst(iwst)%weat%daylength` | Calculated result |
| Intermediate term $u$ | `x1` | `.4348 * Abs(lattan)` at weather-generator initialization |
| Minimum-day sunset hour angle $h_{\min}$ | `x2` | `Acos(x1)` when `x1 < 1.`, otherwise `0.` |
| Minimum annual daylength | `wgn_pms(iwgn)%daylmn` | Calculated at weather-generator initialization |

### Changes from SWAT 2009

* Relative to the SWAT 2009 documentation, the separate sunrise and sunset time equations are replaced by one equation for the hour angle, $\omega_s$, and daylength is calculated from that angle.
* Latitude comes from the weather generator station instead of the subbasin.

### Related literature

* Allen, R. G. (1996). Assessing integrity of weather data for reference evapotranspiration estimation. *Journal of Irrigation and Drainage Engineering*, 122(2), 97–106. [DOI](https://doi.org/10.1061/%28ASCE%290733-9437%281996%29122%3A2%2897%29)
* Allen, R. G., R. Trezza, and M. Tasumi. (2006). Analytical integrated functions for daily solar radiation on slopes. *Agricultural and Forest Meteorology*, 139(1–2), 55–73, p. 57, Eqs. 4 and 8. [DOI](https://doi.org/10.1016/j.agrformet.2006.05.012) (Eq. 4 gives $\cos\theta_z$ with the opposite sign convention—negative hour angle in the morning—and Eq. 8 gives $\omega_s = \cos^{-1}(-\tan\delta\tan\phi)$).
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:1.1.3, Eqs. 1:1.1.3–1:1.1.6, pp. 31–32. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=53)
