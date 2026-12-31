# Measured Daily Outflow

Observed discharge can prescribe a reservoir release when reproducing a period of known operations. Daily records retain day-to-day changes. A monthly or annual value holds the same daily release through its period and smooths out peaks and short interruptions.

Each record value is a release volume in cubic meters per day, including values in monthly and annual records. Discharge reported as a mean flow rate in cubic meters per second must be converted to daily volume before input.

A reservoir can release less than prescribed on days when it runs short of water. The discharge record supplies water outflow only. Sediment and solute export are calculated from the reservoir's simulated constituent stores.

### Model Implementation

A measured release is one of the actions in a release table in [res_rel.dtl](../../../../../introduction-1/decision-tables/res_rel.dtl/README.md). The action names an entry in [recall_db.rec](../../../../../introduction-1/point-sources-and-inlets/recall_db.rec/README.md), and the time series is read through [recall.rec](../../../../../introduction-1/point-sources-and-inlets/recall.rec/README.md). SWAT+ applies no unit conversion. It then applies the outflow smoothing lag, if one is set, and never releases more than the water available.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (2)</summary>

* **The measured series is chosen by position, not by name:** SWAT+ uses the record in recall.rec that has the same position number as the named entry in recall_db.rec. The record name given in recall_db.rec is not used, so the two files must list their entries in the same order (from source reading).
* **A name that matches nothing releases nothing:** if the action names an entry that is not in recall_db.rec, no measured release is added and no warning is written (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 had separate daily and monthly measured-release methods that converted discharge in cubic meters per second to volume.
- SWAT+ uses one release action that reads daily, monthly, or annual records already expressed as daily volumes.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:1.1.5.1–8:1.1.5.2, Eq. 8:1.1.8, pp. 517–518. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=546)
