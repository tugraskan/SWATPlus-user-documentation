# 1:3.3 Distribution of Rainfall Within Day

For sub-daily simulations, daily rainfall must be partitioned into shorter time increments whenever sub-daily measured precipitation data are absent or simulated precipitation is used. The storm disaggregation method in SWAT+ is taken from CLIGEN (Nicks et al., 1995).

A double exponential function represents the storm intensity profile, with rainfall intensity increasing exponentially to a peak and then decreasing exponentially until the end of the storm:

$$i(T) = \begin{cases} i_{mx}\exp\!\left(\dfrac{T - T_{peak}}{\delta_1}\right), & 0 \le T \le T_{peak} \\[8pt] i_{mx}\exp\!\left(\dfrac{T_{peak} - T}{\delta_2}\right), & T_{peak} < T < T_{dur} \end{cases}$$                                              1:3.3.1

where:

* $i(T)$ is the rainfall intensity at time $T$ ($\text{mm hr}^{-1}$)
* $i_{mx}$ is the peak rainfall intensity during the storm ($\text{mm hr}^{-1}$)
* $T$ is the elapsed time since the beginning of the storm ($\text{hr}$)
* $T_{peak}$ is the time from storm start to peak intensity ($\text{hr}$)
* $T_{dur}$ is the total storm duration ($\text{hr}$)
* $\delta_1, \delta_2$ are exponential rising and recession time-scale coefficients ($\text{hr}$)

In SWAT+, the peak rainfall intensity $i_{mx}$ is calculated from daily rainfall and the daily maximum half-hour rainfall fraction $\alpha_{0.5}$ as $2\,R_{day}\,\alpha_{0.5}$; see [1:3.3.3 Total Rainfall and Duration](1-3.3.3-total-rainfall-and-duration.md). See **Source Code Implementation** below for sub-daily dispatch conditions and known implementation defects.

### Source Code Implementation

In [`cli_precip_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_precip_control.f90#L67-L96), [`cli_pgenhr.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgenhr.f90#L69-L138) is called whenever `time%step > 1` for simulated precipitation (`pgage == "sim"`) or missing sub-daily `.pcp` steps (`<= -97.`), regardless of whether SCS Curve Number or Green & Ampt infiltration is selected. Inside [`cli_pgenhr.f90#L76`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgenhr.f90#L76), peak rainfall intensity `pkrr` is initialized directly as `2. * wst(iwst)%weat%precip * wst(iwst)%weat%precip_half_hr`.

**Suspected source defects in `43ce5456` (logged in `MODEL_ISSUES.md`):** Because `cli_pgenhr` zeroes today's `ts(:)` and reads today's `precip` and `precip_half_hr` while writing `ts_next(:)`, and `cli_precip_control#L69` then overwrites `precip_next = sum(ts(:))`, simulated sub-daily precipitation is zeroed on `pgage == "sim"` days; similarly, missing sub-daily `.pcp` steps are overwritten by `sum(pcp%tss)` at line 101, and missing daily `.pcp` days when `time%step > 1` omit `cli_pgenhr` ([1:2.6 Sub-daily and Missing Weather Data](../../chapter-1-2-atmospheric-water/1-2.6-sub-daily-precipitation-inputs.md)).

### Related literature

* **Inherited from SWAT 2009:** Nicks et al. (1995), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for the CLIGEN double-exponential storm disaggregation Equation 1:3.3.1.
