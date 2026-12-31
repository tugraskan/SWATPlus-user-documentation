# Pesticide Transport

The transport of pesticide from land areas into streams and water bodies is a result of soil weathering and erosion processes. Excessive loading of pesticides in streams and water bodies can produce toxic conditions that harm aquatic life and render the water unfit for human consumption. This chapter reviews the algorithms governing phase partitioning and movement of soluble and sorbed forms of pesticide from land areas to the stream network. Pesticide transport algorithms in SWAT+ were adapted from EPIC (Williams, 1995), with extensions for multiple constituent species and subsurface tile drainage.

The pages in this chapter cover:

* [Phase Distribution of Pesticide](phase-distribution-of-pesticide.md) — solid-solution phase partitioning using the organic-carbon normalized adsorption coefficient.
* [Movement of Soluble Pesticide](movement-of-soluble-pesticide.md) — soluble pesticide extraction in surface runoff, tile drainage, lateral flow, and vertical percolation.
* [Transport of Sorbed Pesticide](transport-of-sorbed-pesticide/README.md) — sediment-attached pesticide loading and its [Enrichment Ratio](transport-of-sorbed-pesticide/enrichment-ratio.md).
* [Pesticide Lag in Surface Runoff and Lateral Flow](pesticide-lag-in-surface-runoff-and-lateral-flow.md) — theoretical lag equations for surface, lateral, and sediment-bound pesticide loads.

### Model Implementation

Each simulation day within a hydrologic response unit (HRU), after canopy wash-off, plant uptake, and degradation are evaluated (see [Pesticides (Section 3)](../../section-3-nutrients-pesticides/pesticides/README.md)), SWAT+ computes soluble pesticide partitioning and leaching across soil layers for every simulated pesticide, extracting loads into surface runoff, subsurface tile drainage, lateral flow, and percolation. On days with positive surface runoff, peak runoff rate, and effective precipitation, SWAT+ computes the shared storm enrichment ratio and, when sediment yield is positive, calculates sediment-attached pesticide transport.

In the current source code, pesticide outflows are not passed through the surface or subsurface lag buffers, so daily unlagged soluble, tile, lateral, and sorbed pesticide loads enter the outgoing HRU hydrographs directly. Additional implementation details and known source-code discrepancies (including the soil organic carbon pool-unit mismatch in sorbed pesticide detachment) are documented on the individual process pages linked above.

### Changes from SWAT 2009

* Supports an arbitrary user-defined list of active pesticides per simulation rather than a fixed pair of HRU pesticides.
* Adds subsurface tile-drainage pesticide leaching alongside surface runoff, lateral flow, and vertical percolation.
* Uses layer drainable porosity above wilting point and a unified mobile-water concentration calculation across runoff, lateral, tile, and percolation pathways.

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:3, p. 280. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=305)
* Williams, J. R. (1995). Chapter 25: The EPIC model. In V. P. Singh (Ed.), *Computer Models of Watershed Hydrology* (pp. 909–1000). Water Resources Publications.
