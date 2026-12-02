# ☀️ 1:1.1 Sun-Earth Relationships

SWAT+ uses the day of year and a weather station's latitude to calculate solar declination, an Earth–Sun distance factor, daylength, and maximum possible solar radiation. Daylength also affects plant dormancy. This section gives the underlying solar relationships:

* [1:1.1.1 Distance between Earth and Sun](distance-between-earth-and-sun.md)
* [1:1.1.2 Solar Declination](solar-declination.md)
* [1:1.1.3 Solar Noon, Sunrise, Sunset, and Daylength](solar-noon-sunrise-sunset-and-daylength.md)

The [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) presents the earlier theory for these equations, and Iqbal (1983) provides a detailed discussion of these and other topics related to solar radiation.

## Source Code Implementation

Each page in this section distinguishes the published theoretical relationship from the SWAT+ source code's rounded constants (`58.09`, `7.6394`, `3.1416`), boundary handling, or intermediate quantities that the model does not compute separately in [`cli_clgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_clgen.f90#L68-L120) and [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L123-L133).
