# Plant Types

Legacy SWAT versions categorized all land covers using seven numeric classes combining seasonality, life cycle, and nitrogen fixation: warm-season annual legume, cold-season annual legume, perennial legume, warm-season annual, cold-season annual, perennial, and trees.

In SWAT+, those life-form, phenology-trigger, and nitrogen-fixation attributes are separated into distinct crop database properties:

1. **Plant category** distinguishes warm-season annual, cold-season annual, warm-season annual tuber, cold-season annual tuber, perennial (which includes grasses, shrubs, and woody trees parameterized by maturity years and maximum perennial biomass), and herbaceous perennial (recognized in dormancy handling).
2. **Phenology trigger** selects temperature-driven midlatitude seasonal growth versus moisture-driven tropical or arid growth.
3. **Nitrogen fixation coefficient** enables symbiotic fixation (positive coefficient) independently for any legume annual or perennial rather than duplicating separate legume class codes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Plant category | None | The text field `typ` replaces the life-form part of the numeric class. Routines compare it with fixed names. |
| Phenology trigger | None | The new text field `trig` selects temperature-driven or moisture-driven growth. |
| Nitrogen fixation | None | The coefficient `nfix_co` replaces the separate legume classes. |

The three fields are declared in `plant_db` in [`plant_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L25-L36). The comment there lists five categories: `warm_annual`, `cold_annual`, `warm_annual_tuber`, `cold_annual_tuber`, and `perennial`. `herb_perennial` is not listed, but `pl_dormant` handles it, and [`time_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/time_control.f90#L349-L352) advances its age each year as it does for `perennial`. The comment lists two triggers, `moisture_gro` and `temp_gro`, and gives `0.5` as the fixation coefficient for a legume and `0` for a non-legume.

Process routines then branch on these fields directly. For example, [`pl_root_gro.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_root_gro.f90#L21-L28) increases the rooting depth of the four annual types with the heat-unit fraction, and that of all other types with stand age (see [Root Development](../optimal-growth/potential-growth/root-development.md)):

```fortran
      !! calculate root depth
      if (pldb(idp)%typ == "warm_annual" .or. pldb(idp)%typ == "cold_annual" .or.  &
             pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
        pcom(j)%plg(ipl)%root_dep = 2.5 * pcom(j)%plcur(ipl)%phuacc * 1000. * pldb(idp)%rdmx
      else
        pcom(j)%plg(ipl)%root_dep = 1000. * pldb(idp)%rdmx * (1. - exp(- pldb(idp)%rt_depco *      &
                                                           float(pcom(j)%plcur(ipl)%curyr_mat)))
      end if
```

Nitrogen fixation is a separate test, so a plant of any category can be a legume. [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L90-L93) calls the fixation routine whenever the coefficient is positive:

```fortran
      !! if crop is a legume, call nitrogen fixation routine
      if (pldb(idp)%nfix_co > 1.e-6) then
        call pl_nfix
      end if
```

The trigger is used in three places:

- `temp_gro` plants are checked for [dormancy](dormancy.md) in `pl_grow`.
- `moisture_gro` plants restart growth during the monsoon season when the ratio of precipitation to potential evapotranspiration exceeds 0.5 ([`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L430-L443)). A scheduled monsoon operation or a decision-table action can also restart them.
- Perennial leaf senescence uses a different rule for each trigger ([`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L43-L87)).

SWAT+ has no separate tree category. Trees are entered as `perennial`, and their slow development comes from a large [yrs\_mat](../../../introduction-1/databases/plants.plt/yrs_mat.md), `mat_yrs`. The reader raises that value to at least 1 for every plant ([`plant_parm_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_parm_read.f90#L402)), so a positive value does not by itself identify a tree.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plant type category | `pldb(idp)%typ` | `plnt_typ` in [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |
| Phenology trigger | `pldb(idp)%trig` | `gro_trig` in `plants.plt`: `temp_gro` or `moisture_gro` |
| Nitrogen fixation coefficient | `pldb(idp)%nfix_co` | `nfix_co` in `plants.plt`; see [Section 3 Fixation](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md) |
| Vegetation class label | `pldb(idp)%vclass` | [vclass](../../../introduction-1/databases/plants.plt/vclass.md) in `plants.plt`; read but not used in calculations |
| Plant class for calibration | `pl_class` | Optional extra column after [description](../../../introduction-1/databases/plants.plt/description.md) in `plants.plt`; used only in calibration conditions |

### Changes from SWAT 2009

SWAT+ replaces the seven integer `IDC` classes with the text categories in `typ`. It adds tuber annuals and herbaceous perennials and treats trees as `perennial`. It also adds the phenology trigger `trig` and moves nitrogen fixation to its own coefficient, `nfix_co`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report 406. Section 5:1.3 describes the seven plant types. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=338)
