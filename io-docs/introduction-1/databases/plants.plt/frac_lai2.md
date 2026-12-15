---
description: >-
  Fraction of the maximum leaf area index corresponding to the 2nd point on the
  leaf area development curve
---

# frac\_lai2

**Code reference:** `pldb(ic)%frlai2` ([declaration](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_data_module.f90#L91)).

Fraction of the maximum leaf area index at population [plnt\_pop2](plnt_pop2.md). The two points (population, leaf area fraction) are meant to define an S-curve that lowers the maximum leaf area at low plant populations. Populations are divided by 1001 internally, and the curve is fitted only if `plnt_pop1 + plnt_pop2` is positive ([`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plantparm_init.f90#L43-L48)). The reduction applies only when the plant community sets a population.

{% hint style="warning" %}
Suspected defect (source reading): at initialization the model puts `plnt_pop1` and `plnt_pop2` themselves into the curve instead of the fitted shape values ([`plant_init.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/plant_init.f90#L332-L337)). Transplanting uses the fitted values ([`mgt_transplant.f90`](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/mgt_transplant.f90#L51)).
{% endhint %}
