# Coarse Fragment Factor

The coarse fragment factor is calculated as an exponential decay function of rock fragment content in the surface soil layer (Williams, 1995):

$$CFRG = \exp\left(-0.053\,rock\right) \qquad \text{4:1.1.17}$$

where:

* $CFRG$ is the coarse fragment factor (dimensionless), and
* $rock$ is the percent rock fragments in the first soil layer (%).

The factor is 1 when the layer has no rock and about 0.59 when it has 10 percent rock.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Coarse fragment factor | 4:1.1.17 | Direct; see known implementation issues below. |

SWAT+ calculates the factor at startup and stores it in the multiplier used by [MUSLE](README.md) and [USLE](../usle/README.md). Rock contents above 98% are [reduced to 98%](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/soil_phys_init.f90#L80) first:

[`hydro_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydro_init.f90#L78-L80)

```fortran
      rock = Exp(-.053 * soil(j)%phys(1)%rock)
      hru(j)%lumv%usle_mult = rock * soil(j)%ly(1)%usle_k *       &
                                 hru(j)%lumv%usle_p * hru(j)%lumv%usle_ls * 11.8
```

The factor is recalculated whenever the multiplier is rebuilt, including when [rock is calibrated](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cal_parm_select.f90#L317-L324). Soft calibration of sediment is an exception; see [Soil Erodibility Factor](soil-erodibility-factor.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $CFRG$ | `rock` | Calculated from the equation above |
| $rock$ (%) | `soil(j)%phys(1)%rock` | Input: [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Tillage does not update the factor:** tillage mixes rock between soil layers and changes the top-layer rock content ([static carbon](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat0.f90#L228-L229) and [dynamic carbon](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_cswat1.f90#L239-L240) options), but the stored multiplier is not rebuilt. MUSLE and USLE keep using the rock content from before tillage (from source reading).

</details>

### Changes from SWAT 2009

* The equation is the same, but is numbered 4:1.1.15 in the SWAT 2009 report.
* The inputs for the MUSLE factors are in different files (Table 4:1-5).

Table 4:1-5: Input variables that pertain to sediment yield.

| SWAT 2009 variable | SWAT 2009 file | SWAT+ input |
| --- | --- | --- |
| `USLE_K` | `.sol` | [usle\_k](../../../../introduction-1/soils/soils.sol/usle_k.md) in `soils.sol` |
| `USLE_C` | `crop.dat` | Replaced by [ero\_rsdfac](../../../../introduction-1/databases/plants.plt/ero_rsdfac.md) and [ero\_biofac](../../../../introduction-1/databases/plants.plt/ero_biofac.md) in `plants.plt` |
| `USLE_P` | `.mgt` | [usle\_p](../../../../introduction-1/landuse-and-management/cons_practice.lum/usle_p.md) in `cons_practice.lum` |
| `SLSUBBSN` | `.hru` | [slp\_len](../../../../introduction-1/hydrology/topography.hyd/slp_len.md) in `topography.hyd` |
| `HRU_SLP` | `.hru` | [slp](../../../../introduction-1/hydrology/topography.hyd/slp.md) in `topography.hyd` |
| `ROCK` | `.sol` | [rock](../../../../introduction-1/soils/soils.sol/rock.md) in `soils.sol` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:1.1.5, Eq. 4:1.1.15, Table 4:1-5, pp. 259–260. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=284)
* Williams, J. R. (1995). The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
