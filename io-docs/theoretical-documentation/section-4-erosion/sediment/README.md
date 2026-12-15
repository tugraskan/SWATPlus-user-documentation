# Sediment

Erosion is the wearing down of a landscape over time through the detachment, transport, and deposition of soil particles by raindrops and surface water flow. Raindrop impact detaches soil particles on unprotected land surfaces between rills and initiates transport into rills, ephemeral channels, and continuously flowing rivers, where entrainment and deposition can occur along the flow path. Geologic erosion occurs without human influence, whereas accelerated erosion results when human activity increases erosion rates.

Erosion is a primary concern for watershed and reservoir management. Deposited sediment reduces reservoir water storage capacity, while detachment and removal of surface soil depletes organic matter and nutrients bound to fine particles. Severe erosion reduces plant productivity and can alter watershed water balance.

In SWAT+, daily upland erosion caused by rainfall and surface runoff is calculated with the Modified Universal Soil Loss Equation (MUSLE) (Williams, 1975b), a storm-based adaptation of the Universal Soil Loss Equation (USLE) (Wischmeier and Smith, 1965, 1978). Replacing USLE's rainfall energy factor with a surface runoff volume and peak rate factor accounts for antecedent soil moisture, eliminates the need for watershed sediment delivery ratios, and applies directly to daily events. SWAT+ also computes USLE erosion diagnostically for comparison, models overland detachment in sub-daily runs, lags surface sediment release, and routes sediment contributions in lateral and tile flow.

### Source Code Implementation

**Classification: Overview.** This page owns the upland erosion dispatch inside daily HRU surface calculations. Individual equations and routines are owned by [MUSLE](musle/README.md), [USLE](usle/README.md), [Rainfall Erodibility Index](usle/rainfall-erodibility-index.md), [Snow Cover Effects](snow-cover-effects.md), [Sediment Lag in Surface Runoff](sediment-lag-in-surface-runoff.md), and [Sediment in Lateral and Groundwater Flow](sediment-in-lateral-and-groundwater-flow.md).

| Component | Relationship to current SWAT+ code |
| --- | --- |
| Daily MUSLE sediment yield | Direct. Evaluates [`ero_cfactor`](musle/cover-and-management-factor.md) and [`ero_ysed`](musle/README.md) whenever `surfq(j) > 1.e-6` and `qp_cms > 1.e-6`. |
| Daily USLE comparison | Direct. Evaluated inside `ero_ysed` using `ero_eiusle` (`usle_ei`) for reporting comparison only. |
| Sub-daily splash/overland erosion | New in SWAT+. Calls `ero_ovrsed` when `qday > 1.e-6` and `qp_cms > 1.e-6` to populate sub-daily `hhsedy(j,k)` for lag routing. |
| Snow cover protection | Divergent inside `ero_ysed`; see [Snow Cover Effects](snow-cover-effects.md). |
| Surface sediment lag & lateral flow | Direct dispatch in `hru_control` to `swr_latsed` and `stor_surfstor`; see [Sediment Lag](sediment-lag-in-surface-runoff.md) and [Lateral Flow Sediment](sediment-in-lateral-and-groundwater-flow.md). |

Within HRU surface hydrology, [`surface.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/surface.f90#L69-L79) dispatches rainfall erosivity, sub-daily overland erosion, daily cover factor calculation, and MUSLE/USLE sediment yield after runoff and peak rate are known (note `qday` equals unlagged `surfq(j)` at line 62 because `sq_surfst` is commented out):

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Rainfall erosivity dispatch | `ero_eiusle` | Owned by [Rainfall Erodibility Index](usle/rainfall-erodibility-index.md) |
| Sub-daily overland/splash erosion | `ero_ovrsed` | Computes sub-daily splash and shear detachment into `hhsedy(j,k)` for sub-daily lag routing |
| Daily cover factor | `ero_cfactor` | Owned by [Cover and Management Factor](musle/cover-and-management-factor.md) |
| Daily MUSLE & USLE yield | `ero_ysed` | Owned by [MUSLE](musle/README.md), [Snow Cover Effects](snow-cover-effects.md), and [USLE](usle/README.md) |
| Surface runoff & peak rate | `surfq(j)`, `qp_cms` | Owned by [Chapter 2:1](../../section-2-hydrology/chapter-2-1-surface-runoff/README.md) |

### Related literature

Wischmeier and Smith (1965, 1978) established the empirical USLE framework, and Williams (1975b, 1995) replaced the rainfall erosivity term with a runoff-energy term in MUSLE to predict event and daily watershed sediment yield.

### Changes from SWAT 2009

Daily MUSLE and diagnostic USLE routing remain similar in structure to SWAT 2009, while SWAT+ replaces the minimum-$C$ cover formula with an APEX-style residue and biomass cover formulation in `ero_cfactor`, adds explicit sub-daily overland detachment (`ero_ovrsed`), and sets `qday = surfq(j)` prior to peak-rate and erosion evaluation inside `surface`.
