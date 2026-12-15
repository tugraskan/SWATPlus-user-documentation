# mo_init

First calendar month in a monthly series, from 1 to 12. Enter zero for annual layouts. When the simulation starts within a series that begins after January, the initialization can select the wrong row because its index omits the initial month offset.

See [cli_read_atmodep.f90](https://github.com/swat-model/swatplus/blob/5d5a7a5392dd85cb222d79b88a9e83fc562c624b/src/cli_read_atmodep.f90#L40-L66).
