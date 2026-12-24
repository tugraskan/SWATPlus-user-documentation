# Leaching

Highly water-soluble pesticides can be transported with percolation deep into the soil profile and potentially pollute shallow groundwater systems. The amount of pesticide that moves depends on how strongly the compound sorbs to soil organic carbon, its solubility, and the volume of water leaving each soil layer.

The algorithm that calculates pesticide leaching also solves for the loss of dissolved pesticide in surface runoff, lateral flow and, where drainage is simulated, tile flow. Its equations are owned by [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) in Section 4, and they are not repeated here. Pesticide percolating out of the lowest soil layer leaves the HRU as the percolation (deep leaching) load.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soil pesticide leaching, runoff, lateral, and tile export | — | Cross-referenced process (owned in Section 4). Daily soluble pesticide movement across surface runoff, tile drainage, lateral flow, and percolation is dispatched by `hru_control` to `pest_lch`. |

This page owns only the daily call that dispatches `pest_lch` once per HRU day in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L520-L521), after wash-off, plant uptake, and degradation:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L520-L521)

```fortran
        !! compute pesticide movement in soil
        call pest_lch
```

All flux calculations execute in [`pest_lch.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pest_lch.f90#L35-L94) using the soil adsorption coefficient ([`soil\_ads`](../../../introduction-1/databases/pesticide.pes/soil_ads.md), `pestdb(ipest_db)%koc`), pesticide solubility ([`solub`](../../../introduction-1/databases/pesticide.pes/solub.md), `pestdb(ipest_db)%solub`), and the pesticide percolation coefficient ([`pest\_perc`](../../../introduction-1/basin-1/parameters.bsn/pest_perc.md), `bsn_prm%percop`); the governing equations and verbatim code reside in [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface, lateral, deep percolation, and tile pesticide losses | `hpestb_d(j)%pest(k)%surq`, `%latq`, `%perc`, `%tileq` | Computed in `pest_lch` ([Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md)) |

### Changes from SWAT 2009

* The leaching, runoff, and lateral-flow algorithm retains the SWAT 2009 structure, and SWAT+ additionally removes dissolved pesticide in tile drainage from the drained soil layer.

### Related literature

* Leonard, R. A., and R. D. Wauchope. (1980). Chapter 5: The pesticide submodel. In W. G. Knisel (ed.), *CREAMS: A field-scale model for chemicals, runoff, and erosion from agricultural management systems* (Conservation Research Report No. 26, pp. 88–112). U.S. Department of Agriculture.
* Leonard, R. A., W. G. Knisel, and D. A. Still. (1987). GLEAMS: Groundwater loading effects of agricultural management systems. *Transactions of the ASAE*, 30, 1403–1418.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §§3:3.3 and 4:3.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
