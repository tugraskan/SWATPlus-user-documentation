# Rainfall Erodibility Index

The value of $EI_{\text{USLE}}$ for a given rainstorm is the product of total storm kinetic energy and the maximum 30-minute rainfall intensity (Wischmeier and Smith, 1978). The storm energy indicates the volume of rainfall and runoff, while the 30-minute intensity indicates the prolonged peak rates of detachment and runoff:

$$EI_{\text{USLE}} = E_{\text{storm}}\,I_{30} \qquad \text{4:1.2.2}$$

where:

* $EI_{\text{USLE}}$ is the rainfall erosion index ($0.017\text{ m metric ton cm/(m}^{2}\text{ hr)}$),
* $E_{\text{storm}}$ is total storm kinetic energy ($0.0017\text{ m metric ton/m}^{2}$), and
* $I_{30}$ is the maximum 30-minute intensity (mm/hr).

The energy of a rainstorm is a function of the amount of rain and of all the storm's component intensities. Because rainfall is provided to the model in daily totals, rainfall intensity variation with time is assumed to be exponentially distributed:

$$i_t = i_{mx}\exp\!\left(-\frac{t}{k_i}\right) \qquad \text{4:1.2.3}$$

where:

* $i_t$ is rainfall intensity at time $t$ (mm/hr),
* $i_{mx}$ is the maximum rainfall intensity (mm/hr),
* $t$ is time (hr), and
* $k_i$ is the decay constant for rainfall intensity (hr).

The USLE unit energy equation is:

$$E_{\text{storm}} = \Delta R_{\text{day}}\left(12.1 + 8.9\log_{10}\!\left[\frac{\Delta R_{\text{day}}}{\Delta t}\right]\right) \qquad \text{4:1.2.4}$$

where:

* $E_{\text{storm}}$ is storm kinetic energy during interval $\Delta t$, before the division by 1000 in Equation 4:1.2.6,
* $\Delta R_{\text{day}}$ is the amount of rainfall during the time interval (mm H2O), and
* $\Delta t$ is the time interval (hr).

This equation may be expressed analytically as:

$$E_{\text{storm}} = 12.1\int_0^{\infty} i_t\,dt + 8.9\int_0^{\infty} i_t\log_{10}i_t\,dt \qquad \text{4:1.2.5}$$

where:

* $E_{\text{storm}}$ is total storm kinetic energy, before the division by 1000 in Equation 4:1.2.6,
* $i_t$ is rainfall intensity at time $t$ (mm/hr), and
* $t$ is time (hr).

Combining Equations 4:1.2.3 and 4:1.2.5 and integrating gives the equation for estimating daily rainfall energy:

$$E_{\text{storm}} = \frac{R_{\text{day}}}{1000}\left(12.1 + 8.9\left(\log_{10}[i_{mx}] - 0.4343\right)\right) \qquad \text{4:1.2.6}$$

where:

* $E_{\text{storm}}$ is daily storm kinetic energy ($0.0017\text{ m metric ton/m}^{2}$),
* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O), and
* $i_{mx}$ is the maximum rainfall intensity (mm/hr).

To compute $i_{mx}$, Equation 4:1.2.3 is integrated to give total precipitation and cumulative depth at time $t$:

$$R_{\text{day}} = i_{mx}\,k_i \qquad \text{4:1.2.7}$$

where:

* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O),
* $i_{mx}$ is the maximum rainfall intensity (mm/hr), and
* $k_i$ is the decay constant for rainfall intensity (hr).

$$R_t = R_{\text{day}}\left(1 - \exp\!\left[-\frac{t}{k_i}\right]\right) \qquad \text{4:1.2.8}$$

where:

* $R_t$ is the amount of rain falling during time interval $t$ (mm H2O),
* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O),
* $t$ is the time interval (hr), and
* $k_i$ is the decay constant for rainfall intensity (hr).

The maximum half-hour rainfall for the precipitation event is known from the maximum half-hour rainfall fraction (see [Maximum Half-Hour Rainfall](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) and [Chapter 1:3](../../../section-1-climate/chapter-1-3-weather-generator/1-3.2-maximum-half-hour-rainfall/README.md)):

$$R_{0.5} = \alpha_{0.5}\,R_{\text{day}} \qquad \text{4:1.2.9}$$

where:

* $R_{0.5}$ is the maximum half-hour rainfall (mm H2O),
* $\alpha_{0.5}$ is the maximum half-hour rainfall expressed as a fraction of daily rainfall (dimensionless), and
* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O).

Substituting Equations 4:1.2.7 and 4:1.2.9 into Equation 4:1.2.8 at $t = 0.5\text{ hr}$ and solving for maximum intensity gives:

$$i_{mx} = -2\,R_{\text{day}}\ln\!\left(1 - \alpha_{0.5}\right) \qquad \text{4:1.2.10}$$

where:

* $i_{mx}$ is the maximum rainfall intensity (mm/hr),
* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O), and
* $\alpha_{0.5}$ is the maximum half-hour rainfall expressed as a fraction of daily rainfall (dimensionless).

The maximum 30-minute intensity is calculated:

$$I_{30} = 2\,\alpha_{0.5}\,R_{\text{day}} \qquad \text{4:1.2.11}$$

where:

* $I_{30}$ is the maximum 30-minute intensity (mm/hr),
* $\alpha_{0.5}$ is the maximum half-hour rainfall expressed as a fraction of daily rainfall (dimensionless), and
* $R_{\text{day}}$ is the amount of precipitation falling on a given day (mm H2O).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Rainfall erodibility index | 4:1.2.2, 4:1.2.6, 4:1.2.10, 4:1.2.11 | Direct; see known implementation issues below. |
| Derivation of storm energy and intensity | 4:1.2.3–4:1.2.5, 4:1.2.7–4:1.2.9 | Not computed separately. These steps lead to the equations above. |

SWAT+ calculates the index on days with both [surface runoff](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L69-L70) and precipitation. On other days it is [zero](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/varinit.f90#L118):

[`ero_eiusle.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L60)

```fortran
      if (w%precip > 1.e-4) then
        xb = -2. * Log(1. - wst(iwst)%weat%precip_half_hr)
        pkrf30 = 2. * w%precip * wst(iwst)%weat%precip_half_hr
        pkrf = xb * w%precip
        usle_ei = w%precip * (12.1 + 8.9 * (Log10(pkrf) - .4343)) * pkrf30 / 1000.
        if (usle_ei < 1.e-4) usle_ei = 0.
        usle_eifac(j) = usle_ei
      endif
```

The index is used in the [USLE](README.md) soil loss, which is for comparison only. It does not affect MUSLE sediment yield.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $EI_{\text{USLE}}$ | `usle_ei` | Calculated from the equations above |
| $E_{\text{storm}}$ | `w%precip * (12.1 + 8.9 * (Log10(pkrf) - .4343)) / 1000.` | Calculated within the index equation |
| $I_{30}$ (mm/hr) | `pkrf30` | Calculated from the equation above |
| $i_{mx}$ (mm/hr) | `pkrf` | Calculated from the equation above |
| $R_{\text{day}}$ (mm H2O) | `w%precip` | Daily precipitation at the HRU's weather station |
| $\alpha_{0.5}$ | `wst(iwst)%weat%precip_half_hr` | Generated daily; see [Maximum Half-Hour Rainfall](../../../section-1-climate/chapter-1-2-atmospheric-water/1-2.2-maximum-half-hour-rainfall.md) |
| $i_t$, $t$, $k_i$, $\Delta R_{\text{day}}$, $\Delta t$, $R_t$, $R_{0.5}$ | Not computed | Used only in the derivation |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Snowfall is treated as erosive rain:** the index uses [all precipitation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ero_eiusle.f90#L53-L57), including precipitation that SWAT+ has [added to the snowpack](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_snom.f90#L54-L60). If a snowy day also has runoff, for example from snowmelt or upslope, the USLE soil loss is overestimated (from source reading).
* **The index does not reach the tile drainage calculation:** with the DRAINMOD option of [tiledrain](../../../../introduction-1/basin-1/codes.bsn/tiledrain.md), the index is meant to wear down tillage roughness over time. The [tillage flag](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_depstor.f90#L61-L67) that starts this is never switched on, so the roughness stays at its [starting value of 20 mm](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero0.f90#L30) (from source reading).

</details>

### Changes from SWAT 2009

* The equations are the same. The constant in Equation 4:1.2.6 is 0.4343; the report rounds it to 0.434.
* The inputs for the other USLE factors (Table 4:1-6 in the report) are the same as for MUSLE. Table 4:1-5 on the [Coarse Fragment Factor](../musle/coarse-fragment-factor.md) page lists the SWAT+ files.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.2.1, Eqs. 4:1.2.2–4:1.2.11, Table 4:1-6, pp. 260–262. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=285)
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
