# Biozone Algorithm

The biozone receives wastewater from the drainfield and water draining from the soil above. [Live bacterial biomass](buildup-of-live-bacterial-biomass.md) grows as microorganisms use organic matter. Respiration, mortality, and detachment by flowing water remove live biomass. Dead biomass and retained effluent solids contribute to plaque, which reduces the pore space available for water.

Live biomass can increase [field capacity](field-capacity.md), while plaque reduces the water content at saturation. As the two approach each other, the layer has less capacity to drain. The model couples [soil moisture and percolation](soil-moisture-and-percolation.md) to reactions involving [nitrogen, BOD, and fecal coliform](nitrogen-bod-fecal-coliform.md) and to [phosphorus sorption](phosphorus-removal.md).

### Source Code Implementation

The soil library first derives water-content properties and porosity in [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L89-L96). Biozone placement and potential layer splits are handled separately in [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348). The HRU runs soil water routing before calling the biozone routine on eligible days. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L360-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419)

In the active branch, field capacity uses the biomass increment carried into the call. Saturation capacity uses plaque stored at the start of the call. The code then checks for failure before computing the current day's biological changes. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L204)

Daily HRU dispatch when operation year and unfrozen biozone temperature are met executes in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) (for the hydraulic failure test and state transition, see [Simulating Active and Failing Systems](../integration-of-biozone-algorithm/simulating-active-and-failing-systems.md)):

```fortran
        !! compute biozone processes in septic HRUs
        !! if 1) current is septic hru and 2) soil temperature is above zero
        isep = iseptic(j)
        if (sep(isep)%opt /= 0. .and. time%yrc >= sep(isep)%yr) then
          if (soil(j)%phys(i_sep(j))%tmp > 0.) call sep_biozone
        endif
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Biozone placement depth and thickness | `z`, `thk` (mm; thickness sets `bz_vol`) | Input ([dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md)) via [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L108) |
| Field capacity and biomass density parameters | `fc_lin`, `fc_exp`, `bm_dens` | Input ([fc_lin](../../../../introduction-1/structural-practices/septic.str/fc_lin.md), [fc_exp](../../../../introduction-1/structural-practices/septic.str/fc_exp.md), [bm_dens](../../../../introduction-1/structural-practices/septic.str/bm_dens.md)) |
| Plaque conversion and suspended solids | `tds_conv`, `tss` (multiplied by effluent volume) | Input ([tds_conv](../../../../introduction-1/structural-practices/septic.str/tds_conv.md), [tss](../../../../introduction-1/databases/septic.sep/tss.md)) via [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) |
| Soil saturated hydraulic conductivity | `soil(j)%phys(bz_lyr)%k` (mm/h) | Input ([soil_k](../../../../introduction-1/soils/soils.sol/soil_k.md)) via [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L78-L84) |
| Operation flag and repair delay | `opt`, `t_fail` (days) | Input ([operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [t_fail](../../../../introduction-1/structural-practices/septic.str/t_fail.md)) via [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) |

#### Equation-to-code status

| Equation or behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Daily plaque balance, SWAT 2009 Eq. (5) | Modified | Uses the HRU area, adds the inflow-weighted suspended solids term, and floors the plaque increment at zero. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L217-L224) |
| Field capacity, Eq. (6) | Direct | Uses the biomass increment carried in from the previous active call. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L191-L194) |
| Saturation capacity, Eq. (8) | Modified | Converts initial porosity to a depth using biozone thickness and converts stored plaque mass per hectare to a water depth with biomass density and the factor of 10. At failure, the code sets saturation capacity equal to field capacity. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L196-L204) |
| Conductivity and drainage, Eqs. (7) and (10)–(12) | Modified | Caps active biozone seepage using conductivity and sets a very long travel time for failing systems. The active travel-time assignment subtracts field capacity in mm from a travel time in hours, a suspected bug. The biozone percolation value is saved before later routing adjustments, and a source-wide search found no daily reset. It can retain a previous value when the active branch does not write it. [swr_percmicro.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmicro.f90#L75-L117) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L103-L118) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L46-L46) |
| Hydraulic failure and repair | Modified | The failure status is stored on the shared structural record, so HRUs using the same record share status while their timers and soil states are separate. A suspected repair bug leaves a timer initialized to zero at zero. The failure transition never starts it and the failing branch increments it only if it is already positive. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L50) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L132-L160) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L201-L204) |
| Effluent loading term in the water balance, Eq. (9) | Not implemented | The water and constituent terms receive zero effluent volume because the only assignments to `qstemm` set it to zero. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L48) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) |
| BOD reaction-rate bounds for Eqs. (13)–(14) | Code-only safeguard | Negative rates are set to zero and rates above 4 per day are capped. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L246) |

### Changes from SWAT 2009

The historical algorithm couples live biomass, plaque, and drainage and describes reactivation after a prescribed number of days in failure. The pinned code retains the capacity and failure calculations. The repair timer and effluent loading gaps above limit how those calculations represent the historical active-to-failing cycle. [SWAT 2009, chapter 6:4, pp. 396–403](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=423)

### Related literature

- Neitsch et al. (2011), SWAT 2009 theory, pp. 396–398, gives the plaque and storage equations. It is listed in the [theory references](../../../references.md). [TR-406, Eqs. (5)–(8)](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=424)
- Siegrist et al. (2005), project WU-HT-00-27, is the source of the biozone model cited by the manual and is listed in the [theory references](../../../references.md).
- Implementation safeguards: The pinned routine bounds the plaque increment and BOD reaction rate. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L219-L224) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L242-L246)
