# Characteristics of Urban Areas

Impervious cover includes roofs, roads, parking lots, and other surfaces where little water infiltrates. The hydrologic effect depends not only on how much area is impervious, but also on how it is connected to the drainage network. Runoff from a parking lot draining directly to a storm inlet is hydraulically connected, whereas runoff from a roof draining onto a lawn is disconnected because part of it can infiltrate before reaching a drain or channel.

Total impervious cover combines both directly connected and disconnected surfaces. The remaining fraction of the area is pervious:

$$
f_{\text{perv}} = 1 - f_{\text{tot}}
$$

where:

* $f_{\text{perv}}$ is the pervious fraction of the hydrologic response unit (HRU) (dimensionless), and
* $f_{\text{tot}}$ is the total impervious fraction of the HRU (dimensionless).

**Table 6:3-1.** Typical urban cover fractions from Neitsch et al. (2011, p. 383). All entries are fractions of the entire urban area.

| Urban land type | Average total impervious | Range total impervious | Average directly connected impervious | Range directly connected impervious |
| --- | ---: | ---: | ---: | ---: |
| Residential—High Density (> 8 units/acre) | 0.60 | 0.44–0.82 | 0.44 | 0.32–0.60 |
| Residential—Medium Density (1–4 units/acre) | 0.38 | 0.23–0.46 | 0.30 | 0.18–0.36 |
| Residential—Medium/Low Density (> 0.5–1 unit/acre) | 0.20 | 0.14–0.26 | 0.17 | 0.12–0.22 |
| Residential—Low Density (< 0.5 unit/acre) | 0.12 | 0.07–0.18 | 0.10 | 0.06–0.14 |
| Commercial | 0.67 | 0.48–0.99 | 0.62 | 0.44–0.92 |
| Industrial | 0.84 | 0.63–0.99 | 0.79 | 0.59–0.93 |
| Transportation | 0.98 | 0.88–1.00 | 0.95 | 0.85–1.00 |
| Institutional | 0.51 | 0.33–0.84 | 0.47 | 0.30–0.77 |

During dry periods, dust, dirt, and other pollutants accumulate on impervious surfaces. When storm runoff occurs, it mobilizes part of this buildup and transports it through the drainage system toward the channel network.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Pervious fraction $f_{\text{perv}}$ | Unnumbered | Direct in [`hru_urban.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L109) and [`hru_urban.f90#L165-L172`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172), weighting pervious loads by `1. - fimp`. |
| Directly connected impervious runoff split | Direct | [`sq_daycn.f90#L43-L55`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) and [`sq_greenampt.f90#L142-L154`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) weight the non-connected remainder by `1. - fcimp`. |
| Table 6:3-1 reference fractions | Not implemented | Historical reference values only; [`urban_parm_read.f90#L33-L44`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L33-L44) reads project-specific records from `urban.urb`. |
| Separate disconnected-impervious runoff class | Not implemented | Neither `sq_daycn` nor `sq_greenampt` separates `fimp - fcimp` from pervious land during runoff generation. |

#### Parameter storage and loading

[`urban_data_module.f90#L5-L17`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L5-L17) defines the `urban_db` record, storing total impervious cover (`fimp`, default `0.05`) and directly connected impervious cover (`fcimp`, default `0.05`) at [`#L7-L8`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L7-L8). [`urban_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44) reads each record positionally without enforcing $0 \le \text{fcimp} \le \text{fimp} \le 1$, and [`plant_init.f90#L381-L388`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L381-L388) matches `lum(ilum)%urb_lu` against `urbdb(idb)%urbnm` by name:

[`urban_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44)

```fortran
        do iu = 1, imax
           read (108,*,iostat=eof) urbdb(iu)
           if (eof < 0) exit
         end do
```

In [`sq_daycn.f90#L45`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L45), the directly connected impervious curve number is hardcoded to `98.` instead of reading `urbdb(ulu)%urbcn2` (recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md)).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Pervious fraction $f_{\text{perv}}$ | `1. - urbdb(ulu)%fimp` (loading) / `1. - fcimp` (runoff) | Weights background pervious load in `hru_urban`; remainder fraction (`1 - fcimp`) enters `sq_daycn` / `sq_greenampt` |
| Total impervious fraction $f_{\text{tot}}$ | `urbdb(ulu)%fimp` | Input ([frac_imp](../../../introduction-1/databases/urban.urb/frac_imp.md), default `0.05`) |
| Connected impervious fraction | `urbdb(ulu)%fcimp` | Input ([frac_dc_imp](../../../introduction-1/databases/urban.urb/frac_dc_imp.md), default `0.05`) |
| Urban record lookup | `hru%luse%urb_lu` | Input ([urb_ro](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro.md), [name_urbdb](../../../introduction-1/databases/urban.urb/name_urbdb.md)) |

### Changes from SWAT 2009

* SWAT 2009 defined total and directly connected impervious fractions and tabulated typical urban land-use ranges (Table 6:3-1).
* SWAT+ retains those two parameters in the urban database table, using connected impervious cover to partition runoff and total impervious cover to weight urban constituent loading (see [Surface Runoff from Urban Areas](surface-runoff-from-urban-areas.md)).

### Related literature

* Neitsch et al. (2011), Section 6:3.1 and Table 6:3-1, p. 383, supplies the historical urban impervious cover fractions and definitions (no numbered equations). Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 383](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=410).
