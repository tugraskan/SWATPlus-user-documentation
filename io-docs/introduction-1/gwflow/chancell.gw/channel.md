---
description: "SWAT+ channel number"
---

# channel

**Code reference:** `channel` ([declaration](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_chan_read.f90#L22), [read](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_chan_read.f90#L60)).

Number of the SWAT+ channel (`chandeg` object) in this cell. The channel supplies the width and the default depth; the water exchanged is added to or taken from its inflow for the day (`ht1`) ([`gwflow_channel_exch.f90`](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/gwflow_channel_exch.f90#L46-L51)). SWAT+ does not check that the number is within the number of channels.
