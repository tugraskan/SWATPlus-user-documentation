# Phosphorus

Although plant phosphorus demand is considerably less than nitrogen demand, phosphorus is required for many essential functions. The most important of these is its role in energy storage and transfer. Energy obtained from photosynthesis and metabolism of carbohydrates is stored in phosphorus compounds for later use in growth and reproductive processes.

This chapter describes the soil phosphorus pools and their transformations:

* [Phosphorus Cycle](phosphorus-cycle/README.md) and [Initialization of Soil Phosphorus Levels](phosphorus-cycle/initialization-of-soil-phosphorus-levels.md)
* [Mineralization, Decomposition and Immobilization](mineralization-and-decomposition-immobilization/README.md)
* [Sorption of Inorganic P](sorption-of-inorganic-p.md)
* [Leaching](leaching.md)
* [Phosphorus in the Shallow Aquifer](phosphorus-in-the-shallow-aquifer.md)

The organic phosphorus pools follow the carbon option selected for the simulation: the static-carbon option uses a humus active/stable pool pair with fresh residue decomposition, while the Century-based option couples organic carbon, nitrogen, and phosphorus pools (see [Carbon](../carbon/README.md)). The inorganic phosphorus pools and their sorption are the same in both options.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Residue decomposition and mineralization | — | Active dispatch. With static carbon (`bsn_cc%cswat == 0`), [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L394) calls `rsd_decomp` and `nut_nminrl`; the Century option (`bsn_cc%cswat == 2`) calls `cbn_surfrsd_decomp`, `cbn_rsd_transfer`, and `cbn_zhang2` ([Carbon](../carbon/README.md)). |
| Sorption of inorganic P | — | Active dispatch. Solution–active–stable equilibration is selected daily by [`soil\_p`](../../../introduction-1/basin-1/codes.bsn/soil_p.md) (`bsn_cc%sol_P_model`) in `hru_control` (shown below). |
| Phosphorus loss with sediment and in solution | — | Active dispatch. Calls `nut_psed` at [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L538) and `nut_solp` at [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L563) (documented in [Section 4](../../section-4-erosion/nutrient-transport/README.md)). |
| Shallow aquifer phosphorus | — | Active dispatch. Called from [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L302) via `aqu_1d_control`; aquifer mineral P output is copied at [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L175). |

The soil phosphorus model switch [`soil\_p`](../../../introduction-1/basin-1/codes.bsn/soil_p.md) (`bsn_cc%sol_P_model`) selects between the dynamic (`nut_pminrl2`) and static (`nut_pminrl`) inorganic P sorption routines in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L408-L412):

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L408-L412)

```fortran
        if (bsn_cc%sol_P_model == 1) then
          call nut_pminrl2
        else
          call nut_pminrl
        end if
```

### Changes from SWAT 2009

* SWAT+ organizes organic phosphorus cycling under the `cswat` carbon-model switch (`cswat == 0` static humus pools vs. `cswat == 2` coupled Century pools) and adds the `soil_p` switch to select between the static and Vadas and White (2010) dynamic inorganic P sorption routines.
* Soil phosphorus initialization moved into `nutrients.sol` and `plant.ini`, and shallow-aquifer soluble P is computed per aquifer object in `aqu_1d_control`.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Chapter 3:2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
