# Section 8 Water Bodies

Water bodies store water and alter the timing of flow, evaporation, seepage and sediment transfer. Reservoir objects receive routed inflow from connected objects. Wetlands and paddies are represented through HRU surface storage.

* [Impoundment water routing](impoundment-water-routing/README.md)
* [Sediment in water bodies](sediment-in-water-bodies/README.md)
* [Nutrients in water bodies](nutrients-in-water-bodies/README.md)
* [Pesticides in water bodies](pesticides-in-water-bodies/README.md)
* [Bacteria in water bodies](bacteria-in-water-bodies/README.md)

### Source Code Implementation

[res_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L39-L68) updates reservoir objects. [hru_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L313-L347) invokes [wetland_control](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L55-L81) for configured HRU surface storage.
