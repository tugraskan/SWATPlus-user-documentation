---
description: Name of the relative humidity station
---

# hmd

**Code reference:** `wst(i)%wco_c%hgage` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/climate_module.f90#L121)).

The name of the relative humidity station is a foreign key referencing the filenames listed in [**hmd.cli**](../hmd.cli-and-humidity-data-files.md).

{% hint style="info" %}
If "sim" is entered instead of a relative humidity station name, the model will generate daily relative humidity values using the weather generator station specified in column [wgn](wgn.md).
{% endhint %}

An unmatched filename logs a warning and leaves the index at zero. Use the exact listed filename for measured data or sim to select generation. See [cli_staread.f90](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/cli_staread.f90#L73-L88).
