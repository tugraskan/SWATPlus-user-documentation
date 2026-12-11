# Section 6: Management Practices

Land management changes when plant cover develops, how water moves through the watershed, and how much sediment and nutrients leave a field. SWAT+ represents management through scheduled operations, decision tables that respond to simulated conditions, and practices that modify water or constituent transport.

- [General management](general-management/README.md) covers planting, harvest, grazing, tillage, nutrient and pesticide application, burning, and paddy operations. Puddling changes the soil and ponded water, weirs regulate surface storage, and irrigation supplies water to the field.
- [Water management](water-management/README.md) covers irrigation and the allocation of water from withdrawal points to places of use and return. Manure allocation uses separate source and receiving-field records to link manure supply with application demand.
- [Urban areas](urban-areas/README.md) covers runoff and pollutant buildup and wash-off from developed land. [Septic systems](septic-systems/README.md) describes how on-site wastewater enters and is treated in the soil.
- [Filter strips and grassed waterways](filter-strips-and-grassed-waterways/README.md) describe vegetated practices that slow runoff and retain sediment and nutrients. [Structural practices](conservation-practices/structural-practices.md) include the installation and operation of drainage and other conservation measures. [Tile drainage](../section-2-hydrology/chapter-2-3-soil-water/2-3.6-tile-drainage.md) is covered under Soil Water.

For a [fixed-efficiency practice](conservation-practices/bmp-efficiencies.md), the outgoing load is the portion that remains after an assigned fraction is removed.

$$
L_{\text{out}} = (1-\eta)L_{\text{in}}
$$

where $L_{\text{in}}$ and $L_{\text{out}}$ are the incoming and remaining loads of the same constituent in the same units (for example, tonnes of sediment or kilograms of nitrogen per hectare over the day), and $\eta$ is its dimensionless removal fraction.

### Source Code Implementation

[management.sch](../../introduction-1/landuse-and-management/management.sch/README.md) supplies the explicit operations dispatched by [mgt_operatn.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L42-L50) and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L84-L99). The same schedule can reference automatic tables evaluated by [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L183-L190). [conditions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/conditions.f90#L62-L64) starts with all alternatives eligible and tests the conditions. [actions.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L99-L109) dispatches actions selected by a matching alternative.

[wallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wallo_control.f90#L42-L67) checks compensation for unmet water demand, delivers water, and routes returns. [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L38-L48) evaluates the receiving object's decision table for manure application. The subsequent withdrawal has a source-level defect. The source index and requested mass are both reset at entry. The first-day production update indexes source zero and always selects the first monthly production entry. The withdrawal branch also tests storage before selecting the source and requested mass, and its greater-than comparison disagrees with the comment about available storage. See [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L25-L35) (sources are allocated from index one in [manure_allocation_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_allocation_read.f90#L57-L57)) and [mallo_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L50-L63).

Burning reduces surface humus, residue, and aboveground plant mass in [pl_burnop.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_burnop.f90#L42-L66). Scheduled paddy operations set the weir and ponding target in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L508-L515) and [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L529-L550). Puddling selects wet mixing when ponding exceeds 1 mm in [mgt_sched.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L597-L616), and [mgt_newtillmix_wet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_newtillmix_wet.f90#L74-L81) uses the ponded depth and constituents in the mix. [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L326-L331) calls [wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L27-L37) when enabled ponding falls below the refill threshold. The routine computes refill demand after precipitation and withdraws from configured sources in the channel, reservoir, and aquifer branches ([wet_irrp.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wet_irrp.f90#L61-L99)).

[structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L25-L79) sets tile drain, filter-strip, and grassed-waterway parameters. [structure_set_parms.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/structure_set_parms.f90#L106-L115) loads fixed removal efficiencies and begins the septic branch. The daily HRU control invokes the vegetated practices and fixed efficiencies separately in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L607-L621). [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L589-L596) selects daily or subdaily urban loading. The daily urban routine selects regression or buildup and wash-off in [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L91-L94) and [hru_urban.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_urban.f90#L122-L140). Septic biozone processing requires an enabled system, a simulation year at or after installation, and soil above freezing in [hru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L414-L419). The fixed-efficiency calculation in [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L46-L59) applies to sediment and selected phosphorus and nitrogen loads.

Excerpt from [smp_bmpfixed.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/smp_bmpfixed.f90#L56-L59).

```fortran
      sedorgn(j) = sedorgn(j) * (1. - hru(j)%lumv%bmp_pn)
      !! Soluble Nitrogen
      surqno3(j) = surqno3(j) * (1. - hru(j)%lumv%bmp_sn)
      latno3(j) = latno3(j) * (1. - hru(j)%lumv%bmp_sn)
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Incoming & remaining loads $L_{\text{in}}, L_{\text{out}}$ | `sedyld`, `sedminpa/ps`, `sedorgp`, `surqsolp`, `sedorgn`, `surqno3`, `latno3` | Reduced daily in `smp_bmpfixed` |
| Removal fraction $\eta$ | `hru(j)%lumv%bmp_sed`, `%bmp_pp`, `%bmp_sp`, `%bmp_pn`, `%bmp_sn` | [`sed_eff`](../../introduction-1/structural-practices/bmpuser.str/sed_eff.md), [`soln_eff`](../../introduction-1/structural-practices/bmpuser.str/soln_eff.md) in `bmpuser.str` (`bmp_bac` copied, unused) |
| Explicit & automatic schedule | `mgt%op`, `auto_name` | [`mgt`](../../introduction-1/landuse-and-management/landuse.lum/mgt.md), [`auto_name`](../../introduction-1/landuse-and-management/management.sch/auto_name.md) in `management.sch` |
| Decision-table rules | `d_tbl%cond`, `d_tbl%act` | [`var`](../../introduction-1/decision-tables/lum.dtl/var.md) and [`outcome`](../../introduction-1/decision-tables/lum.dtl/outcome.md) in `lum.dtl` |
| Manure & water allocation | `mallo`, `wallo` | [`dtbl`](../../introduction-1/landuse-and-management/manure_allo.mnu/dtbl.md), [`manure_typ`](../../introduction-1/landuse-and-management/manure_allo.mnu/manure_typ.md), [`point_of_diver.wro`](../../introduction-1/water-allocation/point_of_diver.wro/README.md), [`place_of_use.wro`](../../introduction-1/water-allocation/place_of_use.wro/README.md) |
| Urban & edge-of-field practices | `urb_ro`, `sep`, `vfs`, `grww` | [`urb_ro`](../../introduction-1/landuse-and-management/landuse.lum/urb_ro-1.md), [`sep`](../../introduction-1/landuse-and-management/landuse.lum/sep.md), [`vfs`](../../introduction-1/landuse-and-management/landuse.lum/vfs.md), [`grww`](../../introduction-1/landuse-and-management/landuse.lum/grww.md) in `landuse.lum` |

| Equation or structural rule | Status | Implementation |
| --- | --- | --- |
| Fixed-efficiency load reduction (unnumbered) | Direct | Reduce each supported load by its assigned fraction. |
| Management event selection (structural) | Modified | Ordered calendar or heat-unit operations coexist with conditional rules. |
| SWAT 2009 §6:1.9 continuous fertilizer and §6:2.5 monthly consumptive water-use inputs | Not implemented | Applications and withdrawals use the SWAT+ management and allocation mechanisms described above. |

### Changes from SWAT 2009

The continuous fertilizer operation and the legacy subbasin and reservoir consumptive water-use inputs (§6:1.9 and §6:2.5) were retired. The old `.wus` and `.res` consumptive-use records specified monthly average daily removals. SWAT+ uses object-based diversion, delivery, and return routing for water allocation. Tile drainage is covered in Soil Water.

### Related literature

- Neitsch et al. (2011), the SWAT 2009 baseline for Section 6. [References](../references.md) / [TR-406, Section 6](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=381)
- Bieger et al. (2017), the SWAT+ model restructuring and object-based framework. [References](../references.md) / [Bieger et al. (2017)](https://doi.org/10.1111/1752-1688.12482)
- Arabi et al. (2008), representation of agricultural conservation practices in SWAT. [References](../references.md) / [Arabi et al. (2008)](https://doi.org/10.1002/hyp.6890)
