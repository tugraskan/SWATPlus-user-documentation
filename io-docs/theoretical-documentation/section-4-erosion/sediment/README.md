# Sediment

Erosion is the wearing down of a landscape over time through the detachment, transport, and deposition of soil particles by raindrops and surface water flow. Raindrop impact detaches soil particles on unprotected land surfaces between rills and initiates transport into rills, ephemeral channels, and continuously flowing rivers, where entrainment and deposition can occur along the flow path. Geologic erosion occurs without human influence, whereas accelerated erosion results when human activity increases erosion rates.

Erosion is a primary concern for watershed and reservoir management. Deposited sediment reduces reservoir water storage capacity, while detachment and removal of surface soil depletes organic matter and nutrients bound to fine particles. Severe erosion reduces plant productivity and can alter watershed water balance.

In SWAT+, daily upland erosion caused by rainfall and surface runoff is calculated with the Modified Universal Soil Loss Equation (MUSLE) (Williams, 1975b), a storm-based adaptation of the Universal Soil Loss Equation (USLE) (Wischmeier and Smith, 1965, 1978). Replacing USLE's rainfall energy factor with a surface runoff volume and peak rate factor accounts for antecedent soil moisture, eliminates the need for watershed sediment delivery ratios, and applies directly to daily events. SWAT+ also computes USLE erosion diagnostically for comparison, models overland detachment in sub-daily runs, lags surface sediment release, and routes sediment contributions in lateral and tile flow.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily MUSLE sediment yield | 4:1.1.1 | Direct. Evaluates [`ero_cfactor`](musle/cover-and-management-factor.md) and [`ero_ysed`](musle/README.md) whenever `surfq(j) > 1.e-6` and `qp_cms > 1.e-6`. |
| Daily USLE comparison | 4:1.2.1 | Direct. Evaluated inside `ero_ysed` using `ero_eiusle` (`usle_ei`) for reporting comparison only. |
| Sub-daily splash/overland erosion | — | New in SWAT+. Calls `ero_ovrsed` when `qday > 1.e-6` and `qp_cms > 1.e-6` to populate sub-daily `hhsedy(j,k)` for lag routing. |
| Snow cover protection | 4:1.3.1 | Divergent inside `ero_ysed`; see [Snow Cover Effects](snow-cover-effects.md). |
| Surface sediment lag & lateral flow | 4:1.4.1, 4:1.5.1 | Direct dispatch in `hru_control` to `swr_latsed` and `stor_surfstor`; see [Sediment Lag](sediment-lag-in-surface-runoff.md) and [Lateral Flow Sediment](sediment-in-lateral-and-groundwater-flow.md). |

This chapter overview owns the upland erosion dispatch inside daily HRU surface calculations; individual process equations are owned by [MUSLE](musle/README.md), [USLE](usle/README.md), [Rainfall Erodibility Index](usle/rainfall-erodibility-index.md), [Snow Cover Effects](snow-cover-effects.md), [Sediment Lag in Surface Runoff](sediment-lag-in-surface-runoff.md), and [Sediment in Lateral and Groundwater Flow](sediment-in-lateral-and-groundwater-flow.md). Within HRU surface hydrology, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L69-L79) dispatches rainfall erosivity (`ero_eiusle`), sub-daily splash and shear overland detachment (`ero_ovrsed` into `hhsedy(j,k)`), daily cover factor calculation (`ero_cfactor`), and MUSLE/USLE yield (`ero_ysed`) using `surfq(j)` and `qp_cms` from [Chapter 2:1](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) (note `qday` equals unlagged `surfq(j)` at [`surface.f90#L62`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L62) because `sq_surfst` is commented out):

[`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L69-L79)

```fortran
      if (qday > 1.e-6 .and. qp_cms > 1.e-6) then
        call ero_eiusle

    !! calculate sediment erosion by rainfall and overland flow
        call ero_ovrsed
      end if

      if (surfq(j) > 1.e-6 .and. qp_cms > 1.e-6) then
        call ero_cfactor
        call ero_ysed
      end if
```

### Changes from SWAT 2009

Daily MUSLE and diagnostic USLE routing remain similar in structure to SWAT 2009, while SWAT+ replaces the minimum-$C$ cover formula with an APEX-style residue and biomass cover formulation in `ero_cfactor`, adds explicit sub-daily overland detachment (`ero_ovrsed`), and sets `qday = surfq(j)` prior to peak-rate and erosion evaluation inside `surface`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Williams, J. R. (1975b). Sediment-yield prediction with universal equation using runoff energy factor. In *Present and Prospective Technology for Predicting Sediment Yield and Sources*, ARS-S-40, USDA Agricultural Research Service, 244–252.
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
* Wischmeier, W. H., and D. D. Smith. (1965). *Predicting Rainfall-Erosion Losses from Cropland East of the Rocky Mountains*. Agriculture Handbook No. 282, USDA Agricultural Research Service.
* Wischmeier, W. H., and D. D. Smith. (1978). *Predicting Rainfall Erosion Losses: A Guide to Conservation Planning*. Agriculture Handbook No. 537, USDA Science and Education Administration.
