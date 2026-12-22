# Integration of Biozone Algorithm

A septic hydrologic response unit (HRU) represents one on-site wastewater system or a group of systems with similar soil, land cover and slope. In the grouped representation, the systems share a modeled soil profile and a daily load. The model does not locate individual drainfields within the HRU.

The biozone links septic tank effluent to the soil-water and nutrient balances. Its top is the drainfield discharge depth, and its base is that depth plus biozone thickness. In the conceptual water balance, effluent adds water directly to the biozone, and percolation carries water and dissolved constituents into deeper soil. Effluent chemistry is described by treatment-system type.

Over a daily step, the effluent depth applied over the receiving area corresponds to a volume:

$$
V_{\text{in}} = 10 A d_{\text{in}} \qquad \text{6:4.2.1}
$$

where:

- $V_{\text{in}}$ is the daily effluent volume ($\text{m}^3$).
- $A$ is the receiving area (ha).
- $d_{\text{in}}$ is the effluent depth applied over that area during the day (mm).

The factor of 10 converts mm over ha to m³.

Effluent mixes with the water already in the biozone and with water draining from the layer above. This mixing volume sets the starting concentrations for the reactions in the biozone.

$$
V_{\text{mix}} = 10 A (\theta + I_{\text{above}} + d_{\text{in}}) \qquad \text{6:4.2.2}
$$

where:

- $V_{\text{mix}}$ is the mixing volume ($\text{m}^3$).
- $A$ is the receiving area (ha).
- $\theta$ is the water stored in the biozone (mm).
- $I_{\text{above}}$ is the percolation received from the layer above (mm).
- $d_{\text{in}}$ is the effluent depth applied over that area during the day (mm).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:4.2.1 Effluent volume | $V_{\text{in}} = 10 A d_{\text{in}}$ | **Direct**. `qin = qstemm(j) * bza * 10.` uses the full HRU area in ha. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L104-L108) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L120-L123) |
| 6:4.2.2 Mixing volume | $V_{\text{mix}} = 10 A (\theta + I_{\text{above}} + d_{\text{in}})$ | **Direct**. `qi` uses the storage after routing and the percolation recorded for the overlying layer. [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L119) |
| HRU representation and effluent chemistry by system type | Not an equation | **Direct**. A land-use pointer associates the HRU with a structural septic record, which selects a chemistry record. [proc_hru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L39) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L187) |
| Biozone top and base in the soil profile | Not an equation | **Modified**. Layer adjustment uses existing bottoms, a 25.4 mm proximity rule and a distinct profile-limit branch. A usable biozone index and a lower layer are not guaranteed. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L25-L51) |
| Generation and delivery of the daily effluent load | Not an equation | **Not implemented**. The hydrologic and constituent consumers exist, but the inflow remains zero. [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L96-L101) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L187) |
| Downward routing of water and dissolved constituents | Not an equation | **Modified**. Soil routing passes percolation to deeper layers. The active biozone routine also makes explicit transfers of ammonium and labile phosphorus to the next layer. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L92-L127) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293) |

Land use resolves a septic record by name. During HRU initialization SWAT+ assigns the record before it builds the soil profile. The structural reader populates `sep`, and the separate effluent database reader populates `sepdb`. The active nutrient and solids terms use `sep(isep)%typ` as the numeric database index. It serves a different purpose from the operation flag `sep(isep)%opt`. There is no `isep_typ` state variable in the current SWAT+ source. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L106-L113) [proc_hru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L39) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116) [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L45) [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L50) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L175).

#### Soil-layer placement

SWAT+ copies the initialized database soil profile into the HRU. For a nonzero operation flag it tries to align soil-layer boundaries with the entered top depth `z` and thickness `thk`. In the in-profile branch it searches from layer 2 for the first bottom deeper than `z` and sets `i_sep` to that index plus one. Away from that bottom by more than 25.4 mm, it proposes splits at `z` and `z + thk`. Within 25.4 mm it moves that layer bottom to `z`. If `z` is less than 25.4 mm from the preceding bottom, it instead requests only the split at `z + thk`. Only split depths greater than `1.e-6` mm are passed to the splitter. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L305-L348).

[soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L328-L333)

```fortran
            do ly = 2, nly
              if (sep(isep)%z < soil(ihru)%phys(ly)%d) then
                i_sep(ihru) = ly + 1
                if (abs(sep(isep)%z - soil(ihru)%phys(ly)%d) > 25.4) then
                  dep_new1 = sep(isep)%z
                  dep_new2 = sep(isep)%z + sep(isep)%thk
```

The decision-table action `septic_install` changes the HRU's record pointer by name. It does not rerun soil setup. Assigning an operating septic record to an HRU initialized without a biozone can therefore leave `i_sep` at zero when the daily controller indexes the soil layer, a suspected bug. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1161-L1176) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419).

If `z + thk` extends below the last original layer, the code sets `i_sep = nly + 1` and requests one split at `z - thk`. The splitter searches existing layers from layer 2 for a bottom deeper than the requested depth. A positive split depth with no matching bottom can leave the HRU layer arrays deallocated. A successful split in this branch puts the biozone index at the last layer, where active ammonium and phosphorus transfers would address a layer beyond the profile. Both cases are suspected bugs. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L323-L347) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L25-L51) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L259-L263) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L290-L293)

The splitter copies layer properties and updates the two split thicknesses. It carries over the original water capacities in mm, which the database soil routine calculated before the HRU copied the layers. The near-boundary branch that directly moves a layer bottom leaves its thickness unchanged. HRU nutrient initialization uses both the stored thickness and bottom depth. Soil calibration can separately recompute thickness and water capacities for the affected HRU. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L284-L286) [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L334-L340) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L34-L47) [soil_phys_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L139-L152) [soil_nutcarb_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_nutcarb_init.f90#L53-L73) [cal_parm_select.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L272-L287) [soil_awc_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_awc_init.f90#L72-L83)

#### Daily water and constituent loading

The soil-water loop adds `qstemm(j)` at the designated layer for an operating system with positive soil temperature. This addition occurs inside the water-routing batch loop. The biozone routine is called later in HRU processing and uses the HRU area for the volume conversion. Its own call gate also checks the start year. [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L86-L101) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L359-L360) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419).

[`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L117-L125)

```fortran
    ! initial water volume
    qi = (soil(j)%phys(bz_lyr)%st + soil(j)%ly(bz_lyr-1)%prk + qstemm(j)) *   &
                                              bza * 10. !m3
    ! STE volume
    qin = qstemm(j) * bza * 10. ! m^3
    ! leaching to septic layer
    qout = bz_perc(j) * bza * 10. !m3/d
    ! final volume
    hvol = soil(j)%phys(bz_lyr)%st * bza * 10.
```

The only source assignments to `qstemm` initialize or reset it to zero. No calculation turns the parsed per-capita flow and resident count into a nonzero depth. This is a suspected missing inflow calculation. The active chemistry terms that multiply influent volume by concentration therefore receive no septic input through that path. The active routine still contains transformations of the existing biozone pools. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L50-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L51) [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L5-L16) [septic_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_data_module.f90#L20-L29) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L189) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L238-L268).

Inputs and state used on this page:

- Land-use septic record link: `sep` (`iseptic(j)`). Input: [sep](../../../../introduction-1/landuse-and-management/landuse.lum/sep.md)
- Biozone placement depths: `z`, `thk`, `soil%phys%d` (mm). Input: [dp_bioz](../../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thk_bioz](../../../../introduction-1/structural-practices/septic.str/thk_bioz.md), [dp](../../../../introduction-1/soils/soils.sol/dp.md)
- Operation flag and start year: `opt`, `yr` (setup checks `opt` only). Input: [operation](../../../../introduction-1/structural-practices/septic.str/operation.md), [yr](../../../../introduction-1/structural-practices/septic.str/yr.md)
- Effluent chemistry index: `typ` (`sepdb` lookup). Input: [typ](../../../../introduction-1/structural-practices/septic.str/typ.md), [septic.sep](../../../../introduction-1/databases/septic.sep/README.md)
- Per-capita flow and resident count: `q_rate`, `residents` (do not set `qstemm`). Input: [q_rate](../../../../introduction-1/databases/septic.sep/q_rate.md), [residents](../../../../introduction-1/structural-practices/septic.str/residents.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $V_{\text{in}}$, $V_{\text{mix}}$ ($\text{m}^3$) | `qin`, `qi` | Computed at the start of `sep_biozone` |
| $A$ (ha) | `bza` | HRU area |
| $d_{\text{in}}$ (mm) | `qstemm(j)` | Never assigned a nonzero value |
| $\theta$ (mm) | `soil(j)%phys(bz_lyr)%st` | Water storage of the biozone layer |
| $I_{\text{above}}$ (mm) | `soil(j)%ly(bz_lyr-1)%prk` | Percolation from the overlying layer |

### Changes from SWAT 2009

SWAT 2009 described septic HRUs generated through ArcSWAT and an effluent-characteristics lookup. SWAT+ configures the HRU through a land-use pointer, a structural practice record and a separate effluent database. The soil-water and chemistry hooks are present, but the current code cannot deliver effluent through them because its inflow stays at zero.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:4.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Neitsch, S.L., Arnold, J.G., Kiniry, J.R., Williams, J.R., 2010. Soil and Water Assessment Tool Input/Output File Documentation. Grassland, Soil and Water Research Service, Temple, TX.
