# ☀️ 1:1.1 Sun-Earth Relationships

SWAT+ uses the day of year and the latitude of a weather generator station to calculate solar declination, an Earth–Sun distance factor, daylength, and maximum possible solar radiation. Daylength also affects plant dormancy. This section gives the underlying solar relationships:

* [1:1.1.1 Distance between Earth and Sun](distance-between-earth-and-sun.md)
* [1:1.1.2 Solar Declination](solar-declination.md)
* [1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength](solar-noon-sunrise-sunset-and-daylength.md)

The [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) presents the earlier theory for these equations, and Iqbal (1983) provides a detailed discussion of these and other topics related to solar radiation.

### Source Code Implementation

When the weather generator data are read, each generator station's latitude ([weather-wgn.cli](../../../../introduction-1/climate/weather-wgn.cli/README.md)) is converted from degrees to radians, and its sine, cosine and tangent are calculated:

[`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L123-L126)

```fortran
      xx = wgn(iwgn)%lat / 57.296     !!convert degrees to radians (2pi/360=1/57.296)
      wgn_pms(iwgn)%latsin = Sin(xx)
      wgn_pms(iwgn)%latcos = Cos(xx)
      lattan = Tan(xx)
```

The stored sine and cosine feed the daily solar geometry in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L120). The tangent is used for the [minimum annual daylength](solar-noon-sunrise-sunset-and-daylength.md).

The pages in this section show how SWAT+ evaluates each relationship, including its rounded constants (`58.09`, `7.6394`, `3.1416`), polar day and night handling, and quantities the model does not calculate separately.
