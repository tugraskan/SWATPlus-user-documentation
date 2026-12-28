# 1:3.3 Distribution of Rainfall Within Day

For sub-daily simulations, daily rainfall must be partitioned into shorter time increments whenever sub-daily measured precipitation data are absent or simulated precipitation is used. The storm disaggregation method in SWAT+ is taken from CLIGEN (Nicks et al., 1995).

A double exponential function represents the storm intensity profile, with rainfall intensity increasing exponentially to a peak and then decreasing exponentially until the end of the storm:

$$i(T) = \begin{cases} i_{mx}\exp\!\left(\dfrac{T - T_{peak}}{\delta_1}\right), & 0 \le T \le T_{peak} \\[8pt] i_{mx}\exp\!\left(\dfrac{T_{peak} - T}{\delta_2}\right), & T_{peak} < T < T_{dur} \end{cases} \qquad \text{1:3.3.1}$$

where:

* $i(T)$ is the rainfall intensity at time $T$ ($\text{mm hr}^{-1}$)
* $i_{mx}$ is the peak rainfall intensity during the storm ($\text{mm hr}^{-1}$)
* $T$ is the elapsed time since the beginning of the storm ($\text{hr}$)
* $T_{peak}$ is the time from storm start to peak intensity ($\text{hr}$)
* $T_{dur}$ is the total storm duration ($\text{hr}$)
* $\delta_1, \delta_2$ are exponential rising and recession time-scale coefficients ($\text{hr}$)

SWAT+ estimates the peak rainfall intensity from the daily rainfall and the [daily maximum half-hour rainfall fraction](../1-3.2-maximum-half-hour-rainfall/1-3.2.2-daily-maximum-half-hour-rain-value.md):

$$i_{mx} = 2\,R_{day}\,\alpha_{0.5}$$

where:

* $i_{mx}$ is the peak rainfall intensity during the storm ($\text{mm hr}^{-1}$)
* $R_{day}$ is the daily rainfall (mm H2O)
* $\alpha_{0.5}$ is the daily maximum half-hour rainfall fraction

The storm profile is built in three steps:

* [1:3.3.1 Normalized Intensity Distribution](1-3.3.1-normalized-intensity-distribution.md)
* [1:3.3.2 Generated Time to Peak Intensity](1-3.3.2-generated-time-to-peak-intensity.md)
* [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Storm intensity profile | 1:3.3.1 | Not evaluated directly; SWAT+ evaluates its integral. |
| Peak rainfall intensity | Code form | Direct; recalculated if the storm duration reaches its cap. |

SWAT+ calls the disaggregation routine for [simulated precipitation](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_precip_control.f90#L64-L70) when there is more than one time step per day, and for a [missing value in a measured sub-daily record](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_precip_control.f90#L91-L98). Neither call depends on the infiltration method. The peak intensity is set in [`cli_pgenhr.f90#L74-L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgenhr.f90#L74-L76):

```fortran
      !! need peak rainfall rate
      !! calculate peak rate using same method used for peak runoff
      pkrr = 2. * wst(iwst)%weat%precip * wst(iwst)%weat%precip_half_hr
```

The peak is recalculated if the storm duration reaches its cap (see [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md)).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $i(T)$: Rainfall intensity at time $T$ | Not computed; only its integral is evaluated | [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md) |
| $i_{mx}$: Peak rainfall intensity | `pkrr` | Calculated here |
| $T$: Elapsed time | `pt` (minutes) | [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md) |
| $T_{peak}$: Time to peak intensity | `rtp` (minutes) | [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md) |
| $T_{dur}$: Storm duration | `dur` | [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md) |
| $\delta_1$: Rising time-scale coefficient | `xkp1` | [1:3.3.1 Normalized Intensity Distribution](1-3.3.1-normalized-intensity-distribution.md) |
| $\delta_2$: Recession time-scale coefficient | `xkp2` | [1:3.3.1 Normalized Intensity Distribution](1-3.3.1-normalized-intensity-distribution.md) |
| $R_{day}$: Daily precipitation | `wst(iwst)%weat%precip` | [1:2.1 Precipitation](../../chapter-1-2-atmospheric-water/1-2.1-precipitation.md) |
| $\alpha_{0.5}$: Maximum half-hour rainfall fraction | `wst(iwst)%weat%precip_half_hr` | [1:3.2.2 Daily Maximum Half-Hour Rain Value](../1-3.2-maximum-half-hour-rainfall/1-3.2.2-daily-maximum-half-hour-rain-value.md) |

The current code appears to have defects in how sub-daily rainfall reaches the simulation, including zero sub-daily precipitation on simulated-precipitation stations; see [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md) and [1:2.6 Sub-daily and Missing Weather Data](../../chapter-1-2-atmospheric-water/1-2.6-sub-daily-precipitation-inputs.md).

### Changes from SWAT 2009

* Equation 1:3.3.1 is unchanged. Daily rainfall is distributed within the day for any sub-daily time step, whichever infiltration method is used.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406. Section 1:3.3, Eq. 1:3.3.1, p. 71. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=93)
* Nicks, A. D., L. J. Lane, and G. A. Gander. (1995). Chapter 2: Weather generator. In D. C. Flanagan and M. A. Nearing (eds.), *USDA-Water Erosion Prediction Project: Hillslope Profile and Watershed Model Documentation*, pp. 2.1–2.22. NSERL Report No. 10, National Soil Erosion Research Laboratory, West Lafayette, IN.
