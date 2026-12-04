# Target Releases for Controlled Reservoirs

Target release rules draw storage towards a selected level over a specified time. The reference can use principal or emergency storage. Other rules can combine target storage with an inflow volume or a minimum rate.

### Source Code Implementation

[res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L124-L152) calculates target releases from storage above the selected reference, optionally with an additional daily release term. [res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L154-L188) provides condition-based target and inflow-target options. The release calculation floors these volumes at zero before the reservoir balance applies the storage limit.

The decision table can also select Hanasaki-style operating rules. For non-irrigation reservoirs, [res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L253-L287) derives a storage-to-annual-inflow ratio from stored monthly inflow records and combines a target release with recent monthly inflow when the ratio is below 0.5. The irrigation branch additionally uses recorded demand ([res_hydro](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L289-L329)).

### Related literature

[Hanasaki, Kanae, and Oki (2006)](https://doi.org/10.1016/j.jhydrol.2005.11.011) describe a reservoir operating scheme based on storage capacity, inflow and release purpose. SWAT+ exposes versions through release actions within the reservoir water balance.
