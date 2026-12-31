# Sediment Outflow from Water Bodies

Released water carries suspended sediment at the concentration remaining after settling. Physically, outgoing sediment cannot exceed the suspended mass available in storage.

$$
M_{\text{out}} = \frac{C_f V_{\text{out}}}{10^6} \qquad \text{8:2.3.1}
$$

where:

- $M_{\text{out}}$ is the sediment mass transported out of the water body with outflow during the day (metric tons).
- $C_f$ is the suspended sediment concentration remaining after [settling](settling.md) ($\text{mg/L}$).
- $V_{\text{out}}$ is the outflow volume supplied to the sediment routine ($\text{m}^3$).
- $10^6$ converts milligrams per liter times cubic meters to metric tons.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Outgoing suspended sediment load | 8:2.3.1 | Direct in `res_sediment`, limited to the stored sediment (`Min(wbody%sed, ...)`) and skipped for outflow below `1.e-30` m³; see known implementation issues below |

Outgoing load is driven by the [reservoir release](../impoundment-water-routing/reservoirs/outflow/README.md) or [wetland outlet](../impoundment-water-routing/ponds-wetlands/outflow/README.md) volume `ht2%flo` and post-settling concentration `sed_ppm`. `res_sediment` computes `ht2%sed` (setting `0.` when outflow is below `1.e-30` m³), caps it at `wbody%sed`, and subtracts it from storage:

[res_sediment.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L55-L59)

```fortran
        !! compute sediment leaving reservoir - ppm -> t, above and at or below nsed, not more than is stored
        !! (ht2%flo today's outflow can be ~0/denormal -> guard the multiply)
        ht2%sed = 0.
        if (abs(ht2%flo) >= 1.e-30) ht2%sed = Min(wbody%sed, sed_ppm * ht2%flo / 1000000.)
        wbody%sed = Max(0., wbody%sed - ht2%sed)
```

The point in the water balance at which the routine runs differs between reservoirs and field impoundments; see [Sediment Mass Balance](mass-balance.md).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Outgoing sediment mass $M_{\text{out}}$ | `ht2%sed` | Computed in `res_sediment` (metric tons) |
| Post-settling concentration $C_f$ | `sed_ppm` | Settled concentration from [settling](settling.md) (mg/L) |
| Outflow water volume $V_{\text{out}}$ | `ht2%flo` | Reservoir release ([Reservoir Outflow](../impoundment-water-routing/reservoirs/outflow/README.md)) or wetland/paddy discharge ([Wetland Outflow](../impoundment-water-routing/ponds-wetlands/outflow/README.md); $\text{m}^3$) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Particle size classes do not leave with the water:** `ht2%san` through `ht2%grv` are never set, and the storage deductions are commented out ([`res_control.f90#L208-L211`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L208-L211)). Stored size classes only build up until settling clears them ([`res_sediment.f90#L45-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_sediment.f90#L45-L52)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT+ retains SWAT 2009 Eq. 8:2.3.1 (scaling concentration in mg/L by $10^{-6}$ to metric tons per $\text{m}^3$) and adds a denormal outflow guard (`abs(ht2%flo) >= 1.e-30`) and storage cap (`Min(wbody%sed, ...)`).
- SWAT+ recalculates sediment yield for initially dry wetlands and paddies that produce outflow (see [Sediment Mass Balance](mass-balance.md)).

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:2.3, Eq. 8:2.3.1, p. 537. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=566)
