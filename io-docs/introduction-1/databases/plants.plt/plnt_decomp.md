---
description: Plant residue decomposition coefficient
---

# plnt\_decomp

**Code reference:** `pldb(ic)%rsdco_pl` ([declaration](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plant_data_module.f90#L74)).

The plant residue decomposition coefficient is the fraction of residue that will decompose in a day assuming optimal moisture, temperature, C:N ratio, and C:P ratio (struct default `0.05`). Values below `1.e-6` are replaced by the basin [rsd\_decomp](../../basin-1/parameters.bsn/rsd_decomp.md) value ([`plantparm_init.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/plantparm_init.f90#L22)).

It scales the daily decay of:

* residue within the soil layers with static soil carbon ([carbon](../../basin-1/codes.bsn/carbon.md) = `0`, [`nut_nminrl.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/nut_nminrl.f90#L171)), and
* surface residue with the dynamic carbon model (`carbon` = `2`, [`cbn_surfrsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cbn_surfrsd_decomp.f90#L115)).

*(Note: with static soil carbon, this coefficient has no effect on **surface** residue. [`rsd_decomp.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/rsd_decomp.f90#L112-L115) calculates a rate from it and then replaces that rate with the basin minimum [rsd\_decay](../../basin-1/parameters.bsn/rsd_decay.md).)*

{% hint style="info" %}
A default value of 0.05 is used for all plant species in the database, but users may vary decomposition by plant species.
{% endhint %}
