# Eutrophication

Under favorable conditions of light and temperature, excess amounts of nutrients in water can increase the growth of algae and other plants. The result of this growth is an increase in the rate of eutrophication, which is a natural ecological process of change from a nutrient-poor to a nutrient-rich environment. Eutrophication is defined as the process by which a body of water becomes enriched in dissolved nutrients (as phosphates) that stimulate the growth of aquatic plant life, usually resulting in the depletion of dissolved oxygen (Merriam-Webster, Inc., 1996).

Nutrient enrichment of moving waters and lakes is a normal result of soil weathering and erosion processes. The gradual evolution of Ice Age lakes into marshes and, eventually, organic soils is a result of eutrophication. However, this process can be accelerated by the discharge of wastes containing high levels of nutrients into lakes or rivers. One example of this is Lake Erie, which is estimated to have aged the equivalent of 150 natural years in a 15-year span of accelerated eutrophication.

Excessive plant growth caused by accelerated eutrophication can lead to stagnation of the water. The stagnation is caused by an increased biological oxygen demand created by decaying plant remains. The result of this increased oxygen demand is a tendency toward anaerobic conditions and the inability of the water body to support fish and other aerobic organisms.

Nitrogen, carbon and phosphorus are essential to the growth of aquatic biota. Due to the difficulty of controlling the exchange of nitrogen and carbon between the atmosphere and water and fixation of atmospheric nitrogen by some blue-green algae, attempts to mitigate eutrophication have focused on phosphorus inputs. In fresh-water systems, phosphorus is often the limiting element. By controlling phosphorus loading, accelerated eutrophication of lake waters can be reduced.

In systems where phosphorus is the primary, controllable limiting nutrient of water body eutrophication, the amount of phosphorus present in the water body can be used to estimate the amount of eutrophication present in the water body.

### Source Code Implementation

**Classification: Significantly modified (SWAT+ replaces trophic chlorophyll and Secchi-depth coefficients in `reservoir_nut_data` with soluble N and P settling loss rates `nsolr` and `psolr`, leaving Secchi-depth calculations unimplemented).**

[reservoir_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90) declares `reservoir_nut_data` (`nutrients.res`) with soluble nutrient loss fields `nsolr` and `psolr` in place of legacy `chlar` and `seccir` eutrophication parameters:

[reservoir_data_module.f90#L109-L123](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/reservoir_data_module.f90#L109-L123)

```fortran
      type reservoir_nut_data
        character(len=25) :: name = ""
        integer :: ires1 = 0        !none       |beg of mid-year nutrient settling "season"
        integer :: ires2 = 0        !none       |end of mid-year nutrient settling "season"
        real :: nsetlr1 = 0.        !frac       |nit mass loss rate for mid-year period
        real :: nsetlr2 = 0.        !frac       |nit mass loss rate for remainder of year
        real :: psetlr1 = 0.        !frac       |phos mass loss rate for mid-year period
        real :: psetlr2 = 0.        !frac       |phos mass loss rate for remainder of year
        real :: nsolr = 1.          !none       |loss rate for souble n - no3, nh3, no2
        real :: psolr = 1.          !none       |loss rate for soluble p
        real :: theta_n = 1.        !none       |temperature adjustment for nitrogen loss (settling)
        real :: theta_p = 1.        !none       |temperature adjustment for phosphorus loss (settling)
        real :: conc_nmin = .1      !ppm        |minimum nitrogen concentration for settling
        real :: conc_pmin = .01     !ppm        |minimum phosphorus concentration for settling
      end type reservoir_nut_data
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Trophic state parameters | Replaced by `nsolr`, `psolr` | `reservoir_nut_data` ([nutrients.res](../../../../introduction-1/reservoirs/nutrients.res/README.md)) |
| Secchi-disk depth | Not implemented | Absent from `res_nutrient` and `reservoir_nut_data` |

### Related literature

- Merriam-Webster, Inc. 1996. *Merriam-Webster's Collegiate Dictionary*, 10th ed. Merriam-Webster, Inc., Springfield, MA.
