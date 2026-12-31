# Water Stress

Water stress is 0.0 under optimal water conditions and approaches 1.0 as the soil water conditions vary from the optimum. This page covers too little water. Too much water is covered under [Aeration Stress](aeration-stress.md), and dissolved salts under [Salinity Stress](salinity-stress.md). How the stresses combine is described under [Actual Growth](../actual-growth/README.md).

Water stress is simulated by comparing actual and potential plant transpiration:

$$wstrs = 1 - \frac{E_{t,\text{act}}}{E_t} = 1 - \frac{w_{\text{actualup}}}{E_t} \qquad \text{5:3.1.1}$$

where:

- $wstrs$ is the water stress for a given day.
- $E_t$ is the maximum plant transpiration on a given day (mm H<sub>2</sub>O).
- $E_{t,\text{act}}$ is the actual amount of transpiration on a given day (mm H<sub>2</sub>O).
- $w_{\text{actualup}}$ is the total plant water uptake for the day (mm H<sub>2</sub>O).

The calculation of maximum transpiration is reviewed in [Section 2, Chapter 2.2](../../../section-2-hydrology/chapter-2-2-evapotranspiration/README.md), and actual plant water uptake is reviewed under [Actual Water Uptake](../../optimal-growth/water-uptake-by-plants/actual-water-uptake.md). A day with no transpiration demand has no water stress.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Water deficit stress | 5:3.1.1 | Same ratio, stored as one minus the stress. |

SWAT+ stores the stress as one minus its value, so that 1 means no stress. It is calculated for each plant in `pl_waterup`.

Water stress is one when demand is negligible, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L94):

```fortran
      if (epmax(ipl) <= 1.e-6) then
        pcom(j)%plstr(ipl)%strsw = 1.
```

Otherwise it is the ratio of uptake to demand, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L229):

```fortran
        pcom(j)%plstr(ipl)%strsw = sum_wuse / epmax(ipl)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $wstrs$ | `1 - pcom(j)%plstr(ipl)%strsw` | Calculated in `pl_waterup` |
| $E_t$ | `epmax(ipl)` | Maximum plant transpiration |
| $E_{t,\text{act}}$, $w_{\text{actualup}}$ | `sum_wuse` | Uptake summed over layers |

### Changes from SWAT 2009

- Excess water and salinity are treated as separate stresses.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1.1, equation 5:3.1.1, p. 347. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
