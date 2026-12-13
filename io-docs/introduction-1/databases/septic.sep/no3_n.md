---
description: Nitrate nitrogen in the septic tank effluent
---

# no3\_n

**Code reference:** `sepdb(is)%no3concs` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/septic_data_module.f90#L11)).

Intended to add, with `no2_n`, to biozone nitrate ([`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L171-L173)).

{% hint style="warning" %}
No effect in SWAT+ dev (`9ad57fee`): the value enters the biozone calculations multiplied by the septic effluent inflow ([`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L121), [`sep_biozone.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sep_biozone.f90#L170-L187)), and that inflow is set to zero and never given a value ([`zero1.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/zero1.f90#L48)). This comes from source reading, not a model run.
{% endhint %}

The concentration of NO3-N for a conventional system ranges from 0 to 1.94 mg N/L. The value varies for different types of septic systems (see Table A-1 of Siegrist et al. (2005)).

#### References

> Siegrist et al. (2005)
