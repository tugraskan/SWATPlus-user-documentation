# Bacteria Transport

Transport of pathogenic bacteria from land areas into streams and water bodies can contaminate surface water supplies and pose public health risks. This chapter reviews the SWAT+ algorithms governing the movement of pathogens in surface runoff and attached to eroded sediment from landscape HRUs toward the stream network.

In SWAT+, the fixed persistent and less-persistent bacteria pools used in SWAT 2009 are replaced by a general user-defined constituent loop covering all simulated pathogens. Each simulated pathogen undergoes daily vertical leaching in the surface layer, extraction into surface runoff, and detachment with eroded sediment during storm events.

### Source Code Implementation

**Classification: Modified implementation (user-defined pathogen array loop with `sol_plt_ini` indexing issue).**

Foliar wash-off, soil/foliar die-off and regrowth, and vertical surface-layer percolation leaching are executed daily in `hru_control` (see [Bacteria (Section 3)](../../section-3-nutrients-pesticides/bacteria/README.md) and [Bacteria Leaching](../../section-3-nutrients-pesticides/bacteria/leaching.md)). Surface runoff extraction and sediment-bound detachment run daily in `path_ls_runoff`. Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L20-L22), SWAT+ iterates over active basin pathogens `ipath = 1, cs_db%num_paths` and looks up database index `ipath_db`:

```fortran
      do ipath = 1, cs_db%num_paths
        isp_ini = hru(ihru)%dbs%soil_plant_init
        ipath_db = sol_plt_ini(isp_ini)%path
```

By source reading, `ipath_db = sol_plt_ini(isp_ini)%path` reads a fixed HRU initialization pointer rather than `cs_db%path_num(ipath)`, so every pathogen in the loop reuses the same parameter row (`path_db(ipath_db)`). Surface runoff and sediment-attached transport formulas are detailed in [Bacteria in Surface Runoff](bacteria-in-surface-runoff.md) and [Bacteria Attached to Sediment in Surface Runoff](bacteria-attached-to-sediment-in-surface-runoff/README.md), and surface lag status is documented in [Bacteria Lag in Surface Runoff](bacteria-lag-in-surface-runoff.md).

Table 4:4-0: SWAT+ routines governing HRU pathogen transport in surface runoff and sediment.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Simulated pathogen index & count | `ipath`, `cs_db%num_paths` | Basin pathogen constituent list |
| Soil-plant pathogen DB row | `ipath_db = sol_plt_ini(isp_ini)%path` | Resolved in `path_ls_runoff` |
| Runoff and sediment pathogen loads | `hpath_bal(j)%path(ipath)%surq`, `%sed` | Computed daily in `path_ls_runoff`; see [Section 3 Bacteria](../../section-3-nutrients-pesticides/bacteria/README.md) |

### Related literature

Pathogen runoff and sediment transport adapt the sediment-attached loading framework of McElroy et al. (1976) and Williams and Hann (1978) and the SWAT pathogen submodel (Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ replaces SWAT 2009's hardwired persistent and less-persistent bacteria variables with a general pathogen array (`cs_db%num_paths`), omits surface lag buffering for pathogen loads in `stor_surfstor`, and zeros pathogen loads on HRU surface hydrographs in `hru_hyds`.
