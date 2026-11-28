---
description: Plant/landcover type
---

# plnt\_typ

**Code reference:** `pldb(ic)%typ` ([declaration](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plant_data_module.f90#L27)).

SWAT+ main (`6f515368`) and dev (`aa4179fe`) compare this text literally, so use one of the values below. `warm_annual_tuber` and `cold_annual_tuber` follow the annual rules, and their end-of-season root fraction is forced to 0.7 ([`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plantparm_init.f90#L34-L36)).

| Option       | Description         |
| ------------ | ------------------- |
| perennial    | Perennial plants    |
| warm\_annual | Warm-season annuals |
| cold\_annual | Cold-season annuals |
| warm\_annual\_tuber | Warm-season annuals harvested below ground |
| cold\_annual\_tuber | Cold-season annuals harvested below ground |
| herb\_perennial | SWAT+ dev only: herbaceous perennials whose above-ground growth dies back at dormancy |

Fall-planted land covers will go dormant when daylength is less than the threshold daylength.

On SWAT+ dev, `herb_perennial` is recognized only by the dormancy routine and by the end-of-year count of years to maturity ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_dormant.f90#L51-L75), [`time_control.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/time_control.f90#L349-L352)). Leaf growth, biomass partitioning, root growth, nutrient demand and plant initialization test for `perennial` only, so they treat `herb_perennial` like an annual (for example [`pl_partition.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_partition.f90#L39) and [`plant_init.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/plant_init.f90#L290)).

{% hint style="warning" %}
At the start of dormancy a `herb_perennial` plant adds all of its above-ground mass and carbon, and 40% of its above-ground N and P, to surface residue, and moves the other 60% of the N and P to the roots. The routine sets LAI to 0 but does not remove that mass from the plant's above-ground, leaf, stem or seed pools ([`pl_dormant.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/pl_dormant.f90#L51-L75)), so the same biomass is counted both as standing plant and as residue. This is a suspected model defect found by source reading.
{% endhint %}
