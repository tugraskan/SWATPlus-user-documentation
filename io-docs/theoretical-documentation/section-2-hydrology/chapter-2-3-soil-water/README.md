# Chapter 2:3 Soil Water

Water entering the soil profile may be held in storage, taken up by plants, evaporated, or routed away as lateral flow, tile flow, or percolation. Percolation below the root zone may recharge a connected aquifer. Water exceeding profile saturation can return to the surface.

* [Soil profile initialization](2-3.0-soil-profile-initialization.md)
* [Soil structure](2-3.1-soil-structure.md)
* [Percolation](2-3.2-percolation.md)
* [Bypass flow](2-3.3-bypass-flow.md)
* [Perched water table](2-3.4-perched-water-table.md)
* [Lateral flow](2-3.5-lateral-flow/README.md)
* [Tile drainage](2-3.6-tile-drainage.md)

### Source Code Implementation

[swr_percmain](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L61-L136) adds incoming water to soil layers and calls the matrix and optional crack-flow routines. It then redistributes saturation excess. The same routine estimates the perched water table and applies tile drainage where configured ([swr_percmain](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L143-L218)).
