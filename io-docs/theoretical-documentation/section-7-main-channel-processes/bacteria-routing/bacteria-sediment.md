# Bacteria Sediment

Bacteria can be stored in the streambed with sediment and returned to the water when flow picks the sediment up again, so a stream can show high bacteria counts during high flow even without new loading. The SWAT 2009 theory report links this exchange to sediment transport.

When the flow can carry more sediment than it holds, bed sediment is resuspended and releases bacteria into the water. The amount released is the mass of sediment resuspended multiplied by the bacteria concentration in the streambed, which follows a seasonal pattern through the year.

When the flow holds more sediment than it can carry, sediment deposits and takes bacteria with it. The share that settles depends on how bacteria partition between the water and the suspended sediment, which increases with the clay content of the sediment (Bai and Lung, 2005; Pachepsky et al., 2006). The bacteria concentration in the reach is then updated for the amounts released and settled.

The equations are given in the theory report cited below.

### Model Implementation

SWAT+ does not simulate the exchange of bacteria between stream water and streambed sediment. No bacteria are released from the bed when sediment is eroded, and none settle when it deposits.

Starting bacteria values for channel water and streambed can be entered in [path_water.ini](../../../introduction-1/initialization/path_water.ini/README.md).

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **Starting values have no effect:** The starting values for channel water and streambed are not used by any channel calculation that runs (from source reading).
* **Starting values are read from the wrong record:** The values are taken from the record numbered like the pesticide starting record. With no matching pesticide record this reads outside the list, which can stop or corrupt a run (from source reading).

</details>

### Changes from SWAT 2009

* SWAT+ does not include bacteria resuspension or settling in channels.

### Related literature

* Bai, S., and W. S. Lung. (2005). Modeling sediment impact on the transport of fecal bacteria. *Water Research*, 39(20), 5232–5240.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Section 7:5.2, equations 7:5.2.1–7:5.2.8, pp. 507–508. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=535)
* Pachepsky, Y. A., A. M. Sadeghi, S. A. Bradford, D. R. Shelton, A. K. Guber, and T. Dao. (2006). Transport and fate of manure-borne pathogens: Modeling perspective. *Agricultural Water Management*, 86(1–2), 81–92.
