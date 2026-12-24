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
| Foliar pesticide wash-off | `3:3.1.1` | Direct, per plant. Evaluated for each simulated pesticide and plant species in the HRU, capped at the available foliar mass, and transferred to surface soil layer 1 (`cs_soil(j)%ly(1)%pest(k)`). |
| Precipitation threshold | — | Hardcoded gate. Wash-off executes only when daily precipitation `w%precip` is at least `2.54` mm. |

In [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L512), daily HRU control calls the wash-off routine only on days meeting the 2.54 mm precipitation threshold:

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

The upper cap on `pest_soil` has no effect for $0 \le fr_{wsh} \le 1$ and prevents negative foliar mass if a wash-off fraction above 1 is entered. The `>= 0.` guard accepts any non-negative foliar mass, and washed-off mass is added to surface soil layer 1 (`cs_soil(j)%ly(1)%pest(k)`). Note that the daily output diagnostic `hpestb_d(j)%pest(k)%wash` is assigned (`=`) rather than accumulated (`+`) inside the plant loop, so in a multi-plant HRU it holds only the last qualifying plant's wash-off rather than the HRU total (from source reading).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $pst_{f,wsh}$ | `pest_soil` | Calculated daily wash-off mass transferred from foliage to soil layer 1 (`kg/ha`) |
| $fr_{wsh}$ | `pestdb(ipest_db)%washoff` | Input: [`frac\_wash`](../../../introduction-1/databases/pesticide.pes/frac_wash.md) in `pesticide.pes` |
| $pst_f$ | `cs_pl(j)%pl_on(ipl)%pest(k)` | Calculated plant foliar mass (`kg/ha`); updated by application, wash-off, uptake, and [degradation](degradation.md) |

### Changes from SWAT 2009

* Equation `3:3.1.1` is unchanged, but SWAT+ applies it separately to each plant species in the HRU plant community and uses a hardcoded 2.54 mm precipitation threshold.

### Related literature

* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (Conservation Research Report No. 26, pp. 88–112). U.S. Department of Agriculture.
* Love, B. J., M. D. Einheuser, and A. P. Nejadhashemi. (2011). Effects on aquatic and human health due to large scale bioenergy crop expansion. *Science of the Total Environment*, 409(17), 3215–3229. [DOI](https://doi.org/10.1016/j.scitotenv.2011.05.007)
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:3.1, Eq. 3:3.1.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
