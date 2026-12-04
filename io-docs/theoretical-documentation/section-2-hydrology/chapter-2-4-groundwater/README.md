# Chapter 2:4 Groundwater

Groundwater can receive drainage from the soil profile and seepage from connected surface-water objects. It can leave storage by baseflow, seepage, revap or pumping. SWAT+ provides an aquifer-object approach and a separate gridded groundwater module.

* [Groundwater systems](2-4.1-groundwater-systems.md)
* [Aquifer water balance](2-4.2-shallow-aquifer/README.md)
* [Deeper aquifers](2-4.3-deep-aquifer.md)

### Source Code Implementation

The daily object dispatcher uses [command](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L293-L306) to call the gridded groundwater routine or the aquifer-object routine for the corresponding object. The aquifer-object pathway is described in this chapter.
