# Salinity Stress

Where salts are simulated, SWAT+ also reduces growth for soil salinity. Dissolved salts make it harder for a plant to take up water. The salinity of each soil layer is expressed as the electrical conductivity of a saturated soil paste:

$$EC_e = \frac{TDS}{k_{\text{TDS}}} \qquad \text{5:3.1.5}$$

where:

- $EC_e$ is the electrical conductivity of the saturated soil extract (dS/m).
- $TDS$ is the total dissolved solids in the soil water at saturation (mg/L).
- $k_{\text{TDS}}$ is the conversion factor from dissolved solids to conductivity (mg/L per dS/m).

Above a threshold that depends on the plant, growth declines linearly with conductivity:

$$sstrs = \frac{b_s \left(EC_e - a_s\right)}{100} \qquad \text{5:3.1.6}$$

where:

- $sstrs$ is the salinity stress for a layer, which cannot exceed 1.
- $b_s$ is the percentage loss for each dS/m above the threshold.
- $EC_e$ is the electrical conductivity of the saturated soil extract (dS/m).
- $a_s$ is the plant's salinity threshold (dS/m), raised by 2 dS/m on gypsum soils.

The layer with the greatest stress sets the salinity stress of the plant.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Salinity stress | 5:3.1.5–5:3.1.6 | New in SWAT+; see known implementation issues below |

SWAT+ stores the stress as one minus its value, so that 1 means no stress. It is calculated for each plant in `pl_waterup`.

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $EC_e$ | `soil_ECe` | Calculated in `pl_waterup` |
| $TDS$ | `soil_TDS_sat` | Sum of salt ion concentrations |
| $k_{\text{TDS}}$ | `salt_tds_ec` | `salt_plants` |
| $a_s$, $b_s$ | `salt_stress_a`, `salt_stress_b` | `salt_plants` |
| $sstrs$ | `1 - reduc_salt` | Calculated in `pl_waterup` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Salinity parameters matched by position:** The plant rows in `salt_plants` are matched by position, not by name ([`salt_plant_read.f90#L41-L43`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/salt_plant_read.f90#L41-L43)). They must be listed in the same order as the plants in `plants.plt` (from source reading).

</details>

### Changes from SWAT 2009

- Salinity stress is new.

### Related literature

- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., and Williams, J.R. 2011. Soil and Water Assessment Tool Theoretical Documentation, Version 2009. Texas Water Resources Institute Technical Report No. 406, Texas A&M University System. The growth constraints are in §5:3.1; the report has no salinity stress, p. 347. [PDF](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=373)
