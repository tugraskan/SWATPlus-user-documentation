# Chapter 1:3 Weather Generator

SWAT+ requires daily values of precipitation, maximum and minimum air temperature, solar radiation, relative humidity, and wind speed. These inputs may be read from station data files or generated from monthly weather-generator statistics.

SWAT+ includes the WXGEN weather generator model (Sharpley and Williams, 1990), developed for the contiguous United States, to simulate missing records or full synthetic weather series. The chapter covers:

* **[1:3.1 Precipitation](1-3.1-precipitation/README.md):** Markov-chain wet/dry day occurrence and skewed daily precipitation amounts.
* **[1:3.2 Maximum Half-Hour Rainfall](1-3.2-maximum-half-hour-rainfall/README.md):** Monthly and daily maximum half-hour rainfall fractions.
* **[1:3.3 Distribution of Rainfall Within Day](1-3.3-distribution-of-rainfall-within-day/README.md):** Sub-daily storm intensity disaggregation.
* **[1:3.4 Solar Radiation & Temperature](1-3.4-solar-radiation-and-temperature/README.md):** Serially and cross-correlated daily residuals, generated values, and clear/overcast adjustments.
* **[1:3.5 Relative Humidity](1-3.5-relative-humidity/README.md):** Mean monthly relative humidity, triangular daily draws, and clear/overcast adjustments.
* **[1:3.6 Wind Speed](1-3.6-wind-speed.md)** and **[1:3.6a Measured Wind Speed and Height](1-3.6a-measured-wind-speed.md):** Generated daily wind speed and vertical wind-profile height scaling.

See **Source Code Implementation** below for input files, subroutine call order, and random-number initialization details.

### Source Code Implementation

Monthly weather-generator statistics are supplied in [`weather-wgn.cli`](../../../introduction-1/climate/weather-wgn.cli/README.md), read in [`cli_wgnread.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_wgnread.f90#L24-L109), and initialized in [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L120-L310). Random-number seed initialization and optional seed shuffling via [igen](../../../introduction-1/basin-1/parameters.bsn/igen.md) are handled in [`gcycl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/gcycl.f90#L65-L122).

The weather-generator file is read once at startup:

[`proc_date_time.f90#L46`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_date_time.f90#L46)

```fortran
      call cli_wgnread
```

On each simulated day, [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L59-L244) first calls [`cli_precip_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_precip_control.f90#L55-L124), which moves the previously prepared precipitation into the current day and prepares the value for the next day. Temperature, solar radiation, relative humidity, wind speed, and the daily maximum half-hour rainfall fraction follow.

Because the next day's precipitation is prepared before the current day's wet or dry status is updated, a generated value for day $i+1$ is conditioned on the status of day $i-1$, not day $i$. This comes from source reading, not a model run; see [1:3.1.1 Occurrence of Wet or Dry Day](1-3.1-precipitation/1-3.1.1-occurrence-of-wet-or-dry-day.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Weather generator station table | `wgn(:)` | [`weather-wgn.cli`](../../../introduction-1/climate/weather-wgn.cli/README.md) |
| Random-number generator seed control | `bsn_prm%igen` | [`igen` in `parameters.bsn`](../../../introduction-1/basin-1/parameters.bsn/igen.md) |

### Related literature

* **Inherited from SWAT 2009:** Sharpley and Williams (1990), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for the WXGEN weather generator framework.
