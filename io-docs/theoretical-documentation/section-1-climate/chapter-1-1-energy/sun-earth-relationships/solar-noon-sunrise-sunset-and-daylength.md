# 🌄 1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength

The angle between the line from an observer on the earth to the sun and a vertical line extending upward from the observer is called the zenith angle, $\theta_z$ (Figure 1:1-1a). Solar noon occurs when this angle is at its minimum value for the day.

<figure><img src="../../../../.gitbook/assets/Figure_1-1-1.svg" alt="Diagram of the zenith angle, and of the hour angle at sunrise and sunset seen from above the North Pole"><figcaption><p>Figure 1:1-1: (a) Zenith angle, <span class="math">\theta_z</span>. (b) Hour angle at sunrise and sunset, <span class="math">\omega_s</span>, seen from above the North Pole.</p></figcaption></figure>

For a given geographical position, the relationship between the sun and a horizontal surface on the earth's surface is:

$$\cos\theta_z = \sin\delta\sin\phi + \cos\delta \cos\phi\cos\omega t \qquad \text{1:1.1.3}$$

where $\delta$ is the solar declination in radians, $\phi$ is the geographic latitude in radians, $\omega$ is the angular velocity of the earth's rotation (0.2618 rad $h^{-1}$ or 15˚ $h^{-1}$), and t is the solar hour. $t$ equals zero at solar noon, is a positive value in the morning, and is a negative value in the evening. The combined term $\omega t$ is referred to as the hour angle. The same relationship appears in Allen et al. (2006, Eq. 4), whose hour angle is negative in the morning.

Sunrise and sunset occur at equal times before and after solar noon, when the sun is on the horizon ($\theta_z=90\degree$, so $\cos\theta_z=0$). Setting $\cos\theta_z$ to zero in equation 1:1.1.3 and solving gives the hour angle at sunrise and sunset, $\omega_s$ (Figure 1:1-1b):

$$\omega_s = \cos^{-1}[-\tan\delta \tan\phi] \qquad \text{1:1.1.4}$$

The hour angle is $+\omega_s$ at sunrise and $-\omega_s$ at sunset. Allen et al. (2006, Eq. 8) and Allen (1996, Eq. 19a) give the same angle, which they call the sunset hour angle.

Total daylength, $T_{DL}$ is calculated:

$$T_{DL} = 2\omega_s/\omega \qquad \text{1:1.1.5}$$

At latitudes above $66.5\degree$ or below $-66.5\degree$, the absolute value of $-\tan\delta\tan\phi$ can exceed 1, placing the sunrise and sunset equation outside its domain. When this happens, there is either no sunrise (winter) or no sunset (summer) and $T_{DL}$ must be assigned a value of 0 or 24 hours, respectively.

To determine the minimum daylength that will occur during the year, equation 1:1.1.5 is solved with the solar declination set to $-23.5\degree$ (-0.4102 radians) for the northern hemisphere or $+23.5\degree$ (0.4102 radians) for the southern hemisphere.

### Source Code Implementation

**Equation 1:1.1.3 — direct for sampled solar position.** [cli_clgen.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L92-L116) computes `ys = sin(phi) sin(sd)` and `yc = cos(phi) cos(sd)`, then evaluates

$$\texttt{cosrho(ii)}=\texttt{ys}+\texttt{yc}\cos(\texttt{hr\_angle}).$$

The routine sets nonpositive values to zero, then [divides each value by the day's total](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L114-L118) to form the fraction of radiation in each time step, `frad`. No other routine in this version of SWAT+ reads `frad`, so these fractions do not currently affect simulated results. The sampled hour angle is `hr_angle = (12.5 - ii) * 0.2618 * time%dtm / 60`; `time%dtm` is minutes per simulation step. The code calculates the cosine of the zenith angle, not $$\theta_z$$ itself.

The routine first calculates the [latitude and declination terms](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L92-L93):

```fortran
ys = wgn_pms(iwgn)%latsin * Sin(sd)
yc = wgn_pms(iwgn)%latcos * Cos(sd)
```

Then the [Fortran time-step calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L109-L111) is:

```fortran
hr_angle = (12.5 - Real(ii)) * 0.2618 * time%dtm / 60.   !!0.2618 rad/hr
cosrho(ii) = ys + yc * Cos(hr_angle)
if (cosrho(ii) <= 0.) cosrho(ii) = 0.
```

**Equation 1:1.1.4.** The routine stores the sunrise and sunset hour-angle magnitude $\omega_s$ as $h$.

**Equation 1:1.1.5 — transformed.** The same routine calculates the hour angle and daylength as

$$x=-\frac{\texttt{latsin}\tan(\texttt{sd})}{\texttt{latcos}},\qquad
h=\begin{cases}
0,&x>1,\\
\cos^{-1}(x),&-1\leq x\leq1,\\
3.1416,&x<-1,
\end{cases}\qquad
\texttt{daylength}=7.6394h.$$

This is [the calculation in the code](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L79-L88). `latsin/latcos` represents $$\tan\phi$$, and 7.6394 approximates $$2/\omega$$. The 0 and 3.1416 branches handle polar night and polar day.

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

SWAT+ also calculates a **minimum annual daylength** during weather-generator initialization. [cli_initwgn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L123-L133) evaluates the following unnumbered code equivalent:

$$u=0.4348|\tan\phi|,\qquad h_{min}=\begin{cases}\cos^{-1}(u),&u<1,\\0,&u\geq1,\end{cases}\qquad \mathrm{daylmn}=7.6394h_{min}.$$

This is used in [plant dormancy](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_dormant.f90#L29); it is separate from the daily `daylength` result. The coefficient 0.4348 approximates $$\tan(23.5^\circ)$$.

The [Fortran minimum-daylength calculation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L131-L133) is:

```fortran
x1 = .4348 * Abs(lattan)
if (x1 < 1.) x2 = Acos(x1)
wgn_pms(iwgn)%daylmn = 7.6394 * x2
```

Here `x2` starts at zero earlier in the routine, so it stays zero when `x1` is at least 1.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Latitude $$\phi$$ | `wgn(iwgn)%lat`, then `latsin` and `latcos` | `latitude` in [weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md), converted from degrees to radians in `cli_initwgn.f90` |
| Declination $$\delta$$ | `sd` | Calculated from day of year by equation 1:1.1.2 |
| Day of year | `time%day` | Simulation date; [day_start](../../../../introduction-1/simulation-settings/time.sim/day_start.md) sets the first day |
| Steps per day | `time%step`, then `time%dtm` | [step](../../../../introduction-1/simulation-settings/time.sim/step.md) in `time.sim`; used for sampled solar position |
| Earth rotation rate $$\omega$$ | `0.2618` or folded into `7.6394` | Built-in constants |
| Hour angle and daylength | `h`, `wst(iwst)%weat%daylength` | Calculated results; sunrise and sunset times are not separate outputs |

### Related literature

[Allen et al. (2006)](https://doi.org/10.1016/j.agrformet.2006.05.012), p. 57, give the same relationships for a horizontal surface. Their Eq. 4 is the cosine of the zenith angle in the form of Equation 1:1.1.3, with their hour angle in place of $$\omega t$$, and their Eq. 8 gives the sunset hour angle as $$\cos^{-1}(-\tan\delta\tan\phi)$$, the angle $\omega_s$ above. Their hour angle is negative in the morning, the opposite of the sign convention used on this page. The constants and polar branches above describe this SWAT+ implementation.

### Changes from SWAT 2009

The sunrise and sunset time equations are replaced by one equation for their hour-angle magnitude $\omega_s$. Daylength now uses this angle in equation 1:1.1.5. Figure 1:1-1 shows both the zenith angle and the sunrise and sunset hour angles.
