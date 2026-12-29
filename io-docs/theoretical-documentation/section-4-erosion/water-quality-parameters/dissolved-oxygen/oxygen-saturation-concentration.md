# Oxygen Saturation Concentration

The amount of oxygen that can dissolve in water is a function of temperature, dissolved solids concentration, and atmospheric pressure. SWAT+ calculates the equilibrium saturation concentration of dissolved oxygen at 1.00 atm using the polynomial exponential relationship developed by the American Public Health Association (1985):

$$Ox_{\text{sat}} = \exp\!\left[-139.34410 + \frac{1.575701 \times 10^{5}}{T_{\text{wat,K}}} - \frac{6.642308 \times 10^{7}}{\left(T_{\text{wat,K}}\right)^{2}} + \frac{1.243800 \times 10^{10}}{\left(T_{\text{wat,K}}\right)^{3}} - \frac{8.621949 \times 10^{11}}{\left(T_{\text{wat,K}}\right)^{4}}\right] \qquad \text{4:5.3.2}$$

where:

* $Ox_{\text{sat}}$ is the equilibrium saturation dissolved oxygen concentration at $1.00\,\text{atm}$ ($\text{mg O}_{2}\text{/L}$), and
* $T_{\text{wat,K}}$ is water temperature in Kelvin ($273.15 + T_{\text{wat}}$ in $^{\circ}\text{C}$).

Water temperature is estimated from daily average air temperature using the linear relation of Stefan and Preud’homme (1993), floored at $0.1\,^{\circ}\text{C}$ before conversion to Kelvin (see [Water Temperature](../../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md)).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Oxygen saturation concentration | 4:5.3.2 | Direct (`swr_subwq`). Evaluates the APHA / QUAL2E polynomial exponential from Kelvin `wtmp` and floors `soxy` at `0.`. |

Water temperature estimation (`wtmp = 5.0 + 0.75 * w%tave`, floored at `0.1` °C and converted to Kelvin) executes in [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L68-L70) (called daily from [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L662)) and is owned by [Water Temperature](../../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md). Using `wtmp` (K) whenever `qdr(j) > 1.e-4` mm ([`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L72)), [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L95-L100) directly implements Equation 4:5.3.2 and floors negative values at `0.`:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L95-L100)

```fortran
          ww = -139.34410 + (1.575701E05 / wtmp)
          xx = 6.642308E07 / (wtmp**2)
          yy = 1.243800E10 / (wtmp**3)
          zz = 8.621949E11 / (wtmp**4)
          soxy = Exp(ww - xx + yy - zz)
          if (soxy < 0.) soxy = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $Ox_{\text{sat}}$ | `soxy` | Computed daily in `swr_subwq` ($\text{mg O}_{2}\text{/L}$) and passed to `doxq` |
| $T_{\text{wat,K}}$ | `wtmp` | Computed from `w%tave` in `swr_subwq` ($\text{K}$); see [Water Temperature](../../../section-1-climate/chapter-1-1-energy/1-1.3-temperature/1-1.3.4-water-temperature.md) |

### Changes from SWAT 2009

* Equation 4:5.3.2 is unchanged in `swr_subwq` (`soxy`), evaluated when daily water yield exceeds $10^{-4}\,\text{mm}$, and uses the same APHA / QUAL2E polynomial coefficients as [`ch_watqual4.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L141-L146) (which floors `soxy` at `1.e-6` rather than `0.`).

### Related literature

* American Public Health Association. (1985). *Standard methods for the examination of water and wastewater* (16th ed.). American Public Health Association, Inc.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5.3.1, Eq. 4:5.3.2, pp. 301–302. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=326)
* Stefan, H. G., and E. B. Preud'homme. (1993). Stream temperature estimation from air temperature. *Water Resources Bulletin*, 29(1), 27–45.
