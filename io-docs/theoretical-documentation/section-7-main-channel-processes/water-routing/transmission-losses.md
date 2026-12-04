# Channel Transmission Losses

Channel transmission loss moves water out of reach storage through the channel bed. The standard calculation uses effective conductivity and channel footprint.

$$L=\min(V_c,24K L_c W_c)$$

where $L$ and $V_c$ are daily transmission loss and available channel storage in m$^3$, $K$ is channel bed conductivity in mm h$^{-1}$, $L_c$ is channel length in km and $W_c$ is channel width in m.

### Source Code Implementation

[ch_rtmusk](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtmusk.f90#L194-L208) evaluates the width-based loss after overwriting a wetted-perimeter calculation. It removes the bounded volume from storage. With gridded groundwater active, the reported conventional channel seepage is set to zero. The storage deduction occurs before that reporting condition. The gridded exchange itself is computed separately in [sd_channel_control3](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/sd_channel_control3.f90#L146-L151).
