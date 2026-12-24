# Leaching

Phosphorus moves in soil mainly by diffusion over distances of $1\text{–}2\ \text{mm}$ in the soil solution, driven by concentration gradients that plant roots create when they deplete solution P. Because soluble P is strongly retained by soil particles, it is far less mobile than nitrate, and very little reaches depth by percolation. SWAT+ therefore treats P loss from a layer in water as a small fraction of that layer's labile P, controlled by the phosphorus percolation coefficient and the layer bulk density.

The equation that SWAT 2009 gave here (a top-$10\ \text{mm}$ layer percolating into the first layer) is not used in SWAT+. Soluble P losses in surface runoff, percolation, and tile flow are all computed in one routine, and the governing equations belong to the soluble phosphorus transport chapter: see [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Soil soluble P leaching and runoff/tile export | — | Cross-referenced process (owned in Section 4). Daily soluble P loss across surface runoff, percolation, and tile drainage is dispatched by `hru_control` to `nut_solp`. |

This page owns only the daily call that dispatches the soluble P transport routine once per HRU day in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L562-L563), after nitrate leaching:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L562-L563)

```fortran
        !! compute phosphorus movement
        call nut_solp
```

All flux calculations execute in [`nut_solp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_solp.f90#L52-L105) using the surface phosphorus partitioning coefficient ([`p\_soil`](../../../introduction-1/basin-1/parameters.bsn/p_soil.md)), the phosphorus percolation coefficient ([`p\_perc`](../../../introduction-1/basin-1/parameters.bsn/p_perc.md)), and layer bulk density ([`bd`](../../../introduction-1/soils/soils.sol/bd.md)); the governing equations and verbatim code reside in [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Surface, percolated & tile soluble P | `surqsolp(j)` (`hls_d(j)%surqsolp`), `hls_d(j)%lchlabp`, `hls_d(j)%tilelabp` | Computed in `nut_solp` ([Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md)) |

### Changes from SWAT 2009

* The top-$10\ \text{mm}$ percolation equation (SWAT 2009 Eq. 3:2.4.1) is replaced by a layer-by-layer exponential retention calculation in `nut_solp` that also covers tile drainage.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §§3:2.4 and 4:2.2, Eq. 3:2.4.1. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
