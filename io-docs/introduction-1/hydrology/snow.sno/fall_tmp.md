---
description: Snowfall temperature threshold
---

# fall\_tmp

**Code reference:** `snodb(isno)%falltmp` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/hru_module.f90#L74)).

Mean daily air temperature threshold in °C. At or below this threshold, [`sq_snom.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/sq_snom.f90#L51-L61) transfers effective precipitation to the snowpack as snowfall. The built-in snow record uses 0 °C.
