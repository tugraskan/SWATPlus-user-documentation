# 1:3.4.3 Adjustment for Clear/Overcast Conditions

Maximum temperature and solar radiation are lower on overcast/wet days than on clear/dry days. To represent the influence of precipitation occurrence on generated values, the monthly mean daily maximum temperature $\mu mx_{mon}$ and monthly mean solar radiation $\mu rad_{mon}$ ([1:3.4.2 Generated Values](../1-3.4.2-generated-values.md)) are adjusted for wet or dry conditions ([1:3.4.3.1 Maximum Temperature](1-3.4.3.1-maximum-temperature.md) and [1:3.4.3.2 Solar Radiation](1-3.4.3.2-solar-radiation.md)). See **Source Code Implementation** below for how SWAT+ evaluates these adjustments.

### Source Code Implementation

Both routines hold the adjusted monthly mean in a local variable. For maximum temperature, these are declared in [`cli_tgen.f90#L37-L39`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_tgen.f90#L37-L39):

```fortran
      real :: tamp = 0.          !deg C         |difference between mean monthly air temperature
                                 !              |and monthly max or min temperature
      real :: txxm = 0.          !deg C         |modified monthly maximum temperature
```

For solar radiation, they are declared in [`cli_slrgen.f90#L26-L27`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_slrgen.f90#L26-L27):

```fortran
      real :: rx = 0.                !none          |variable to hold intermediate calculation
      real :: rav = 0.               !MJ/m^2        |modified monthly average solar radiation
```

A day is treated as wet when its precipitation is above zero. The maximum temperature adjustment is applied to the generated value (see [1:3.4.3.1 Maximum Temperature](1-3.4.3.1-maximum-temperature.md)). The solar radiation adjustment is calculated and then overwritten by the unadjusted monthly mean, so it has no effect on the simulation (see [1:3.4.3.2 Solar Radiation](1-3.4.3.2-solar-radiation.md)).
