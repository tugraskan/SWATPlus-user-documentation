# Phosphorus

Although plant phosphorus demand is considerably less than nitrogen demand, phosphorus is required for many essential functions. The most important of these is its role in energy storage and transfer. Energy obtained from photosynthesis and metabolism of carbohydrates is stored in phosphorus compounds for later use in growth and reproductive processes.

This chapter describes the soil phosphorus pools and their transformations:

* [Phosphorus Cycle](phosphorus-cycle/README.md) and [Initialization of Soil Phosphorus Levels](phosphorus-cycle/initialization-of-soil-phosphorus-levels.md)
* [Mineralization, Decomposition and Immobilization](mineralization-and-decomposition-immobilization/README.md)
* [Sorption of Inorganic P](sorption-of-inorganic-p.md)
* [Leaching](leaching.md)
* [Phosphorus in the Shallow Aquifer](phosphorus-in-the-shallow-aquifer.md)

The organic phosphorus pools follow the carbon option selected for the simulation: the static-carbon option uses a humus active/stable pool pair with fresh residue decomposition, while the Century-based option couples organic carbon, nitrogen and phosphorus pools (see [Carbon](../carbon/README.md)). The inorganic phosphorus pools and their sorption are the same in both options.

### Source Code Implementation

**Classification: Overview.** This page owns only the choice of inorganic phosphorus routine. The call sequence of the nitrogen and organic-pool routines is owned by [Chapter 3:1](../chapter-3-1-nitrogen/README.md).

| Process | Relationship to current SWAT+ code |
| --- | --- |
| Residue decomposition and mineralization | With the static-carbon option, residue decomposition and mineralization are called in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L388-L392) (`rsd_decomp`, `nut_nminrl`); the Century option uses its own routines (`cbn_zhang2`), see [Carbon](../carbon/README.md). |
| Sorption of inorganic P | Solution–active–stable equilibration, selected by the soil phosphorus model switch [soil\_p](../../../introduction-1/basin-1/codes.bsn/soil_p.md) (below). |
| Phosphorus loss with sediment and in solution | `nut_psed` is called at [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L538) and `nut_solp` at [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L563). |
| Shallow aquifer phosphorus | Called from the aquifer command routine `aqu_1d_control` at [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L302); the aquifer mineral P output is copied at [`aqu_1d_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/aqu_1d_control.f90#L175). |

The soil phosphorus model switch selects the sorption routine in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L408-L412):

```fortran
        if (bsn_cc%sol_P_model == 1) then
          call nut_pminrl2
        else
          call nut_pminrl
        end if
```
