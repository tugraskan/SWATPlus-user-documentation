# Leaching

Phosphorus moves in soil mainly by diffusion over distances of 1–2 mm in the soil solution, driven by concentration gradients that plant roots create when they deplete solution P. Because soluble P is strongly retained by soil particles, it is far less mobile than nitrate, and very little reaches depth by percolation. SWAT+ therefore treats P loss from a layer in water as a small fraction of that layer's labile P, controlled by the phosphorus percolation coefficient and the layer bulk density.

The equation that SWAT 2009 gave here (3:2.4.1, a top-10-mm layer percolating into the first layer) is not used in SWAT+. Soluble P losses in runoff, percolation and tile flow are all computed in one routine, and the governing equations belong to the soluble phosphorus transport chapter: see [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md).

### Source Code Implementation

**Classification: Relocated.** This page owns only the daily call that dispatches the soluble P routine; the equations and code of that routine are owned by [Soluble Phosphorus Movement](../../section-4-erosion/nutrient-transport/soluble-phosphorus-movement.md). The routine is called once per day for each HRU in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L562-L563), after nitrate leaching:

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L562-L563)

```fortran
        !! compute phosphorus movement
        call nut_solp
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Soluble P lost in surface runoff | `surqsolp(j)` (`hls_d(j)%surqsolp`) | Section 4 page; [`p_soil`](../../../introduction-1/basin-1/parameters.bsn/p_soil.md) |
| Soluble P leached below a layer, and out of the profile | `plch`, `hls_d(j)%lchlabp` (bottom layer) | Section 4 page; [`p_perc`](../../../introduction-1/basin-1/parameters.bsn/p_perc.md), [`bd`](../../../introduction-1/soils/soils.sol/bd.md) |
| Soluble P in tile flow | `hls_d(j)%tilelabp` | Section 4 page; `qtile` and `p_perc` |

### Changes from SWAT 2009

* The top-10-mm percolation equation (3:2.4.1) is replaced by a layer-by-layer exponential retention calculation that also covers tile drainage.

### Related literature

* Neitsch et al. (2011), Section 3:2.4, give the SWAT 2009 phosphorus leaching equation.
