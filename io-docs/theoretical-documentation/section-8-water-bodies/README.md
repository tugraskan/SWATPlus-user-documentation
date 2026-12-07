# Section 8: Water Bodies

<figure><img src="../../.gitbook/assets/image (5).png" alt=""><figcaption></figcaption></figure>

Water bodies store runoff, precipitation, and upstream inflows temporarily along the landscape or stream network, modifying peak discharge, sediment concentrations, nutrient transformations, and downstream water quality.

SWAT+ distinguishes two physical categories of impoundments:

- **Stream-network reservoirs:** Standalone impoundments placed directly on the routing network, receiving upstream reach hydrographs and releasing regulated or uncontrolled outflows downstream.
- **On-field ponds, wetlands, and rice paddies:** Impoundments embedded within individual Hydrologic Response Units (HRUs), receiving local surface run-on, tile inflow, direct precipitation, irrigation applications, and overbank channel spills while interacting with the underlying soil profile.

Topics covered in Section 8:

- [Impoundment Water Routing](impoundment-water-routing/README.md) — water balance, geometry, precipitation, evaporation, seepage, and outflow rules for [Ponds and Wetlands](impoundment-water-routing/ponds-wetlands/README.md) and [Reservoirs](impoundment-water-routing/reservoirs/README.md).
- [Sediment in Water Bodies](sediment-in-water-bodies/README.md) — completely mixed water-body sediment mass balance, settling, and outflow.
- [Nutrients in Water Bodies](nutrients-in-water-bodies/README.md) — nitrogen and phosphorus settling and decay in impoundments.
- [Pesticides in Water Bodies](pesticides-in-water-bodies/README.md) — water-column and benthic pesticide partitioning, degradation, volatilization, diffusion, and burial.
- [Bacteria in Water Bodies](bacteria-in-water-bodies/README.md) — pathogen die-off in impoundments.

### Source Code Implementation

Stream-network reservoirs (`"res"` objects) are dispatched through [`res_control.f90#L1-L266`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L1-L266), whereas HRU-embedded ponds, wetlands, and paddies are evaluated inside HRU execution ([`hru_control.f90#L272-L352`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L272-L352)) via [`wetland_control.f90#L1-L282`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L1-L282), with standing-water evaporation handled separately in [`et_act.f90#L139-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/et_act.f90#L139-L200). Both impoundment classes share decision-table evaluation ([`res_hydro.f90#L1-L353`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_hydro.f90#L1-L353)) and sediment settling ([`res_sediment.f90#L1-L64`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L1-L64)).

| Input | How SWAT+ uses it |
| --- | --- |
| [`reservoir.res`](../../introduction-1/reservoirs/reservoir.res/README.md) | Links each network reservoir to its initialization, hydrology, release, sediment, and nutrient records |
| [`wetland.wet`](../../introduction-1/wetlands/wetland.wet/README.md) | Links each wetland/paddy HRU to its initialization, hydrology, release, sediment, nutrient, and weir records |
