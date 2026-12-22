# Oxygen Saturation Concentration

The amount of oxygen that can be dissolved in water is a function of temperature, concentration of dissolved solids, and atmospheric pressure. An equation developed by APHA (1985) is used to calculate the saturation concentration of dissolved oxygen:

$$
Ox_{\text{sat}} = \exp\left[-139.34410 + \frac{1.575701 \cdot 10^5}{T_{\text{wat,K}}} - \frac{6.642308 \cdot 10^7}{T_{\text{wat,K}}^2} + \frac{1.243800 \cdot 10^{10}}{T_{\text{wat,K}}^3} - \frac{8.621949 \cdot 10^{11}}{T_{\text{wat,K}}^4}\right] \qquad \text{7:3.5.3}
$$

where:

- $Ox_{\text{sat}}$ is the equilibrium saturation oxygen concentration at $1.00\,\text{atm}$ ($\text{mg O}_{2}\text{/L}$).
- $T_{\text{wat,K}}$ is the water temperature in Kelvin ($273.15 + T_{\text{water}}$ in $^\circ\text{C}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 7:3.5.3 Oxygen saturation concentration | $Ox_{\text{sat}} = \exp\left[-139.34410 + \frac{1.575701 \cdot 10^5}{T_{\text{wat,K}}} - \frac{6.642308 \cdot 10^7}{T_{\text{wat,K}}^2} + \frac{1.243800 \cdot 10^{10}}{T_{\text{wat,K}}^3} - \frac{8.621949 \cdot 10^{11}}{T_{\text{wat,K}}^4}\right]$ | **Direct**. The four terms are evaluated separately. [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L141-L146) |

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) implements Equation 7:3.5.3 from stream temperature `wtmp`:

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L141-L146)

```fortran
        ww = -139.34410 + (1.575701e05 / (wtmp + 273.15))
        xx = 6.642308e07 / ((wtmp + 273.15)**2)
        yy = 1.243800e10 / ((wtmp + 273.15)**3)
        zz = 8.621949e11 / ((wtmp + 273.15)**4)
        soxy = Exp(ww - xx + yy - zz)
        if (soxy < 1.e-6) soxy = 0.
```

`soxy` is computed on every call with flow and multiplies `rk2` to form `rk2_m`, although downstream `wq_semianalyt` bypasses the dissolved oxygen update whenever `tday <= rt_delt`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water temperature $T_{\text{wat,K}}$ (K) | `wtmp + 273.15` | Air-temperature regression |
| Saturation $Ox_{\text{sat}}$ (mg/L) | `soxy` | Calculated |

### Changes from SWAT 2009

SWAT+ keeps the saturation equation of SWAT 2009.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §7:3.5.1, Eq. 7:3.5.3 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- American Public Health Association. 1985. Standard methods for the examination of water and wastewater, 16th edition. American Public Health Association, Inc.
- Brown, L.C. and T.O. Barnwell, Jr. 1987. The enhanced water quality models QUAL2E and QUAL2E-UNCAS documentation and user manual. EPA document EPA/600/3-87/007. USEPA, Athens, GA.
