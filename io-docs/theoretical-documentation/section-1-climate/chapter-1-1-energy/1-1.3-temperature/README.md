---
icon: temperature-full
---

# 1:1.3 Temperature

Temperature influences a number of physical, chemical, and biological processes. Plant production is strongly temperature dependent, as are organic matter decomposition and mineralization. Daily maximum and minimum air temperatures may be read from station files or generated from average monthly weather-generator values, while soil temperature and stream water temperature are derived from air temperature and other climatic drivers:

* [1:1.3.1 Daily Air Temperature](1-1.3.1-daily-air-temperature.md)
* [1:1.3.3 Soil Temperature](1-1.3.3-soil-temperature.md)
* [1:1.3.4 Water Temperature](1-1.3.4-water-temperature.md)

### Source Code Implementation

**Air temperature** is prepared for each weather station by the [`climate_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/climate_control.f90#L61-L88) temperature loop, before the HRUs and channels are processed. See [1:1.3.1 Daily Air Temperature](1-1.3.1-daily-air-temperature.md).

**Soil temperature** is calculated by layer for each HRU. The HRU control routine makes this call (see [1:1.3.3 Soil Temperature](1-1.3.3-soil-temperature.md)):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L258-L259)

```fortran
        !! calculate soil temperature for soil layers
        call stmp_solt
```

**Stream water temperature** for routed channels is calculated in the channel control routine:

[`sd_channel_control3.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L356-L357)

```fortran
      !! calculate stream temperature (component mixing model)
      call ch_temp
```

The routed-channel calculation is described in [Stream Temperature](../../../section-7-main-channel-processes/water-routing/stream-temperature.md). Other parts of the model estimate water temperature from air temperature alone, as described in [1:1.3.4 Water Temperature](1-1.3.4-water-temperature.md).
