---
description: "Names of the simulated pathogens"
---

# paths

**Code reference:** `cs_db%paths` ([`declaration`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constituent_mass_module.f90#L19), [`read`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constit_db_read.f90#L44-L46)).

One name per pathogen. Enter [num\_paths](num_paths.md) names. Their order is the order of pathogen values in other input files.

SWAT+ looks up each name in [pathogens.pth](../../databases/pathogens.pth/README.md) ([`constit_db_read.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/constit_db_read.f90#L79-L86)). The HRU pathogen routines take each pathogen's parameters from that matched record ([`path_ls_runoff.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/path_ls_runoff.f90#L19-L22)); SWAT+ dev before `f1fcdc5` used the position of the HRU's [path\_hru.ini](../../initialization/path_hru.ini/README.md) record instead. Channel routing still takes the pathogens.pth record at the pathogen's position in this list, not the matched one ([`ch_rtpath.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtpath.f90#L80-L90)). This is a suspected model defect; until it is resolved, keep the first pathogens.pth records in the same order as this list.
