# Pesticide Transport

The transport of pesticide from land areas into streams and water bodies results from soil weathering, infiltration, subsurface drainage, and surface erosion processes. Excessive pesticide loading in streams and water bodies can produce toxic conditions that harm aquatic life and impair drinking water supplies. This chapter reviews the SWAT+ algorithms governing phase partitioning and movement of soluble and sorbed forms of pesticide from land areas to the stream network. Pesticide transport algorithms in SWAT+ follow the EPIC formulation (Williams, 1995) as adapted in SWAT (Neitsch et al., 2011), with extensions for multiple constituent species and subsurface tile drainage.

At the landscape scale, SWAT+ partitions each simulated pesticide between solution and solid organic carbon phases, evaluates daily soluble extraction into surface runoff, subsurface tile drainage, lateral flow, and vertical percolation, and calculates sorbed pesticide detached with eroded sediment during runoff-producing rainfall events.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Phase distribution of pesticide | 4:3.1.1–4:3.1.2 | Direct (`pest_lch` uses `cbn(ly)`); pool-unit discrepancy in `pest_pesty` (`tot(1)%c` vs. `cbn(1)`); see [Phase Distribution of Pesticide](phase-distribution-of-pesticide.md). |
| Movement of soluble pesticide | 4:3.2.1–4:3.2.14 | Modified (`pest_lch`). Uses drainable `ul`, unified `vf` denominator, and `tileq`; see [Movement of Soluble Pesticide](movement-of-soluble-pesticide.md). |
| Transport of sorbed pesticide | 4:3.3.1–4:3.3.4 | Modified (`pest_pesty`). Uses `phys(1)%thick`, `tot(1)%c`, and `erorgn`; see [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md). |
| Pesticide enrichment ratio | 4:3.3.5–4:3.3.6 | Direct (`pest_enrsb`) with `erorgn` override in `pest_pesty`; see [Enrichment Ratio](transport-of-sorbed-pesticide/enrichment-ratio.md). |
| Pesticide lag | 4:3.4.1–4:3.4.3 | Unimplemented. `stor_surfstor` and `swr_substor` pass unlagged `hpestb_d%pest` loads to `hru_hyds`; see [Pesticide Lag](pesticide-lag-in-surface-runoff-and-lateral-flow.md). |

This chapter overview owns the daily HRU pesticide transport dispatch in `hru_control`: daily vertical leaching and soluble runoff/lateral/tile movement are invoked unconditionally via `pest_lch` (owned in [Leaching](../../section-3-nutrients-pesticides/pesticides/leaching.md) and documented in [Movement of Soluble Pesticide](movement-of-soluble-pesticide.md)), followed by enrichment ratio computation (`pest_enrsb`) and sorbed sediment detachment (`pest_pesty`) during erosion-producing storms in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L527):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L524-L527)

```fortran
        if (surfq(j) > 0. .and. qp_cms > 1.e-6) then
          if (precip_eff > 0.) then
            call pest_enrsb
            if (sedyld(j) > 0.) call pest_pesty
```

See [Pesticides (Section 3)](../../section-3-nutrients-pesticides/pesticides/README.md) for canopy interception, wash-off, plant uptake, and soil/foliar pesticide degradation processes executed earlier in the HRU daily step.

### Changes from SWAT 2009

SWAT+ iterates over an arbitrary user-defined list of active pesticides (`cs_db%num_pests`) rather than a fixed two-pesticide HRU pair, adds subsurface tile-drainage pesticide leaching (`tileq`) in `pest_lch`, and routes daily unlagged pesticide loads directly to HRU hydrograph outputs without surface (`stor_surfstor`) or subsurface (`swr_substor`) lag buffering.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer models of watershed hydrology* (pp. 909–1000). Water Resources Publications.
