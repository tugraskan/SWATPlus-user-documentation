# Impounded/Depressional Areas

In some places, water collects on the land instead of flowing to a stream. This happens in flat or young landscapes with closed hollows, often called potholes, and in fields with banks that hold water for crops such as rice or cranberries. The standing water changes how much evaporates, how much soaks into the soil, and when water reaches the stream.

Such an area is simulated as a layer of water on top of the soil of a hydrologic response unit (HRU). Each day, the water changes as follows:

* It gains rain, irrigation, and runoff from connected land.
* It loses water to evaporation and to seepage into the soil.
* It releases water when it is deep enough to reach the outlet.

If the soil below is full, seepage slows down and the water stays on the surface. The full water balance and its equations are described in Section 8 under [Ponds, Wetlands, and Paddies](../../section-8-water-bodies/impoundment-water-routing/ponds-wetlands/README.md).

### Model Implementation

**Setting up standing water.** An HRU holds standing water if [surf_stor](../../../introduction-1/hydrologic-response-units/hru-data.hru/surf_stor.md) names a record in [wetland.wet](../../../introduction-1/wetlands/wetland.wet/README.md). The sizes and the seepage rate are set in [hydrology.wet](../../../introduction-1/wetlands/hydrology.wet/README.md).

There are two types:

| | Wetland or pothole | Paddy |
| --- | --- | --- |
| Chosen by | Any hydrology record not named paddy | A hydrology record named paddy, in [hyd](../../../introduction-1/wetlands/wetland.wet/hyd.md) |
| Shape | The water covers more of the HRU as it gets deeper | Flat field; the water always covers the whole HRU |
| Outflow | A release table in [res_rel.dtl](../../../introduction-1/decision-tables/res_rel.dtl/README.md) | A weir, described in [weir.res](../../../introduction-1/reservoirs/weir.res/README.md) |

**Management.** Irrigation can be applied to both types; see [Irrigation](irrigation/README.md). Puddling, weir changes, and refilling to a target depth are described under [Paddy Irrigation, Puddling and Weirs](../general-management/paddy-operations.md).

**Turning standing water on and off.** A decision table in [lum.dtl](../../../introduction-1/decision-tables/lum.dtl/README.md) can stop an HRU from holding water, for example for a dry crop, and start it again later.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Water lost when standing water is turned off:** The water on the field is deleted instead of released. In a test, 30 mm of standing water disappeared in one day without any outflow. Lowering the weir before turning it off drains a paddy properly (confirmed by run).
* **Wetland named in the decision table:** When standing water is turned on, the record named in the table is ignored. The HRU always gets the record set in its own data. If none is set there, nothing happens, although the management output file reports that standing water was turned on (confirmed by run).

Issues that affect the water balance itself are listed on the pages of Section 8.

</details>

### Changes from SWAT 2009

* SWAT 2009 treated a pothole as a cone, and calculated the water surface from the volume and the slope. SWAT+ uses a flat field for a paddy, and a shape set by the user for a wetland.
* Runoff reaches the standing water from the land that is connected to the HRU. SWAT 2009 used a set fraction of each contributing HRU.
* Outflow follows a release table or a weir. SWAT 2009 used overflow above a maximum volume, a release operation, and a set rate of tile flow.

The pothole inputs of SWAT 2009 (Table 8:1-3) correspond to these SWAT+ settings:

| SWAT 2009 input | SWAT+ setting |
| --- | --- |
| IPOT | Wetland record named in the data of the HRU |
| MGT_OP = 13, with IMP_TRIG | Decision-table actions that turn standing water on or off, or the weir height for a paddy |
| POT_FR | Connections between objects |
| POT_VOLX | Depths at the principal and emergency spillways |
| POT_TILE | None |
| EVLAI | None; evaporation from the water stops at a fixed leaf area index of 4 |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 6:2.3, p. 377, [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=404), and Section 8:1.3, Table 8:1-3, pp. 526–530, [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=555)
