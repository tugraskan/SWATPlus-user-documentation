# Reservoir and wetland

Both report families use the `res_cs` row in [print.prt](../../introduction-1/simulation-settings/print.prt/README.md), require `sp_ob%res > 0` for file opening, and print the same `rescs_hdr` headings (CSV files place `rescs_hdr` directly on line 2 with no units note row). The wetland writer skips the diversion group (`div`), which shifts the stored mass, concentration, and volume values left by three columns. The individual pages show the values each writer produces. [File creation](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_const.f90#L597-L1006)

| File family | Schema |
| --- | --- |
| `reservoir_cs_*` | [Reservoir constituent output](reservoir.md) |
| `wetland_cs_*` | [Wetland constituent output](wetland.md) |

[Back to the Conservative Constituents index](README.md).
