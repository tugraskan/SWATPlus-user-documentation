# Bacteria In Water Bodies

SWAT+ calculates loading of pathogens and indicator bacteria for pathogens from land areas in the watershed. In reservoirs, bacteria die-off is the historical process documented for water bodies.

### Source Code Implementation

**Classification: Not implemented in SWAT+ (`res_allo` allocates `res_water%path` and `res_benthic%path` storage arrays, but neither `res_control` nor `wetland_control` simulates reservoir or wetland pathogen die-off or routing).**

[res_allo.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_allo.f90) allocates pathogen storage vectors for reservoirs:

[res_allo.f90#L65-L66](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_allo.f90#L65-L66)

```fortran
          allocate (res_water(ires)%path(cs_db%num_paths))
          allocate (res_benthic(ires)%path(cs_db%num_paths), source = 0.)
```

While reservoir pathogen initial concentrations ([path](../../../introduction-1/reservoirs/initial.res/path.md) in `initial.res`) and die-off parameters ([do\_res](../../../introduction-1/databases/pathogens.pth/do_res.md) in `pathogens.pth`) are parsed at input, reservoir pathogen output hooks (`!call res_pathogen_output`) remain commented out and no simulation routine updates `res_water%path` or `res_benthic%path`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Water/benthic pathogen stores | `res_water(ires)%path`, `res_benthic(ires)%path` | Allocated in `res_allo`, initialized in `res_initial`, unused in simulation |
| Reservoir pathogen decay | Not implemented | Absent from `res_control` and `wetland_control` |

### Related literature

- Bowie, G.L., et al. 1985. *Rates, Constants, and Kinetic Formulations in Surface Water Quality Modeling*, 2nd ed.
