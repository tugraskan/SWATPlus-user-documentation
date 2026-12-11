# Characteristics of Urban Areas

Impervious cover includes roofs, roads, and parking areas where little water infiltrates. The effect on runoff also depends on where the water goes. A parking lot draining to a storm inlet is directly connected. A roof draining onto a lawn is disconnected because some of its runoff can infiltrate before reaching a drain.

Total impervious cover includes both groups. The remaining land area is pervious.

$$
f_{\text{perv}} = 1 - f_{\text{tot}}
$$

where $f_{\text{perv}}$ is the pervious fraction of the hydrologic response unit (HRU) and $f_{\text{tot}}$ is its total impervious fraction. Both are dimensionless fractions of the entire HRU.

**Table 6:3-1.** Typical urban cover fractions from SWAT 2009. All entries are fractions of the entire urban area.

| Urban land use | Mean total impervious | Total impervious range | Mean directly connected impervious | Directly connected impervious range |
| --- | ---: | ---: | ---: | ---: |
| High-density residential (more than 8 units/acre) | 0.60 | 0.44–0.82 | 0.44 | 0.32–0.60 |
| Medium-density residential (1–4 units/acre) | 0.38 | 0.23–0.46 | 0.30 | 0.18–0.36 |
| Medium-low-density residential (0.5–1 unit/acre) | 0.20 | 0.14–0.26 | 0.17 | 0.12–0.22 |
| Low-density residential (less than 0.5 unit/acre) | 0.12 | 0.07–0.18 | 0.10 | 0.06–0.14 |
| Commercial | 0.67 | 0.48–0.99 | 0.62 | 0.44–0.92 |
| Industrial | 0.84 | 0.63–0.99 | 0.79 | 0.59–0.93 |
| Transportation | 0.98 | 0.88–1.00 | 0.95 | 0.85–1.00 |
| Institutional | 0.51 | 0.33–0.84 | 0.47 | 0.30–0.77 |

Solids can accumulate on paved surfaces between runoff events. Storm runoff mobilizes some of this material and carries it through the drainage network.

### Source Code Implementation

[urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L5-L9) defines total impervious cover as `fimp` and directly connected impervious cover as `fcimp`. The reader loads complete records by position without enforcing the physical constraint that directly connected cover is between zero and total impervious cover. [plant_init.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_init.f90#L381-L388) matches the land-use record to the urban database by name.

[urban_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L41-L44)

```fortran
        do iu = 1, imax
           read (108,*,iostat=eof) urbdb(iu)
           if (eof < 0) exit
         end do
```

Daily surface runoff uses `fcimp` and its complement. The complement includes both pervious land and disconnected impervious cover. Daily loading uses `fimp` and its complement, which is the pervious fraction in the displayed equation.

[urban_data_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_data_module.f90#L7-L8)

```fortran
        real :: fimp = 0.05        !! fraction          |fraction of HRU area that is imp
        real :: fcimp = 0.05       !! fraction          |fraction of HRU that is classified as directly connected imp
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Pervious fraction $f_{\text{perv}}$ | `1. - urbdb(ulu)%fimp` (loading) / `1. - fcimp` (runoff) | Weights background pervious load in `hru_urban`; remainder fraction (`1 - fcimp`) enters `sq_daycn` / `sq_greenampt` |
| Total impervious fraction $f_{\text{tot}}$ | `urbdb(ulu)%fimp` | [`frac_imp`](../../../introduction-1/databases/urban.urb/frac_imp.md) in `urban.urb` (default `0.05`) |
| Connected impervious fraction | `urbdb(ulu)%fcimp` | [`frac_dc_imp`](../../../introduction-1/databases/urban.urb/frac_dc_imp.md) in `urban.urb` (default `0.05`) |
| Urban record lookup | `hru%luse%urb_lu` | [`urb_ro-1`](../../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md) and [`name_urbdb`](../../../introduction-1/databases/urban.urb/name_urbdb.md) in `plant_init` |

| Equation or behavior | Status | Implementation |
| --- | --- | --- |
| Pervious fraction | Direct | [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L100-L109) and [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L165-L172) use `1. - fimp` to weight pervious loads. |
| Separate connected-impervious runoff | Direct | [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) weight the remainder by `1. - fcimp` and add connected-impervious runoff. |
| Cover fractions in Table 6:3-1 | Not implemented | The example fractions describe the historical land-use classes. [urban_parm_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/urban_parm_read.f90#L33-L44) reads project-specific values. |
| Disconnected fraction as a separate runoff input | Not implemented | The record stores total and connected cover. [sq_daycn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_daycn.f90#L43-L55) and [sq_greenampt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sq_greenampt.f90#L142-L154) do not calculate a third runoff fraction. |

### Changes from SWAT 2009

The cover definitions and historical example ranges still describe the physical setting. In SWAT+ the two fractions serve different purposes. Connected cover controls the runoff split, and total cover is used for urban loading. The [surface runoff page](surface-runoff-from-urban-areas.md) traces the treatment of disconnected cover.

### Related literature

- Neitsch et al. (2011), SWAT 2009 theory, Table 6:3-1 and section 6:3.1, supplies the historical urban impervious ranges ([SWAT 2009 theory, p. 383](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=410); [shared references](../../references.md)).
