# Bacteria Transport

Transport of pathogenic bacteria from land areas into streams and water bodies can contaminate surface water supplies and pose public health risks. This chapter reviews the SWAT+ algorithms governing the movement of pathogens in surface runoff and attached to eroded sediment from landscape HRUs toward the stream network.

In SWAT+, the fixed persistent and less-persistent bacteria pools used in SWAT 2009 are replaced by a general user-defined constituent loop covering all simulated pathogens. Each simulated pathogen undergoes daily vertical leaching in the surface soil layer, extraction into surface runoff, and detachment with eroded sediment during storm events.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Bacteria in surface runoff | 4:4.1.1–4:4.1.2 | Modified (`path_ls_runoff`). Single pathogen array loop with `path_kd` cancellation, `phys(1)%d` depth, and `Max` pool-draining overwrite; see [Bacteria in Surface Runoff](bacteria-in-surface-runoff.md). |
| Bacteria attached to sediment | 4:4.2.1–4:4.2.4 | Modified (`path_ls_runoff`). Uses `(1. - path_kd)` and `conv_wt` inside `if (enratio > 0.)` after layer-1 depletion; see [Bacteria Attached to Sediment in Surface Runoff](bacteria-attached-to-sediment-in-surface-runoff/README.md). |
| Bacteria enrichment ratio | 4:4.2.5–4:4.2.6 | Direct (`pest_enrsb`). Uses shared CREAMS `enratio` (capped at `3.0`) without an HRU override; see [Enrichment Ratio](bacteria-attached-to-sediment-in-surface-runoff/enrichment-ratio.md). |
| Bacteria lag in surface runoff | 4:4.3.1–4:4.3.4 | Unimplemented. `stor_surfstor` retains comment-only `surf_bs(9:12,:)` slots and `hru_hyds` zeros `obcs(:)%hd(:)%path`; see [Bacteria Lag in Surface Runoff](bacteria-lag-in-surface-runoff.md). |

This chapter overview owns the daily HRU pathogen transport dispatch in `hru_control` (when `cs_db%num_paths > 0.`), which calls percolation leaching (`path_ls_swrouting`; owned in [Bacteria Leaching](../../section-3-nutrients-pesticides/bacteria/leaching.md)), surface runoff and sediment detachment (`path_ls_runoff`), and foliar wash-off and die-off/regrowth (`path_ls_process`; owned in [Section 3 Bacteria](../../section-3-nutrients-pesticides/bacteria/README.md)) in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587)

```fortran
        !! compute pathogen transport
        if (cs_db%num_paths > 0.) then
          call path_ls_swrouting
          call path_ls_runoff
          call path_ls_process
        end if
```

Inside [`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L20-L22), SWAT+ iterates over active basin pathogens `ipath = 1, cs_db%num_paths` and looks up database index `ipath_db`:

[`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/path_ls_runoff.f90#L20-L22)

```fortran
      do ipath = 1, cs_db%num_paths
        isp_ini = hru(ihru)%dbs%soil_plant_init
        ipath_db = sol_plt_ini(isp_ini)%path
```

By source reading, `ipath_db = sol_plt_ini(isp_ini)%path` reads a fixed HRU initialization pointer rather than `cs_db%path_num(ipath)`, so every pathogen in the loop reuses the same parameter row (`path_db(ipath_db)`). Surface runoff and sediment-attached transport formulas are detailed in [Bacteria in Surface Runoff](bacteria-in-surface-runoff.md) and [Bacteria Attached to Sediment in Surface Runoff](bacteria-attached-to-sediment-in-surface-runoff/README.md), and surface lag status is documented in [Bacteria Lag in Surface Runoff](bacteria-lag-in-surface-runoff.md).

### Changes from SWAT 2009

SWAT+ replaces SWAT 2009's hardwired persistent and less-persistent bacteria variables with a general pathogen array (`cs_db%num_paths`), omits surface lag buffering for pathogen loads in `stor_surfstor`, and zeros pathogen loads on HRU surface, lateral, tile, and recharge hydrographs in `hru_hyds`.

### Related literature

* McElroy, A. D., S. Y. Chiu, J. W. Nebgen, A. Aleti, and F. W. Bennett. (1976). *Loading functions for assessment of water pollution from nonpoint sources*. Environmental Protection Technology Series, EPA 600/2-76-151.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R., and R. W. Hann. (1978). *Optimal operation of large agricultural watersheds with water quality constraints*. Texas Water Resources Institute, Technical Report No. 96.
