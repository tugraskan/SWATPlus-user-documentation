# Bacteria

Contamination of drinking water by pathogenic organisms is a major environmental concern. Similar to water pollution by excess nutrients, water pollution by microbial pathogens can be caused by point and nonpoint sources. Point source contamination normally results from direct entry of wastewater from municipal or water treatment systems into a drinking water supply. Nonpoint sources are harder to identify because they can originate from animal production units, land application of manure, and wildlife.

Agronomic practices that use animal manures contaminated with pathogenic or parasitic organisms appear to be the major source of nonpoint contamination in watersheds. These operations generate substantial amounts of manure that are normally applied raw to relatively limited land areas. Even though manure is a beneficial fertilizer and soil amendment, high rates of raw manure increase the risk of surface or groundwater contamination by excess nutrients and by pathogenic organisms such as Cryptosporidium, Salmonella, or Escherichia coli 0157:H7.

Fecal coliforms (generic forms of bacteria) have customarily been used as indicators of potential pathogen contamination for both monitoring and modeling purposes (Baudart et al., 2000; Hunter et al., 2000; Pasquarell and Boyer, 1995; Walker et al., 1990; Stoddard et al., 1998; Moore et al., 1988). However, waterborne disease outbreaks caused by Cryptosporidium, Norwalk and hepatitis A viruses, and Salmonella have been documented despite acceptably low levels of indicator bacteria (Field et al., 1996).

Three daily processes act on the land-phase pathogen pools, each described on its own page:

* [Wash-off](wash-off.md) moves bacteria from foliage to the soil surface layer on rainy days.
* [Leaching](leaching.md) moves bacteria from the surface layer into the soil profile.
* [Die-off and re-growth](bacteria-die-off-re-growth.md) applies first-order decay or growth to the foliage and surface soil pools.

Transport of pathogens in surface runoff and with sediment, and their delivery to streams, is covered in [Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Daily HRU pathogen dispatch | — | Active dispatch. Executes percolation leaching (`path_ls_swrouting`), runoff/sediment transport (`path_ls_runoff`), and foliar wash-off plus die-off/re-growth (`path_ls_process`) once per HRU day when `cs_db%num_paths > 0`. |
| Surface-layer leaching | — | Delegated to [Leaching](leaching.md) (`path_ls_swrouting`, called first). |
| Runoff and sediment transport | — | Delegated to [Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md) (`path_ls_runoff`, called second). |
| Wash-off, die-off, and re-growth | — | Delegated to [Wash-off](wash-off.md) and [Die-off and re-growth](bacteria-die-off-re-growth.md) (`path_ls_process`, called last). |

This overview page owns no numbered equations. The daily pathogen dispatch executes only when the number of simulated pathogens (`cs_db%num_paths`, read from [`num\_paths`](../../../introduction-1/constituents/constituents.cs/num_paths.md) in [`constituents.cs`](../../../introduction-1/constituents/constituents.cs.md)) is positive; pathogen properties are read from [`pathogens.pth`](../../../introduction-1/databases/pathogens.pth/README.md) and initial amounts from [`path\_hru.ini`](../../../introduction-1/initialization/path_hru.ini/README.md). Within [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587), the three routines run in sequence:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587)

```fortran
        !! compute pathogen transport
        if (cs_db%num_paths > 0.) then
          call path_ls_swrouting
          call path_ls_runoff
          call path_ls_process
        end if
```

Within one day the order is percolation, then runoff and sediment loss, and finally wash-off followed by die-off and re-growth; pathogen amounts are not reduced by die-off before leaving with runoff or percolation on the same day. Individual process equations are owned by [Leaching](leaching.md), [Wash-off](wash-off.md), [Die-off and re-growth](bacteria-die-off-re-growth.md), and Section 4 ([Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md)).

### Changes from SWAT 2009

* SWAT 2009 tracked two fixed bacteria populations (persistent and less persistent), each split into foliage, soil solution, and sorbed pools. SWAT+ replaces this fixed pair with a user-defined list of pathogens, each carrying one pool per plant on foliage and one pool in the surface soil layer, with parameters drawn from a pathogen database.
* Because soil pathogens are tracked as a single surface-layer pool per pathogen, SWAT+ has no separate solution and sorbed pools in the die-off step; solution–sorbed partitioning is applied only during surface runoff and sediment transport.

### Related literature

* Baudart, J., J. Grabulos, J.-P. Barusseau, and P. Lebaron. (2000). *Salmonella* spp. and fecal coliform loads in coastal waters from a point vs. nonpoint source of pollution. *Journal of Environmental Quality*, 29(1), 241–250.
* Field, R., M. Borst, M. Stinson, C. Fan, J. Perdek, D. Sullivan, and T. O'Connor. (1996). *Risk Management Research Plan for Wet Weather Flows*. EPA/600/R-96/140, U.S. Environmental Protection Agency, Cincinnati, OH.
* Hunter, C., J. Perkins, J. Tranter, and P. Hardwick. (2000). Fecal bacteria in the waters of an upland area in Derbyshire, England: The influence of agricultural land use. *Journal of Environmental Quality*, 29(4), 1253–1261.
* Moore, J. A., J. D. Smyth, E. S. Baker, and J. R. Miner. (1988). *Evaluating coliform concentrations in runoff from various animal waste management systems*. Special Report 817, Department of Agricultural Engineering, Oregon State University, Corvallis, OR.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §3:4. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Pasquarell, G. C., and D. G. Boyer. (1995). Agricultural impacts on bacterial water quality in karst groundwater. *Journal of Environmental Quality*, 24(5), 959–969.
* Stoddard, C. S., M. S. Coyne, and J. H. Grove. (1998). Fecal bacteria survival and infiltration through a shallow agricultural soil: Timing and tillage effects. *Journal of Environmental Quality*, 27(6), 1516–1523.
* Walker, S. E., S. Mostaghimi, T. A. Dillaha, and F. E. Woeste. (1990). Modeling animal waste management practices: Impacts on bacteria levels in runoff from agricultural lands. *Transactions of the ASAE*, 33(3), 807–817.
