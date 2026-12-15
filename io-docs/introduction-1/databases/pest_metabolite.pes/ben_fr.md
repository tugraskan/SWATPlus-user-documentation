---
description: "Fraction of parent pesticide degradation in the benthic compartment that forms this daughter metabolite"
---

# ben_fr

**Code reference:** `pestcp(ip)%daughter(imeta)%ben_fr` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/pesticide_data_module.f90#L33)).

Fraction (0–1) used for decay in channel bed sediment ([`ch_rtpest.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/ch_rtpest.f90#L227-L234)). The daughter mass is `parent mass decayed × fraction × (daughter mol_wt / parent mol_wt)`. Reservoirs use [soil\_fr](soil_fr.md) instead.
