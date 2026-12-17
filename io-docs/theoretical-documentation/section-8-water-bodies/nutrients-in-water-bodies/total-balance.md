# Total Balance

Assuming that the volume of the water body remains constant over time, the processes of inflow, settling, and outflow can be combined into the mass balance equation for a well-mixed water body:

$$V \cdot \frac{dc}{dt} = W(t) - Q \cdot c - v \cdot c \cdot A_s \qquad \text{8:3.2.1}$$

where $V$ is the volume of the system ($\text{m}^3$), $c$ is the concentration of nutrient in the system ($\text{kg/m}^3$), $dt$ is the length of the time step ($1\text{ day}$), $W(t)$ is the mass of nutrient entering during the day ($\text{kg/day}$), $Q$ is the outflow discharge rate ($\text{m}^3\text{/day}$), $v$ is the apparent settling velocity ($\text{m/day}$), and $A_s$ is the sediment-water interface area ($\text{m}^2$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_nutrient` performs sequential daily storage-and-outflow updates with zero-floor and denormal guards instead of solving steady-volume ODE Equation 8:3.2.1).**

When stored volume drops below `1.e-6 m^3`, [res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90) zeroes the entire water body record (`wbody = resz`) and exits without exporting nutrients:

[res_nutrient.f90#L33-L38](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L33-L38)

```fortran
      !! if reservoir volume less than 1 m^3, set all nutrient levels to
      !! zero and perform no nutrient calculations
      if (wbody%flo < 1.e-6) then
        wbody = resz
        return
      end if
```

Before concentration divides, [res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90) snaps nutrient masses below `1.e-30 kg` to `0.` to avoid floating-point underflow traps:

[res_nutrient.f90#L50-L56](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L50-L56)

```fortran
      if (wbody%orgn < 1.e-30) wbody%orgn = 0.
      if (wbody%sedp < 1.e-30) wbody%sedp = 0.
      if (wbody%solp < 1.e-30) wbody%solp = 0.
      if (wbody%no3  < 1.e-30) wbody%no3  = 0.
      if (wbody%nh3  < 1.e-30) wbody%nh3  = 0.
      if (wbody%no2  < 1.e-30) wbody%no2  = 0.
      if (wbody%chla < 1.e-30) wbody%chla = 0.
```

After settling and chlorophyll calculations, [res_nutrient.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90) computes the outflow fraction `rto = ht2%flo / (wbody%flo + ht2%flo)` (gated at `1.e-6 m^3`) and transfers `rto * wbody%<nutrient>` to outgoing hydrograph `ht2` while subtracting that outflow from `wbody`:

[res_nutrient.f90#L124-L146](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_nutrient.f90#L124-L146)

```fortran
      flo_tot = wbody%flo + ht2%flo
      if (flo_tot > 1.e-6 .and. abs(ht2%flo) >= 1.e-6) then
        rto = ht2%flo / flo_tot
        ht2%no3 = 0.;  if (abs(wbody%no3)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%no3  = wbody%no3  * rto
        ht2%orgn = 0.; if (abs(wbody%orgn) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%orgn = wbody%orgn * rto
        ht2%sedp = 0.; if (abs(wbody%sedp) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%sedp = wbody%sedp * rto
        ht2%solp = 0.; if (abs(wbody%solp) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%solp = wbody%solp * rto
        ht2%chla = 0.; if (abs(wbody%chla) >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%chla = wbody%chla * rto
        ht2%nh3 = 0.;  if (abs(wbody%nh3)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%nh3  = wbody%nh3  * rto
        ht2%no2 = 0.;  if (abs(wbody%no2)  >= 1.e-30 .and. abs(rto) >= 1.e-30) ht2%no2  = wbody%no2  * rto
      else
        ht2%no3 = 0.; ht2%orgn = 0.; ht2%sedp = 0.; ht2%solp = 0.
        ht2%chla = 0.; ht2%nh3 = 0.; ht2%no2 = 0.
      end if

      !! remove nutrients leaving reservoir
      wbody%no3 = max(0.,wbody%no3 - ht2%no3) !No less than zero, Jaehak 2024
      wbody%orgn = max(0.,wbody%orgn - ht2%orgn)
      wbody%sedp = max(0.,wbody%sedp - ht2%sedp)
      wbody%solp = max(0.,wbody%solp - ht2%solp)
      wbody%chla = max(0.,wbody%chla - ht2%chla)
      wbody%nh3 = max(0.,wbody%nh3 - ht2%nh3)
      wbody%no2 = max(0.,wbody%no2 - ht2%no2)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Minimum active volume (`m^3`) | `wbody%flo < 1.e-6` | Zeros `wbody` and skips outflow export in `res_nutrient` |
| Denormal floor (`kg`) | `1.e-30` | Snaps tiny nutrient masses to `0.` in `res_nutrient` |
| Outflow fraction | `rto = ht2%flo / (wbody%flo + ht2%flo)` | Splits remaining `wbody` nutrients into `ht2` in `res_nutrient` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
