# Oxygen Saturation Concentration

The amount of oxygen that can be dissolved in water is a function of temperature, concentration of dissolved solids, and atmospheric pressure. An equation developed by APHA (1985) is used to calculate the saturation concentration of dissolved oxygen:

$$Ox_{\text{sat}} = \exp\left[-139.34410 + \frac{1.575701 \cdot 10^5}{T_{\text{wat,K}}} - \frac{6.642308 \cdot 10^7}{T_{\text{wat,K}}^2} + \frac{1.243800 \cdot 10^{10}}{T_{\text{wat,K}}^3} - \frac{8.621949 \cdot 10^{11}}{T_{\text{wat,K}}^4}\right] \qquad \text{7:3.5.3}$$

where $Ox_{\text{sat}}$ is the equilibrium saturation oxygen concentration at $1.00\,\text{atm}$ ($\text{mg O}_{2}\text{/L}$), and $T_{\text{wat,K}}$ is the water temperature in Kelvin ($273.15 + T_{\text{water}}$ in $^\circ\text{C}$).

### Source Code Implementation

**Classification: Directly implemented (`ch_watqual4` evaluates the APHA 1985 Kelvin polynomial for `soxy` with a `< 1.e-6` zero floor).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) implements Equation 7:3.5.3 from stream temperature `wtmp`:

[ch_watqual4.f90#L141-L146](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L141-L146)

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
| $T_{\text{wat,K}}$ (`K`) | `wtmp + 273.15` | Stream water temperature in `ch_watqual4` |
| $Ox_{\text{sat}}$ (`mg O2/L`) | `soxy = Exp(ww - xx + yy - zz)` | Equation 7:3.5.3 in `ch_watqual4` (floored to `0.` if `< 1.e-6`) |

### Related literature

- American Public Health Association. 1985. *Standard Methods for the Examination of Water and Wastewater*, 16th ed.
