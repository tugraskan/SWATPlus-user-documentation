# Impounded/Depressional Areas

Impounded and depressional areas are simulated as a standing water body overlying the soil profile of a hydrologic response unit (HRU). This ponded representation supports crops such as rice or cranberries that grow in waterlogged conditions, as well as depressional wetlands.

Precipitation, net irrigation, and routed run-on add water to the ponded body. Evaporation draws from standing water, seepage transfers water into the underlying soil profile (with groundwater exchange when enabled), and controlled or weir-regulated outflow discharges water downstream. The full daily water-balance equations, surface-area relationship, seepage constraints, and outflow formulations are presented in [Ponds, Wetlands, and Paddies](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md) (including [Surface Area](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/surface-area.md), [Inflow](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/inflow.md), [Evaporation](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/evaporation.md), [Seepage](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/seepage.md), and [Outflow](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/outflow/README.md)). Management operations specific to flooded rice fields—such as puddling, weir-crest adjustments, and continuous irrigation—are covered in [Paddy Operations](../general-management/paddy-operations.md).

### Model Implementation

Each HRU links to a ponded system through the surface-storage pointer in [hru-data.hru](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md), which points to a record in wetland.wet specifying its [hydrology](../../../introduction-1/wetlands/wetland.wet/hyd.md) and [release](../../../introduction-1/wetlands/wetland.wet/rel.md) definitions. The bottom hydraulic conductivity initialized from [hydrology.wet](../../../introduction-1/wetlands/hydrology.wet/k.md) can be replaced by a puddling operation defined in [puddle.ops](../../../introduction-1/landuse-and-management/puddle.ops/wet_hc.md).

During each daily step, standing-water evaporation is subtracted from existing ponded storage before direct precipitation and net irrigation are added over the full HRU area. For non-paddy wetlands, wetted area varies with storage between 1 and 100 percent of HRU area, whereas paddies are treated as flat fields across the full HRU area. Standard seepage is bounded by available water and soil-profile percolation capacity; when coupled groundwater modeling is active, the wetland exchanges water directly with the groundwater module. Outflow is computed by a reservoir release decision table for non-paddy wetlands and by hourly weir discharge over the active crest from [weir.res](../../../introduction-1/reservoirs/weir.res/README.md) for paddies, with scheduling controlled through [management.sch](../../../introduction-1/landuse-and-management/management.sch/README.md).

Several implementation issues affecting ponded HRU water balances—including per-area versus volumetric run-on units, non-paddy outflow capping, the upward soil-seepage excess check, and the daily efficiency reset for continuous paddy irrigation—are recorded in the model-issues log.

### Changes from SWAT 2009

* SWAT 2009 described impounded and depressional areas as a pointer from water management to Chapter 8:1, using a subbasin drainage fraction and power-law area relationship for ponds and wetlands.
* SWAT+ attaches named wetland and paddy storage directly to individual HRUs, couples seepage with the underlying soil profile, routes non-paddy outflow through release decision tables, and adds a flat-paddy branch with weir-crest and puddling management operations.

### Related literature

* Neitsch et al. (2011), Section 6:2.3, identifies the ponded HRU representation and refers readers to Chapter 8:1 (no numbered equations in Section 6:2.3). Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 377](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404).
