# Filter Strips and Grassed Waterways

A vegetative filter strip is a band of dense vegetation at the edge of a field. Vegetation slows runoff, allowing sediment to settle and providing more time for infiltration. Sediment-bound and dissolved pollutants can have different removal efficiencies. Where topography concentrates runoff, a small portion of the strip can receive much of the drainage, and fully channelized flow can bypass treatment. See [Filter Strips](filter-strips/README.md).

A grassed waterway is a vegetated channel within a field. The model uses a trapezoidal cross section with side slopes of eight horizontal to one vertical. The submerged channel can deposit sediment when the incoming load exceeds its transport capacity. The exposed sides filter incoming runoff. Deeper flow leaves less area available for filtration. See [Grassed Waterways](grassed-waterways.md).

### Source Code Implementation

#### HRU setup and daily calls

[scen_read_filtstrip.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_filtstrip.f90#L44-L47) and [scen_read_grwway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/scen_read_grwway.f90#L44-L47) read the structural records. [landuse_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/landuse_read.f90#L115-L131) matches land-use pointers to those records by name. [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L28) applies the two pointers independently through [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L51-L79). The filter strip copies its record's activation flag. A positive grassed-waterway record index activates the waterway regardless of the flag in that record.

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L599-L605) calls surface storage to lag sediment and nutrients before either practice. Both routines access the current HRU's shared arrays. When both flags are active, the strip treats the loads first and the waterway receives the resulting loads. The routines use the surface runoff depth to estimate removals and leave that depth available for routing. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L101-L120) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L124-L135) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L174-L186) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689)

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L616)

```fortran
        !! compute reduction in pollutants due to edge-of-field filter strip
        if (hru(j)%lumv%vfsi > 0.)then
          call smp_filter
          if (filterw(j) > 0.) call smp_buffer
        end if

     !! compute reduction in pollutants due to in field grass waterway
         if (hru(j)%lumv%grwat_i == 1) then
          call smp_grass_wway
        end if
```

#### Decision-table actions

The `fstrip_install` action resolves the record by name and applies it. The `grassww_uninstall` action clears the waterway flag. In `grassww_install`, the index assignment is commented out, but a match still activates the practice. The setter receives `istr1`, which starts at zero and can retain a value assigned by another action. A zero index skips parameter setup, and a positive stale index can select the wrong record. This is a suspected bug in 43ce5456. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1183-L1197) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1226-L1233) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L59-L61) [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1216-L1223) [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L70-L79)

[actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1208-L1214)

```fortran
            do istr = 1, db_mx%grassop_db
              if (d_tbl%act(iac)%file_pointer == grwaterway_db(istr)%name) then
                !istr1 = istr
                hru(j)%lumv%grwat_i = 1
                exit
              end if
            end do
```

#### Input parameter mapping

| Input | How SWAT+ uses it |
| --- | --- |
| [vfs](../../../introduction-1/landuse-and-management/landuse.lum/vfs.md) and [grww](../../../introduction-1/landuse-and-management/landuse.lum/grww.md) in landuse.lum | Name the filter-strip and grassed-waterway records for initial HRU setup. |
| [flag](../../../introduction-1/structural-practices/filterstrip.str/flag.md), [fld_vfs](../../../introduction-1/structural-practices/filterstrip.str/fld_vfs.md), [con_vfs](../../../introduction-1/structural-practices/filterstrip.str/con_vfs.md), [cha_q](../../../introduction-1/structural-practices/filterstrip.str/cha_q.md) in filterstrip.str | Supply the strip flag, field-to-strip area ratio, concentrated-flow fraction, and bypass fraction. |
| [flag](../../../introduction-1/structural-practices/grassedww.str/flag.md) in grassedww.str | Parsed as a positional field. Applying a positive record index sets the HRU flag to 1. |
| [len](../../../introduction-1/structural-practices/grassedww.str/len.md), [wd](../../../introduction-1/structural-practices/grassedww.str/wd.md), [dp](../../../introduction-1/structural-practices/grassedww.str/dp.md), [slp](../../../introduction-1/structural-practices/grassedww.str/slp.md), [mann](../../../introduction-1/structural-practices/grassedww.str/mann.md), [sed_co](../../../introduction-1/structural-practices/grassedww.str/sed_co.md) in grassedww.str | Supply length (km), top width and depth (m), slope (m/m), Manning roughness, and the sediment transport coefficient. Setup supplies fallbacks for nonpositive roughness, length, depth, slope, and sediment coefficient. It adjusts depth if the width and depth imply a nonpositive bottom width. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L74-L103) |
| [act_typ](../../../introduction-1/decision-tables/lum.dtl/act_typ.md) and [fp](../../../introduction-1/decision-tables/lum.dtl/fp.md) in lum.dtl | Select an installation or removal action and supply the record name for installation. |

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Two strip segments with channelized bypass | Direct | The treated source areas enter the weighted removal estimates. The bypass area contributes zero removal. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L89-L103) [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L116-L120) |
| Trapezoidal waterway and in-channel deposition (6:5.2.1) | Direct | The below-bankfull depth search uses 8:1 side slopes. Deposition is bounded between zero and the sediment entering the channel. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L84-L102) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L154-L166) |
| Filtering on exposed waterway sides (6:5.2.2 and 6:5.2.3) | Modified | The runoff-based regression uses loading depth alone. The routine uses sediment loading in kg/m² and caps both removals at 95%. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L124-L138) |
| Daily runoff thresholds | Code-only safeguard | The strip requires more than 0.0001 mm and the waterway more than 0.001 mm. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L73-L76) |
| Direct deduction from routed runoff | Not implemented | The practice routines apply removal to loads. HRU surface routing still uses the runoff depth. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L220-L245) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L174-L186) [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L676-L689) |
| Grassed-waterway installation by decision table | Modified | Suspected bug. The action can activate the waterway while passing zero or a stale index to the setter. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L1204-L1223) |
| Waterway retention factors | Modified | Suspected bug. The checks after computing `surq_frac` still target `sed_frac`. The sediment checks use percentage-scale constants on a fraction and leave the dissolved factor outside those checks. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L168-L186) |
| Waterway pesticide export | Modified | Suspected bug. The routine deducts captured pesticide and returns it to soil once, then reduces the remaining exports again. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L232-L240) |
| Very small positive exposed waterway area | Modified | Suspected bug. An area above zero and at most $10^{-6}$ m² enters the regression without refreshing the initialized loading variables. The first call can take the logarithm of zero, and later calls can use stale loadings. [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L44) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L52-L54) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L109-L129) |

### Changes from SWAT 2009

SWAT 2009 already described the two-segment filter strip, channelized bypass, and trapezoidal waterway. SWAT+ assigns the practices through named structural records and can change their activation through decision-table actions. The SWAT 2009 equation for the exposed waterway sides includes soil conductivity, while the pinned source uses a loading-only regression. [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=448) [structure_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_init.f90#L22-L28) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L124-L133)

### Related literature

- **Tier A (Primary checked)** — [Neitsch et al. (2011), SWAT 2009 theoretical documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=448), printed pp. 421–422, documents the original waterway equations and the use of runoff retention to estimate pollutant retention. Listed in the [theory bibliography](../../references.md).
- **Tier C (Inherited)** — [White and Arnold (2009)](https://doi.org/10.1002/hyp.7291) developed the field-scale strip representation. The article abstract describes flow concentration across ten hypothetical strips. Listed in the [theory bibliography](../../references.md).
- **Tier E (Code-only safeguard)** — The daily runoff thresholds are implementation constants. [smp_filter.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_filter.f90#L83-L84) [smp_grass_wway.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_grass_wway.f90#L73-L76)
