# Water Stress

Water stress is 0.0 under optimal water conditions and approaches 1.0 as the soil water conditions vary from the optimum. SWAT+ considers three water-related stresses: too little water, too much water, and, where salts are simulated, soil salinity. How they combine with the other stresses is described under [Actual Growth](../actual-growth/README.md).

### Water Deficit

Water stress is simulated by comparing actual and potential plant transpiration:

$$wstrs = 1 - \frac{E_{t,\text{act}}}{E_t} = 1 - \frac{w_{\text{actualup}}}{E_t} \qquad \text{5:3.1.1}$$

where:

- $wstrs$ is the water stress for a given day.
- $E_t$ is the maximum plant transpiration on a given day (mm H<sub>2</sub>O).
- $E_{t,\text{act}}$ is the actual amount of transpiration on a given day (mm H<sub>2</sub>O).
- $w_{\text{actualup}}$ is the total plant water uptake for the day (mm H<sub>2</sub>O).

The calculation of maximum transpiration is reviewed in [Section 2, Chapter 2.2](../../../section-2-hydrology/chapter-2-2-evapotranspiration/README.md), and actual plant water uptake is reviewed under [Actual Water Uptake](../../optimal-growth/water-uptake-by-plants/actual-water-uptake.md). A day with no transpiration demand has no water stress.

### Aeration

Roots need air as well as water. When the water in the soil profile exceeds field capacity, the filled fraction of the pore space above field capacity is:

$$s = \frac{SW - FC}{SAT - FC}$$

where:

- $s$ is the filled fraction of the pore space between field capacity and saturation.
- $SW$ is the water content of the soil profile (mm H<sub>2</sub>O).
- $FC$ is the profile water content at field capacity (mm H<sub>2</sub>O).
- $SAT$ is the profile water content at saturation (mm H<sub>2</sub>O).

Each plant has a threshold fraction that it tolerates. The excess above the threshold is scaled from zero to 100:

$$x = 100\,\frac{s - fr_{\text{air}}}{1 - fr_{\text{air}}}$$

where:

- $x$ is the scaled excess water.
- $s$ is the filled fraction of the pore space between field capacity and saturation.
- $fr_{\text{air}}$ is the plant's aeration threshold fraction.

When $x$ is greater than zero, the aeration stress is:

$$astrs = \frac{x}{x + \exp\left(2.9014 - 0.03867\,x\right)}$$

where:

- $astrs$ is the aeration stress for a given day.
- $x$ is the scaled excess water.

### Salinity

Dissolved salts make it harder for a plant to take up water. The salinity of each soil layer is expressed as the electrical conductivity of a saturated soil paste:

$$EC_e = \frac{TDS}{k_{\text{TDS}}}$$

where:

- $EC_e$ is the electrical conductivity of the saturated soil extract (dS/m).
- $TDS$ is the total dissolved solids in the soil water at saturation (mg/L).
- $k_{\text{TDS}}$ is the conversion factor from dissolved solids to conductivity (mg/L per dS/m).

Above a threshold that depends on the plant, growth declines linearly with conductivity:

$$sstrs = \frac{b_s \left(EC_e - a_s\right)}{100}$$

where:

- $sstrs$ is the salinity stress for a layer, which cannot exceed 1.
- $b_s$ is the percentage loss for each dS/m above the threshold.
- $EC_e$ is the electrical conductivity of the saturated soil extract (dS/m).
- $a_s$ is the plant's salinity threshold (dS/m), raised by 2 dS/m on gypsum soils.

The layer with the greatest stress sets the salinity stress of the plant.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Water deficit stress | 5:3.1.1 | Same ratio, stored as one minus the stress. |
| Aeration stress | Unnumbered | New in SWAT+. |
| Salinity stress | Unnumbered | New in SWAT+. |

SWAT+ stores each stress as one minus its value, so that 1 means no stress. All three are calculated for each plant in `pl_waterup`.

Water stress is one when demand is negligible, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L93-L94):

```fortran
      if (epmax(ipl) <= 1.e-6) then
        pcom(j)%plstr(ipl)%strsw = 1.
```

Otherwise it is the ratio of uptake to demand, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L229):

```fortran
        pcom(j)%plstr(ipl)%strsw = sum_wuse / epmax(ipl)
```

Aeration stress uses the water in the whole profile before the day's uptake, in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L82-L90). The denominator of the scaled excess is written as 1.0001 minus the threshold, which avoids division by zero:

```fortran
      if (soil(j)%sw > soil(j)%sumfc) then
        satco = (soil(j)%sw - soil(j)%sumfc) / (soil(j)%sumul - soil(j)%sumfc)
        scparm = 100. * (satco - pldb(idp)%aeration) / (1.0001 - pldb(idp)%aeration)
        if (scparm > 0.) then
          pcom(j)%plstr(ipl)%strsa = 1. - (scparm / (scparm + Exp(2.9014 - .03867 * scparm)))
        else
          pcom(j)%plstr(ipl)%strsa = 1.
        end if
      end if
```

Salinity stress is calculated only when the `salt_plants` file turns it on and salts are simulated. It covers only layers whose lower boundary is shallower than the root depth, so the layer holding the root tip is left out. A plant whose threshold is zero has no salinity stress. The layer calculation is in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L180-L204):

```fortran
            soil_ECe = soil_TDS_sat / salt_tds_ec

            !compute percent of potential soil water uptake, using yield-ECe relationship based on the
            !HRU crop type (idplt)
            a_val = salt_stress_a(idp) !threshold
            b_val = salt_stress_b(idp) !slope

            !only proceed if a and b values are provided (in "salt_plants" file)
            if(a_val.ne.0) then
              !if gypsiferous soil, increase a_val by 2 dS/m
              if(salt_soil_type.eq.1) then
                a_val = a_val + 2
              endif
              !calculate fraction of ET if soil_ECe is above the threshold value (a)
              if(soil_ECe.gt.a_val) then
                reduc_salt = (100 - (b_val*(soil_ECe-a_val))) / 100
                if(reduc_salt.gt.1) reduc_salt = 1.
                if(reduc_salt.lt.0) reduc_salt = 0.
              endif
            endif

            !compute salinity stress on crop - take maximum from all soil layers
            if(reduc_salt .lt. reduc_salt_min) then
              reduc_salt_min = reduc_salt
            endif
```

By source reading, the plant rows in `salt_plants` are [matched by position](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/salt_plant_read.f90#L45-L47), not by name. They must be listed in the same order as the plants in `plants.plt`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $wstrs$ | `1 - pcom(j)%plstr(ipl)%strsw` | Calculated in `pl_waterup` |
| $E_t$ | `epmax(ipl)` | Maximum plant transpiration |
| $E_{t,\text{act}}$, $w_{\text{actualup}}$ | `sum_wuse` | Uptake summed over layers |
| $s$ | `satco` | Calculated in `pl_waterup` |
| $SW$, $FC$, $SAT$ | `soil(j)%sw`, `%sumfc`, `%sumul` | Profile totals |
| $x$ | `scparm` | Calculated in `pl_waterup` |
| $fr_{\text{air}}$ | `pldb(idp)%aeration` | [aeration](../../../../introduction-1/databases/plants.plt/untitled-4.md) in `plants.plt` |
| $astrs$ | `1 - pcom(j)%plstr(ipl)%strsa` | Calculated in `pl_waterup` |
| $EC_e$ | `soil_ECe` | Calculated in `pl_waterup` |
| $TDS$ | `soil_TDS_sat` | Sum of salt ion concentrations |
| $k_{\text{TDS}}$ | `salt_tds_ec` | `salt_plants` |
| $a_s$, $b_s$ | `salt_stress_a`, `salt_stress_b` | `salt_plants` |
| $sstrs$ | `1 - reduc_salt` | Calculated in `pl_waterup` |

### Changes from SWAT 2009

- Aeration stress and salinity stress are new.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. §5:3.1.1, equation 5:3.1.1, p. 347. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
