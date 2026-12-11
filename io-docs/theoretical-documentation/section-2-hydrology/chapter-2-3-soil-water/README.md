# Chapter 2:3 Soil Water

Water entering the soil profile may be held in soil storage, removed by plant root uptake and soil evaporation, or routed out of the profile through vertical percolation, bypass flow, lateral subsurface flow, or tile drainage. Of these pathways, plant water uptake removes the largest share of water entering the soil profile in most vegetated landscapes. Water that percolates past the bottom of the soil profile enters the vadose zone and recharges connected aquifers, while water exceeding profile saturation capacity can redistribute upward and return to the land surface or surface storage.

* [Soil profile initialization](2-3.0-soil-profile-initialization.md)
* [Soil structure](2-3.1-soil-structure.md)
* [Percolation](2-3.2-percolation.md)
* [Bypass flow](2-3.3-bypass-flow.md)
* [Perched water table](2-3.4-perched-water-table.md)
* [Lateral flow](2-3.5-lateral-flow/README.md)
* [Tile drainage](2-3.6-tile-drainage.md)

### Source Code Implementation

#### Key configuration files and switches

| Input | How SWAT+ uses it |
| --- | --- |
| [soils.sol](../../../introduction-1/soils/soils.sol/README.md) | Defines profile parameters (`hyd_grp`, `perc_crk`, `anion_excl`) and layer depths, bulk density, available water capacity, conductivity, texture, and rock content. |
| [crack in codes.bsn](../../../introduction-1/basin-1/codes.bsn/crack.md) | Enables daily crack-volume estimation and bypass flow (`1` active, `0` inactive). |
| [wtable in codes.bsn](../../../introduction-1/basin-1/codes.bsn/wtable.md) | Selects the perched water-table height algorithm (`0` storage-ratio upper-limit method, `1` DRAINMOD variable water-table depth update). |
| [tiledrain in codes.bsn](../../../introduction-1/basin-1/codes.bsn/tiledrain.md) | Selects the tile drainage equation (`0` drawdown-days equation, `1` DRAINMOD Hooghoudt/Kirkham equations). |
| [hydrology.hyd](../../../introduction-1/hydrology/hydrology.hyd/README.md) | Supplies the HRU bottom-layer percolation coefficient (`perco`), lateral flow multiplier (`latq_co`), and lateral flow travel time (`lat_ttime`). |
| [topography.hyd](../../../introduction-1/hydrology/topography.hyd/README.md) | Supplies HRU slope steepness (`slp`) and lateral flow hillslope length (`lat_len`). |
| [tiledrain.str](../../../introduction-1/structural-practices/tiledrain.str/README.md) | Defines subsurface drain depth, spacing, radius, drawdown time, lag, drainage coefficient, pump capacity, and lateral conductivity multiplier when attached via [landuse.lum](../../../introduction-1/landuse-and-management/landuse.lum/tile.md). |

#### Daily execution sequence

During each daily HRU step in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L303-L360), SWAT+ updates crack volume if crack flow is enabled (`sq_crackvol`), calculates potential and actual evapotranspiration (`et_pot`, `et_act`), computes surface runoff (`surface`, including `sq_crackflow`) or wetland/paddy storage (`wetland_control`), sets daily infiltration `inflpcp`, and invokes [`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L61-L224). Later in the HRU step, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L605) lags daily lateral and tile flows through subsurface storage (`swr_substor`).

Inside [`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L69-L83), incoming water (`inflpcp + irrig(j)%applied + ht1%flo / (hru(j)%area_ha * 10.)` on unponded HRUs, or `inflpcp + ht1%flo / (hru(j)%area_ha * 10.)` on ponded HRUs) enters the soil profile after any gridded groundwater soil transfer ([`gwflow_soil`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L65-L67)):

```fortran
      !! initialize water entering first soil layer
      !! ht1%flo is infiltration from overland flow routing
      if (ires==0) then
        sepday = inflpcp + irrig(j)%applied + ht1%flo / (hru(j)%area_ha * 10.)
      else
        sepday = inflpcp + ht1%flo / (hru(j)%area_ha * 10.)
      endif
      
      !hru(j)%water_seep = 0.

      !! calculate crack flow 
      if (bsn_cc%crk == 1) then 
        call swr_percmacro
        sepday = sepday - sepcrktot
      endif
```

Optional crack bypass flow (`swr_percmacro`) runs first and deducts `sepcrktot` from `sepday`. Remaining `sepday` is then routed downward in `1000` mm slugs through soil layers via `swr_percmicro`, `swr_satexcess` pushes any water above layer saturation upward, and `wt_shall` and optional tile drainage (`swr_drains` or `swr_origtile`) are evaluated when the second soil layer is unfrozen ([`swr_percmain.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_percmain.f90#L85-L224)).
