# Plant Types

Legacy SWAT versions categorized all land covers using seven numeric IDC classes combining seasonality, life cycle, and nitrogen fixation: warm-season annual legume, cold-season annual legume, perennial legume, warm-season annual, cold-season annual, perennial, and trees.

In SWAT+, those life-form, phenology-trigger, and nitrogen-fixation attributes are separated into distinct crop database properties:

1. **Plant category** distinguishes warm-season annual, cold-season annual, warm-season annual tuber, cold-season annual tuber, perennial (which includes grasses, shrubs, and woody trees parameterized by maturity years and maximum perennial biomass), and herbaceous perennial (recognized in dormancy handling).
2. **Phenology trigger** selects temperature-driven midlatitude seasonal growth versus moisture-driven tropical or arid growth.
3. **Nitrogen fixation coefficient** enables symbiotic fixation (positive coefficient) independently for any legume annual or perennial rather than duplicating separate legume class codes.

### Source Code Implementation

**Classification: Structural change (`pldb%typ`, `trig`, and `nfix_co` replace numeric `IDC`).**

In [`plant_data_module.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L25-L36), SWAT+ declares the plant category string `typ`, phenology trigger `trig`, and nitrogen fixation coefficient `nfix_co`:

```fortran
      type plant_db
        character(len=40) :: plantnm = ""  !none              |crop name
        character(len=18) :: typ = ""    !none              |plant category
                                         !                  |warm_annual
                                         !                  |cold_annual
                                         !                  |warm_annual_tuber
                                         !                  |cold_annual_tuber
                                         !                  |perennial
        character(len=18) :: trig = ""   !none              |phenology trigger
                                         !                  |moisture_gro
                                         !                  |temp_gro
        real :: nfix_co = 0.             !none              |n fixation coefficient (0.5 legume; 0 non-legume)
```

Note that `herb_perennial` is additionally handled inside `pl_dormant` even though it is not listed in the `plant_data_module` comment block above. Root development, leaf senescence, and tree maturity calculations branch directly on `typ`, `trig`, and `mat_yrs` (`> 0` for woody perennials/trees).

Table 5:1-3: SWAT+ input variables that pertain to plant type classification.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Plant type category | `pldb(idp)%typ` | Crop category in `plants.plt`; see [plants.plt](../../../introduction-1/databases/plants.plt/README.md) |
| Phenology trigger | `pldb(idp)%trig` | `"temp_gro"` or `"moisture_gro"` in `plants.plt` |
| Nitrogen fixation coefficient | `pldb(idp)%nfix_co` | Replaces separate legume class codes; see [Section 3 Fixation](../../section-3-nutrients-pesticides/chapter-3-1-nitrogen/3-1.6-fixation.md) |
| Plant vegetation class | `pl_class` | General plant class label ([vclass](../../../introduction-1/databases/plants.plt/vclass.md) in `plants.plt`) |

### Related literature

Plant functional grouping follows the SWAT crop classification structure described in Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ replaces the seven integer `IDC` classes with string categories `pldb(idp)%typ` (adding tuber annuals and herbaceous perennials, and handling trees under `"perennial"` with `mat_yrs > 0`), adds `trig` (`"temp_gro"` vs. `"moisture_gro"`), and separates nitrogen fixation into `nfix_co`.
