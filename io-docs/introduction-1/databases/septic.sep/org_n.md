---
description: Organic nitrogen in the septic tank effluent
---

# org\_n

**Code reference:** `sepdb(is)%orgnconcs` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/septic_data_module.f90#L13)).

Intended to be split between two soil organic N pools ([`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L176-L179)).

{% hint style="warning" %}
No effect in SWAT+ dev (`9ad57fee`): the value enters the biozone calculations multiplied by the septic effluent inflow ([`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L121), [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L170-L187)), and that inflow is set to zero and never given a value ([`zero1.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/zero1.f90#L48)). This comes from source reading, not a model run.
{% endhint %}

The concentration of organic nitrogen for a conventional system ranges between 9.4 and 15 mg N/L.
