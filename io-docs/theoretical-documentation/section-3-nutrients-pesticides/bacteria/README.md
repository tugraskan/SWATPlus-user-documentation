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

**Classification: Modified.** This page owns only the daily dispatch of the pathogen routines for one HRU. The three routines run only when the number of simulated pathogens is positive; that number is read from the constituent list ([num\_paths](../../../introduction-1/constituents/constituents.cs/num_paths.md) in [constituents.cs](../../../introduction-1/constituents/constituents.cs.md)). Pathogen parameters come from [pathogens.pth](../../../introduction-1/databases/pathogens.pth/README.md) and initial amounts from [path\_hru.ini](../../../introduction-1/initialization/path_hru.ini/README.md). The equations and code of the three routines are owned by the pages linked above.

[hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L582-L587)

```fortran
        !! compute pathogen transport
        if (cs_db%num_paths > 0.) then
          call path_ls_swrouting
          call path_ls_runoff
          call path_ls_process
        end if
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Number of pathogens simulated | `cs_db%num_paths` | [num\_paths](../../../introduction-1/constituents/constituents.cs/num_paths.md) |
| Percolation from the surface layer | `path_ls_swrouting` (called first) | Owned by [Leaching](leaching.md) |
| Runoff and sediment transport | `path_ls_runoff` (called second) | Owned by [Bacteria Transport](../../section-4-erosion/bacteria-transport/README.md) |
| Wash-off, die-off and re-growth | `path_ls_process` (called last) | Owned by [Wash-off](wash-off.md) and [Die-off and re-growth](bacteria-die-off-re-growth.md) |

Within one day the order is therefore percolation, then runoff and sediment loss, then wash-off followed by die-off and re-growth. Pathogen amounts are not reduced by die-off before they leave with runoff or percolation on the same day.

### Related literature

Fecal indicator bacteria and their limits as pathogen surrogates are discussed in the references cited above; the first-order die-off and temperature-adjustment concepts are given on the [die-off and re-growth](bacteria-die-off-re-growth.md) page.

### Changes from SWAT 2009

SWAT 2009 tracked exactly two bacteria populations, a persistent and a less persistent one, each split into foliage, soil solution and sorbed pools. SWAT+ replaces this fixed pair with a user-defined list of pathogens: each pathogen carries one amount on every plant (foliage) and one amount in the surface soil layer, and its parameters are drawn from a pathogen database. Because the soil pool is a single amount per pathogen, SWAT+ has no separate solution and sorbed pools in the die-off step. Instead, the partitioning between dissolved and sediment-attached bacteria is applied only when bacteria leave the surface layer with runoff and sediment.
