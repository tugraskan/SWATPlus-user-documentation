# Plant Types

Legacy SWAT versions categorized all land covers using seven numeric IDC classes combining seasonality, life cycle, and nitrogen fixation: warm-season annual legume, cold-season annual legume, perennial legume, warm-season annual, cold-season annual, perennial, and trees.

In SWAT+, those life-form, phenology-trigger, and nitrogen-fixation attributes are separated into distinct crop database properties:

1. **Plant category** distinguishes warm-season annual, cold-season annual, warm-season annual tuber, cold-season annual tuber, perennial (which includes grasses, shrubs, and woody trees parameterized by maturity years and maximum perennial biomass), and herbaceous perennial (recognized in dormancy handling).
2. **Phenology trigger** selects temperature-driven midlatitude seasonal growth versus moisture-driven tropical or arid growth.
3. **Nitrogen fixation coefficient** enables symbiotic fixation (positive coefficient) independently for any legume annual or perennial rather than duplicating separate legume class codes.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Plant category | Not an equation | **Structural change**: seven numeric classes are replaced by the text field `typ` |
| Phenology trigger | Not an equation | **New input**: `trig` selects temperature-driven or moisture-driven growth |
| Nitrogen fixation | Not an equation | **Structural change**: `nfix_co` replaces the separate legume classes |

The fields `typ`, `trig`, and `nfix_co` are declared in [`plant_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L25-L36) and read from `plants.plt`. Each process routine then branches on them directly. For example, [`pl_leaf_senes.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_leaf_senes.f90#L34-L35) groups the four annual categories before applying heat-unit-driven senescence:

```fortran
      if (pldb(idp)%typ == "warm_annual" .or. pldb(idp)%typ == "cold_annual" .or.  &
             pldb(idp)%typ == "warm_annual_tuber" .or. pldb(idp)%typ == "cold_annual_tuber") then
```

Nitrogen fixation is a separate test on `nfix_co`, so any plant category can be a legume. In [`pl_nup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nup.f90#L104-L106), a fixing plant is given no nitrogen stress:

```fortran
      if (pldb(idp)%nfix_co > 1.e-6) then
        pcom(j)%plstr(ipl)%strsn = 1.
      else
```

Note that `herb_perennial` is additionally handled inside `pl_dormant` even though the declaration comment does not list it as a category. Root development, leaf senescence, and tree maturity calculations branch directly on `typ`, `trig`, and `mat_yrs` (`> 0` for woody perennials/trees).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plant type category | `pldb(idp)%typ` | Crop category in `plants.plt`; see [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |
| Phenology trigger | `pldb(idp)%trig` | `"temp_gro"` or `"moisture_gro"` in `plants.plt` |
| Nitrogen fixation coefficient | `pldb(idp)%nfix_co` | Replaces separate legume class codes; see [Section 3 Fixation](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md) |
| Plant vegetation class | `pl_class` | General plant class label ([vclass](../../../introduction-1/databases/plants.plt/vclass.md) in `plants.plt`) |

### Changes from SWAT 2009

SWAT+ replaces the seven integer `IDC` classes with string categories `pldb(idp)%typ` (adding tuber annuals and herbaceous perennials, and handling trees under `"perennial"` with `mat_yrs > 0`), adds `trig` (`"temp_gro"` vs. `"moisture_gro"`), and separates nitrogen fixation into `nfix_co`.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 5:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
