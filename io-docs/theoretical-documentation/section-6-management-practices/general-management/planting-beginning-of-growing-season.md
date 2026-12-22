# Planting/Beginning of Growing Season

Planting starts active growth for a named member of the hydrologic response unit's plant community. The event can be set by a calendar date, a heat-unit threshold, or conditions in a decision table. A plant already marked as growing is skipped. Other members of the community can remain active when the selected plant is established.

The heat-unit requirement for maturity is prepared when the plant community is initialized. It represents the thermal time available over the expected growing period. The model tracks the fraction of that requirement accumulated during growth separately from the base-zero thermal fraction used to time scheduled operations before growth starts. See [Heat Units](../../section-5-land-cover-plant/growth-cycle/heat-units/README.md).

Initial plant community inputs describe the cover present at model startup. An initially growing plant begins with leaf area capped at the plant's maximum. A plant that starts inactive begins with zero leaf area.

$$
LAI_{0} =
\begin{cases}
\min(LAI_{\text{init}}, LAI_{\text{max}}), & \text{if initially growing},\\
0, & \text{otherwise}.
\end{cases} \qquad \text{6:1.1.1}
$$

where:

- $LAI_{0}$ is the leaf area index at community initialization ($\text{m}^2/\text{m}^2$).
- $LAI_{\text{init}}$ is the leaf area index supplied for the initial stand ($\text{m}^2/\text{m}^2$).
- $LAI_{\text{max}}$ is the maximum leaf area index of the species ($\text{m}^2/\text{m}^2$).

A transplant can enter the growing season with accumulated heat units and existing biomass. Curve number changes are separate management operations.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 6:1.1.1 Initial leaf area index | Smaller of $LAI_{\text{init}}$ and $LAI_{\text{max}}$ if growing, otherwise 0 | **Direct**. The cap applies at community initialization. |
| SWAT 2009 §6:1.1 growing-cover check (structural) | Not an equation | **Modified**. Planting checks the selected crop's status within the existing community. |
| SWAT 2009 §6:1.1 heat units entered at planting (structural) | Not an equation | **Modified**. The maturity requirement is prepared during community initialization. Seeded scheduled planting resets thermal progress. |
| SWAT 2009 §6:1.1 prescribed transplant LAI and planting-time curve number (structural) | Not an equation | **Not implemented**. The transplant provides biomass and thermal progress. Current LAI is not assigned directly, and curve number changes have separate operations. |

#### Community and season initialization

[plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L64-L101) builds the plant arrays for a configured community. [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L142-L170) derives the heat-unit total to maturity for near-zero days to maturity from 95% of the positive base-temperature excess summed over the year. With positive days to maturity, [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L172-L207) estimates a start at 15% of yearly base-zero heat units for the listed annual types and perennials, and [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L243-L263) sums positive temperature excess over the modeled interval. These calculations use monthly temperature normals. The negative-days branch negates the stored `phumat`, whose declared initial value is zero, instead of taking the magnitude of the input. See [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L168-L170) and [plant_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_module.f90#L48-L48).

Initial community values supply heat-unit progress, LAI, and biomass in [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L294-L318). Community LAI is subsequently summed across member plants in [pl_community.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_community.f90#L61-L65).

Excerpt from [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L308-L314).

```fortran
          if (pcomdb(icom)%pl(ipl)%igro == "y") then
            pcom(j)%plg(ipl)%lai = amin1 (pcomdb(icom)%pl(ipl)%lai, pldb(idp)%blai)
          else
            pcom(j)%plg(ipl)%lai = 0.
          end if
          pcom(j)%laimx_sum = pcom(j)%laimx_sum + pldb(idp)%blai
          pl_mass(j)%tot(ipl)%m = pcomdb(icom)%pl(ipl)%bioms
```

#### Scheduled planting and automatic planting

- [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L50) and [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L79) trigger the scheduled entry. [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L86-L110) matches the requested crop name to a member of the current community and checks its growing flag. It calls [mgt_plantop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_plantop.f90#L48-L64) to start growth and reset annual accumulated heat-unit fraction, plant masses, season evapotranspiration, leaf-area progression state, and stress. The routine resets previous LAI (`olai`). Current LAI (`lai`) and heat units to maturity (`phumat`) have no assignment in this reset.
- [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L454-L480) matches the selected crop to the current community, substituting the crop from the schedule for the named generic summer or winter tables. For an inactive match, it sets the growing and dormancy flags directly. It can call the transplant routine, but the ordinary action skips the scheduled reset of heat-unit progress and biomass.
- Scheduled transplant lookup requires a positive `op3` and a matching transplant name. The input reader also resolves the name into `op4`, which the scheduled dispatch does not use. Local `itr` is initialized in its declaration, so it retains its value across calls, and the reset in the planting branch is commented out. From the source, a later scheduled planting can reuse a previously selected transplant if the lookup is skipped or fails. See [read_mgtops.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L62-L68) and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L59-L60) and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L99-L110). Decision-table planting uses the index resolved from its file pointer in [dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L105-L112).
- The common transplant code loads annual heat progress and biomass, derives lifetime heat progress, and sets potential LAI from plant population. The direct assignment of transplant LAI is commented out. See [mgt_transplant.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L23-L35) and [mgt_transplant.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_transplant.f90#L46-L58).
- The planting branches leave the moisture-condition-II curve number unchanged. Separate curve number operations update it and bound it between 35 and 95 in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L453-L458) and [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1285-L1292).

#### Known constraints

[dtbl_lum_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dtbl_lum_read.f90#L92-L99) reads and floors `const2` at one. The planting action increments its counter in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L510-L514) without using the limit to gate the planting branch. An eligible rule can therefore plant again after the crop is killed. This is tracked in [Model issues](../../../../MODEL_ISSUES.md).

For `plnt_com = null`, [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L143-L146) permits an unmatched community and [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L64-L68) leaves the HRU with zero plants and skips array allocation. The crop-matching loops have no members to plant. However, the scheduled timing code accesses a plant slot in [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L64-L75) without checking for a community. A scheduled operation can therefore fail even when its calendar trigger has already been processed. Generic management-output logging for some other decision-table actions also accesses missing plant arrays, as in [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L767-L769). Both paths are tracked in [Model issues](../../../../MODEL_ISSUES.md).

Inputs and state used on this page:

- Plant community and crop slots: `plnt_com`, `plnt_name`. Input: [plnt_com](../../../introduction-1/landuse-and-management/landuse.lum/plnt_com.md), [plnt_name](../../../introduction-1/landuse-and-management/plant.ini/plnt_name.md)
- Initial community state: `igro`, `phu_init`, `bioms`, `lai_init`. Input: [lc_status](../../../introduction-1/landuse-and-management/plant.ini/lc_status.md), [phu_init](../../../introduction-1/landuse-and-management/plant.ini/phu_init.md), [bm_init](../../../introduction-1/landuse-and-management/plant.ini/bm_init.md), [lai_init](../../../introduction-1/landuse-and-management/plant.ini/lai_init.md)
- Species thermal and canopy traits: Plant database (`phumat`, `blai`, temperatures). Input: [plants.plt](../../../introduction-1/databases/plants.plt/README.md)
- Scheduled planting data: `op_data1` (crop), `op_data2` (transplant), `op_data3` (lookup gate). Input: [op_data1](../../../introduction-1/landuse-and-management/management.sch/op_data1.md), [op_data2](../../../introduction-1/landuse-and-management/management.sch/op_data2.md), [op_data3](../../../introduction-1/landuse-and-management/management.sch/op_data3.md)
- Decision-table planting parameters: `option` (crop), `fp` (transplant), `const2` (unread limit). Input: [option](../../../introduction-1/decision-tables/lum.dtl/option.md), [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md), [const2](../../../introduction-1/decision-tables/lum.dtl/const2.md)
- Transplant state parameters: `phuacc`, `bioms`, `pop`, `lai` (`lai` unused in routine). Input: [phuacc](../../../introduction-1/landuse-and-management/transplant.ops/phuacc.md), [bioms](../../../introduction-1/landuse-and-management/transplant.ops/bioms.md), [pop](../../../introduction-1/landuse-and-management/transplant.ops/pop.md), [lai](../../../introduction-1/landuse-and-management/transplant.ops/lai.md)

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $LAI_{0}$ | `pcom(j)%plg(ipl)%lai` | Set in `plant_init` |
| $LAI_{\text{init}}$ | `pcomdb(icom)%pl(ipl)%lai` | [lai\_init](../../../introduction-1/landuse-and-management/plant.ini/lai_init.md) in `plant.ini` |
| $LAI_{\text{max}}$ | `pldb(idp)%blai` | [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |

### Changes from SWAT 2009

SWAT 2009 described a planting event for an HRU without growing cover and allowed the operation to supply heat units to maturity, transplant LAI, biomass and harvest-index targets, and a new curve number. SWAT+ selects a member of an existing plant community, derives maturity heat units during community initialization, and handles curve number changes separately. Transplant initialization uses the thermal progress and biomass in the transplant record. The planting branches have no corresponding biomass or harvest-index target inputs.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Arnold, J.G., K. Bieger, M.J. White, R. Srinivasan, J.D. Dunbar, and P.M. Allen. 2018. Use of decision tables to simulate management in SWAT+. _Water_ 10(6):713. [doi:10.3390/w10060713](https://doi.org/10.3390/w10060713).
