# 1:3.4.3 Adjustment for Clear/Overcast Conditions

Maximum temperature and solar radiation are lower on overcast/wet days than on clear/dry days. To represent the influence of precipitation occurrence on generated values, the monthly mean daily maximum temperature $\mu mx_{mon}$ and monthly mean solar radiation $\mu rad_{mon}$ ([1:3.4.2 Generated Values](../1-3.4.2-generated-values.md)) are adjusted for wet or dry conditions:

* [1:3.4.3.1 Maximum Temperature](1-3.4.3.1-maximum-temperature.md) — adjusts the monthly mean maximum temperature for wet versus dry days and applies it in daily temperature generation.
* [1:3.4.3.2 Solar Radiation](1-3.4.3.2-solar-radiation.md) — formulates the wet- and dry-day solar radiation adjustment, though in the current SWAT+ implementation the adjusted daily value is overwritten by the unadjusted monthly mean.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §1:3.4.3 (citing Richardson and Wright, 1984; Sharpley and Williams, 1990). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
