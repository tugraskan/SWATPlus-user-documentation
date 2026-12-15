# Chapter 3:1 Nitrogen

The complexity of the nitrogen cycle and nitrogen’s importance in plant growth have made this element the subject of much research. The nitrogen cycle is a dynamic system that includes the water, atmosphere, and soil. Plants require nitrogen more than any other essential element excluding carbon, oxygen, and hydrogen. Nitrogen is modeled by SWAT+ in the soil profile and in the shallow aquifer across the following processes:

* [3:1.1 Nitrogen Cycle in the Soil](3-1.1-nitrogen-cycle-in-the-soil/README.md) — valence states, soil nitrogen pools, and [initialization](3-1.1-nitrogen-cycle-in-the-soil/3-1.1.1-initialization-of-soil-nitrogen-levels.md)
* [3:1.2 Mineralization & Decomposition / Immobilization](3-1.2-mineralization-and-decomposition-immobilization/README.md) — temperature and water controls, [humus mineralization](3-1.2-mineralization-and-decomposition-immobilization/3-1.2.1-humus-mineralization.md), and [residue decomposition](3-1.2-mineralization-and-decomposition-immobilization/3-1.2.2-residue-decomposition-and-mineralization.md)
* [3:1.3 Nitrification & Ammonia Volatilization](3-1.3-nitrification-and-ammonia-volatilization.md)
* [3:1.4 Denitrification](3-1.4-denitrification.md)
* [3:1.5 Atmospheric Deposition](3-1.5-atmospheric-deposition/README.md) — [wet deposition in rainfall](3-1.5-atmospheric-deposition/3-1.5.1-nitrogen-in-rainfall.md) and [dry deposition](3-1.5-atmospheric-deposition/3-1.5.2-nitrogen-dry-deposition.md)
* [3:1.6 Fixation](3-1.6-fixation.md)
* [3:1.7 Upward Movement of Nitrate in Water](3-1.7-upward-movement-of-nitrate-in-water.md)
* [3:1.8 Leaching](3-1.8-leaching.md)
* [3:1.9 Nitrate in the Shallow Aquifer](3-1.9-nitrate-in-the-shallow-aquifer.md)

### Source Code Implementation

**Classification: Chapter Overview & Model Dispatch**

Daily HRU soil-nitrogen cycling in SWAT+ branches on the basin carbon option (`bsn_cc%cswat`, configured via [`carbon`](../../../introduction-1/basin-1/codes.bsn/carbon.md) in `codes.bsn`). In the daily landscape control routine [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L394), static-carbon simulations (`bsn_cc%cswat == 0`) run legacy surface and subsurface residue decay together with active/stable humus mineralization and inline denitrification (`rsd_decomp` and `nut_nminrl`):

```fortran
        if (bsn_cc%cswat == 0) then
          !! compute surface residue decomposition for each plant in community
          call rsd_decomp
          !! compute soil residue (roots and tilled in) decomposition and nitrogen and phosphorus mineralization
          call nut_nminrl
          !call nut_nitvol
        end if
```

When coupled carbon–nitrogen–phosphorus cycling is active (`bsn_cc%cswat == 2`), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L396-L406) calls `cbn_surfrsd_decomp`, `cbn_rsd_transfer`, and `cbn_zhang2` ([Carbon](../carbon/README.md)), and both modes then share `nut_nitvol` (plus `nut_nrain` at [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L543), `et_act`, `pl_nup` / `pl_nfix`, `nut_nlch`, and `aqu_1d_control`).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Carbon model switch | `bsn_cc%cswat` | [`carbon`](../../../introduction-1/basin-1/codes.bsn/carbon.md) in `codes.bsn` (`0` static carbon, `2` coupled C–N–P) |
| Active N subroutines | `rsd_decomp`, `nut_nminrl`, `nut_nitvol`, `nut_nrain`, `et_act`, `pl_nup`, `nut_nlch`, `aqu_1d_control` | Dispatched daily per HRU or aquifer object |

### Changes from SWAT 2009

* SWAT+ organizes soil nitrogen cycling under the `cswat` carbon-model switch, preserving the five-pool SWAT 2009 formulation (`cswat == 0`) while also supporting coupled Century/Zhang organic pools (`cswat == 2`).
* Soil nitrogen initialization moved from fixed concentration defaults into `nutrients.sol` and `plant.ini`, and shallow-aquifer groundwater objects now track nitrate in `aquifer.aqu` and `aqu_1d_control`.

### Related literature

* Neitsch et al. (2011), Chapter 3:1, present the SWAT 2009 soil and shallow-aquifer nitrogen cycle theory.
