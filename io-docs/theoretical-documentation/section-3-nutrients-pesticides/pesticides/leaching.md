# Leaching

Highly water-soluble pesticides can be transported with percolation deep into the soil profile and potentially pollute shallow groundwater systems. The amount of pesticide that moves depends on how strongly the compound sorbs to soil organic carbon, its solubility, and the volume of water leaving each soil layer.

The algorithm that calculates pesticide leaching also solves for the loss of dissolved pesticide in surface runoff, lateral flow and, where drainage is simulated, tile flow. Its equations are owned by [Movement of Soluble Pesticide](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) in Section 4, and they are not repeated here. Pesticide percolating out of the lowest soil layer leaves the HRU as the percolation (deep leaching) load.

### Source Code Implementation

**Classification: Link to the owning page.** This page owns only the daily call that triggers the calculation. The leaching, surface runoff, lateral flow and tile equations and their code are on the [Section 4 page](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md).

The [daily HRU control routine](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L521) calls the leaching routine every day, after wash-off, plant uptake and degradation:

```fortran
call pest_lch
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Pesticide lost in surface runoff | `hpestb_d(j)%pest(k)%surq` | Output of the routine; see [Section 4 page](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) |
| Pesticide lost in lateral flow | `hpestb_d(j)%pest(k)%latq` | Output of the routine; see [Section 4 page](../../section-4-erosion/pesticide-transport/movement-of-soluble-pesticide.md) |
| Pesticide leached below the profile (percolation) | `hpestb_d(j)%pest(k)%perc` | Output of the routine; set from the lowest layer only |
| Pesticide lost in tile flow | `hpestb_d(j)%pest(k)%tileq` | Output of the routine; non-zero only when tile flow occurs in the drained layer |
| Soil adsorption coefficient | `pestdb(ipest_db)%koc` | Input: [soil_ads](../../../introduction-1/databases/pesticide.pes/soil_ads.md) |
| Pesticide solubility | `pestdb(ipest_db)%solub` | Input: [solub](../../../introduction-1/databases/pesticide.pes/solub.md) |
| Pesticide percolation coefficient | `bsn_prm%percop` | Input: [pest_perc](../../../introduction-1/basin-1/parameters.bsn/pest_perc.md) |

### Changes from SWAT 2009

The leaching, runoff and lateral-flow algorithm keeps the SWAT 2009 structure. SWAT+ also removes pesticide with tile flow from the drained layer.

### Related literature

[Leonard and Wauchope (1980)](../../references.md) and [Leonard et al. (1987)](../../references.md) describe the CREAMS and GLEAMS pesticide leaching approach on which this algorithm is based.
