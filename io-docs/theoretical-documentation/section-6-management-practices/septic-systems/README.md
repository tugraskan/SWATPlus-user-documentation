# Septic Systems

Onsite wastewater systems release septic tank effluent to a soil absorption field. The biologically active soil immediately below the infiltrative surface is called the biozone. Microorganisms use organic material in the effluent, represented by biochemical oxygen demand (BOD). As suspended solids and microbial residues accumulate, they occupy pore space and can restrict drainage.

The [biozone algorithm](biozone-algorithm/README.md) treats this layer as a control volume that receives effluent and water draining from above. Water can percolate into the subsoil. If clogging limits drainage enough, water can back up into overlying layers and eventually pond at the surface. Microbial reactions and phosphorus sorption affect the quality of water leaving the biozone. The [integration chapter](integration-of-biozone-algorithm/README.md) describes the active and failing system concepts.

### Source Code Implementation

#### Septic inputs and daily execution

[proc_db.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_db.f90#L23-L23) and [proc_db.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_db.f90#L37-L37) call the two readers. [septic_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/septic_parm_read.f90#L44-L49) reads effluent records into `sepdb`, and [sep_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_read.f90#L42-L45) reads structural records into `sep`. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L106-L113) matches the land-use septic name to a structural record. [proc_hru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L39) applies that record before soil initialization through the `iseptic(j)` assignment in [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116).

| Input | How SWAT+ uses it |
| --- | --- |
| [Septic name in landuse.lum](../../../introduction-1/landuse-and-management/landuse.lum/sep.md) | Selects the named [septic.str](../../../introduction-1/structural-practices/septic.str/README.md) record. |
| [Type](../../../introduction-1/structural-practices/septic.str/typ.md) in septic.str | Selects the [septic.sep](../../../introduction-1/databases/septic.sep/README.md) effluent record by numeric index, as in [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L169-L175). |
| [Operation](../../../introduction-1/structural-practices/septic.str/operation.md), [start year](../../../introduction-1/structural-practices/septic.str/yr.md) | The daily biological routine requires a nonzero operation flag, a simulation year at or after the start year, and a biozone temperature above 0 °C. |
| [Biozone depth](../../../introduction-1/structural-practices/septic.str/dp_bioz.md), [thickness](../../../introduction-1/structural-practices/septic.str/thk_bioz.md) | Used to locate and attempt to split layers during soil initialization. |
| [Per-capita flow](../../../introduction-1/databases/septic.sep/q_rate.md), [resident count](../../../introduction-1/structural-practices/septic.str/residents.md), [drainfield area](../../../introduction-1/structural-practices/septic.str/area.md), [system density](../../../introduction-1/structural-practices/septic.str/sep_dens.md) | Parsed fields. A source-wide search found no calculation using them to set the effluent depth `qstemm`. |

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419) applies the daily eligibility checks after setup. During setup, [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L115-L116) assigns the structural record index to the HRU.

```fortran
      case ("septic")
        iseptic(j) = istr
```

#### Equation-to-code status

| Behavior | Status | SWAT+ implementation |
| --- | --- | --- |
| Assign a septic practice to a hydrologic response unit (HRU) | Direct | The land-use name resolves to a shared structural record before soil setup. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L106-L113) [proc_hru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/proc_hru.f90#L31-L39) |
| Locate the biozone in the soil profile | Modified | Soil initialization uses the configured depth and thickness with a 25.4 mm boundary tolerance. It searches from layer 2 in the within-profile branch. A suspected placement bug can occur if the requested split depth reaches or exceeds the deepest boundary. The split routine deallocates the existing layer arrays and recreates them only when it finds a deeper boundary. [soils_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soils_init.f90#L316-L348) [layersplit.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/layersplit.f90#L25-L51) |
| Add daily effluent water and constituent loads | Not implemented | Suspected bug in the pinned source. The routing and constituent formulas use `qstemm`, but its only assignments initialize it to zero. The effluent-derived input terms therefore receive no load through this path. [allocate_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/allocate_parms.f90#L51-L51) [zero1.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/zero1.f90#L48-L48) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L96-L101) [sep_biozone.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sep_biozone.f90#L118-L123) |
| Run biological processes for a configured septic HRU | Modified | In addition to requiring a nonzero operation flag, the daily call checks the start year and requires a biozone temperature above 0 °C. The hydraulic inflow branch has a temperature check and an operation check. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L416-L419) [swr_percmain.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L96-L101) |

### Changes from SWAT 2009

SWAT 2009 section 6:4.2 describes a per-capita effluent flow input and daily routing of effluent into the biozone. SWAT+ resolves the structure through an HRU's land-use record and retains the hydraulic entry point and biological routine. The missing nonzero effluent assignment leaves the published loading step incomplete in this revision. [SWAT 2009, chapter 6:4, pp. 402–403](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=430)

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), SWAT 2009 theory, chapter 6:4. The original manual documents the septic control volume and loading scheme and is listed in the [theory references](../../references.md). [TR-406, pp. 394–395](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=421)
- **Tier C (Inherited).** Siegrist et al. (2005), project WU-HT-00-27, supplied the biozone model. McCray et al. (2005) compiled onsite wastewater nutrient transport parameters. Both are listed in the [theory references](../../references.md).
