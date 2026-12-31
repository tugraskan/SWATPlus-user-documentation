# Wash-off

A portion of the pesticide on plant foliage may be washed off during rain events. The fraction washed off is a function of plant morphology, pesticide solubility, and the timing and intensity of the rainfall event. Wash-off occurs on days when precipitation reaches 2.54 mm (0.1 in).

The amount of pesticide washing off plant foliage during a precipitation event on a given day is calculated:

$$pst_{f,wsh}=fr_{wsh}\times pst_f \qquad \text{3:3.1.1}$$

where:

* $pst_{f,wsh}$ is the amount of pesticide on foliage that is washed off the plant and onto the soil surface on a given day (kg pst/ha)
* $fr_{wsh}$ is the wash-off fraction for the pesticide (dimensionless)
* $pst_f$ is the amount of pesticide on the foliage (kg pst/ha)

The wash-off fraction represents the portion of the pesticide on the foliage that is dislodgable. The washed-off pesticide is added to the surface soil layer and removed from the foliage.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Foliar pesticide wash-off | `3:3.1.1` | Direct, per plant. Evaluated for each simulated pesticide and plant species in the HRU, capped at the available foliar mass, and transferred to surface soil layer 1 (`cs_soil(j)%ly(1)%pest(k)`); see known implementation issues below. |
| Precipitation threshold | — | Hardcoded gate. Wash-off executes only when daily precipitation `w%precip` is at least `2.54` mm. |

In [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L512), daily HRU control calls the wash-off routine only on days meeting the 2.54 mm precipitation threshold. Irrigation water is not counted:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L512)

```fortran
        if (w%precip >= 2.54) call pest_washp
```

The wash-off routine loops over simulated pesticides and plants in the HRU, returning early when `cs_db%num_pests == 0`:

[`pest_washp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L26-L40)

```fortran
      do k = 1, cs_db%num_pests
        ipest_db = cs_db%pest_num(k)
        !! adjust foliar pesticide for wash off
        do ipl = 1, pcom(j)%npl
          if (cs_pl(j)%pl_on(ipl)%pest(k) >= 0.) then
            if (ipest_db > 0) then
              pest_soil = pestdb(ipest_db)%washoff * cs_pl(j)%pl_on(ipl)%pest(k)
              if (pest_soil > cs_pl(j)%pl_on(ipl)%pest(k)) pest_soil = cs_pl(j)%pl_on(ipl)%pest(k)
              cs_soil(j)%ly(1)%pest(k) = cs_soil(j)%ly(1)%pest(k) + pest_soil
              cs_pl(j)%pl_on(ipl)%pest(k) = cs_pl(j)%pl_on(ipl)%pest(k) - pest_soil
              hpestb_d(j)%pest(k)%wash = pest_soil
            end if
          end if
        end do
      end do
```

The upper cap on `pest_soil` has no effect for $0 \le fr_{wsh} \le 1$ and prevents negative foliar mass if a wash-off fraction above 1 is entered. The `>= 0.` guard accepts any non-negative foliar mass, and washed-off mass is added to surface soil layer 1 (`cs_soil(j)%ly(1)%pest(k)`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{f,wsh}$ | `pest_soil` | Calculated daily wash-off mass transferred from foliage to soil layer 1 (`kg/ha`) |
| $fr_{wsh}$ | `pestdb(ipest_db)%washoff` | Input: [`frac\_wash`](../../../introduction-1/databases/pesticide.pes/frac_wash.md) in `pesticide.pes` |
| $pst_f$ | `cs_pl(j)%pl_on(ipl)%pest(k)` | Calculated plant foliar mass (`kg/ha`); updated by application, wash-off, [degradation](degradation.md), and harvest or kill operations |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Plant outputs cover only the last plant:** [`pest_washp.f90#L36`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_washp.f90#L36) assigns (`=`) rather than accumulates `hpestb_d(j)%pest(k)%wash` inside the plant loop, and [`pest_soil_tot.f90#L25-L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_soil_tot.f90#L25-L28) does the same for the amounts on and in plants. In a multi-plant HRU these outputs hold one plant's value, not the HRU total; the plant pools themselves are updated per plant (from source reading).
* **Starting amount on plants is not placed:** [`pesticide_init.f90#L61-L67`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pesticide_init.f90#L61-L67) splits the initial plant amount from [pest_hru.ini](../../../introduction-1/initialization/pest_hru.ini/README.md) by `pcom%lai_sum`, which is still `0.` at initialization, so no plant receives it; only the soil amounts are used (confirmed by run).

</details>

### Changes from SWAT 2009

* Eq. 3:3.1.1 and the 2.54 mm rainfall threshold are unchanged. SWAT+ applies the equation to each plant in the community.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3.1, Eq. 3:3.1.1, pp. 222–223. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=246)
