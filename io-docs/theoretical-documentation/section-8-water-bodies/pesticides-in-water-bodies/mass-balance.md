# Mass Balance

The processes modeled in the water and sediment compartments combine into daily mass balance equations for the well-mixed water body and the well-mixed active benthic sediment layer. In the water column:

$$\Delta pst_{\text{lkwtr}} = pst_{\text{in}} - (pst_{\text{sol,o}} + pst_{\text{sorb,o}}) - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}} \qquad \text{8:4.3.1}$$

where:

- $\Delta pst_{\text{lkwtr}}$ is the change in pesticide mass in the water layer ($\text{kg}$),
- $pst_{\text{in}}$ is the pesticide added to the water body via inflow ($\text{kg}$),
- $pst_{\text{sol,o}}$ is the dissolved pesticide removed via outflow ($\text{kg}$),
- $pst_{\text{sorb,o}}$ is the particulate pesticide removed via outflow ($\text{kg}$),
- $pst_{\text{deg,wtr}}$ is the pesticide removed from the water via degradation ($\text{kg}$),
- $pst_{\text{vol,wtr}}$ is the pesticide removed from the water via volatilization ($\text{kg}$),
- $pst_{\text{stl,wtr}}$ is the pesticide removed from the water due to settling ($\text{kg}$),
- $pst_{\text{rsp,wtr}}$ is the pesticide added to the water via resuspension ($\text{kg}$), and
- $pst_{\text{dif}}$ is the pesticide transferred between the water and sediment by diffusion ($\text{kg}$, positive into the water column and negative into the sediment layer when diffusion moves downward).

In the active benthic sediment layer:

$$\Delta pst_{\text{lksed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \mp pst_{\text{dif}} \qquad \text{8:4.3.2}$$

where:

- $\Delta pst_{\text{lksed}}$ is the change in pesticide mass in the benthic sediment layer ($\text{kg}$),
- $pst_{\text{deg,sed}}$ is the pesticide removed from the sediment via degradation ($\text{kg}$),
- $pst_{\text{stl,wtr}}$ is the pesticide added to the sediment via settling from the water column ($\text{kg}$),
- $pst_{\text{rsp,wtr}}$ is the pesticide removed from the sediment via resuspension ($\text{kg}$),
- $pst_{\text{bur}}$ is the pesticide removed from the active sediment layer via burial ($\text{kg}$), and
- $pst_{\text{dif}}$ is the diffusive pesticide transfer across the sediment-water interface ($\text{kg}$, opposite in sign to Equation 8:4.3.1 so mass is conserved between compartments).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Water-column mass balance | 8:4.3.1 | Applied one process at a time in `res_pest`; see known implementation issues below |
| Benthic sediment mass balance | 8:4.3.2 | Applied one process at a time in `res_pest` |

When stored reservoir volume exceeds 1 cubic meter, [`res_pest.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) loops over every simulated pesticide, records incoming load, and initializes the working water (`tpest1`) and benthic (`tpest2`) pools:

[res_pest.f90#L40-L49](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40-L49)

```fortran
      if (res(jres)%flo > 1.) then

      do ipst = 1, cs_db%num_pests
        icmd = res_ob(jres)%ob
        idb = ob(icmd)%props
        ipest_db = cs_db%pest_num(ipst)
        jsed = res_dat(idb)%sed
        respst_d(jres)%pest(ipst)%tot_in = obcs(icmd)%hin(1)%pest(ipst)
        tpest1 = obcs(icmd)%hin(1)%pest(ipst) + res_water(jres)%pest(ipst)
        tpest2 = res_benthic(jres)%pest(ipst)
```

Within each day, `res_pest` updates the water pool `tpest1` and the benthic pool `tpest2` in this order: partitioning, water decay, volatilization, settling, resuspension, diffusion, benthic decay, burial and outflow. Decay also adds breakdown products to storage; see the [water](pesticide-in-the-water/degradation.md) and [sediment](pesticide-in-the-sediment/degradation.md) degradation pages. Pools below `1.e-10` are then set to zero, storage is saved, and the outflow load is assigned to `hcs2%pest`:

[res_pest.f90#L192-L206](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L192-L206)

```fortran
        !! update concentration of pesticide in lake water and sediment
        if (tpest1 < 1.e-10) tpest1 = 0.0
        if (tpest2 < 1.e-10) tpest2 = 0.0
        res_water(jres)%pest(ipst) = tpest1
        res_benthic(jres)%pest(ipst) = tpest2

        !! set pesticide stored in water and benthic at end of day for output
        respst_d(jres)%pest(ipst)%water = tpest1
        respst_d(jres)%pest(ipst)%benthic = tpest2

        !! set outgoing pesticide for routing
        hcs2%pest(ipst) = solpesto + sorpesto

      end do    ! ipst = 1, cs_db%num_pests
      end if    ! res(jres)%flo > 1.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta pst_{\text{lkwtr}}$ | Change in `res_water(jres)%pest(ipst)` | Calculated in `res_pest` (`kg`) |
| $\Delta pst_{\text{lksed}}$ | Change in `res_benthic(jres)%pest(ipst)` | Calculated in `res_pest` (`kg`) |
| $pst_{\text{in}}$ | `tot_in` | Incoming routed load |
| $pst_{\text{sol,o}}$ | `sol_out` | [Outflow](pesticide-in-the-water/outflow.md) |
| $pst_{\text{sorb,o}}$ | `sor_out` | [Outflow](pesticide-in-the-water/outflow.md) |
| $pst_{\text{deg,wtr}}$ | `react` | [Degradation in water](pesticide-in-the-water/degradation.md) |
| $pst_{\text{vol,wtr}}$ | `volat` | [Volatilization](pesticide-in-the-water/volatilization.md) |
| $pst_{\text{stl,wtr}}$ | `settle` | [Settling](pesticide-in-the-water/settling.md) |
| $pst_{\text{rsp,wtr}}$ | `resus` | [Resuspension](pesticide-in-the-sediment/resuspension.md) |
| $pst_{\text{dif}}$ | `difus` (positive from sediment to water) | [Diffusion](pesticide-in-the-sediment/diffusion.md) |
| $pst_{\text{deg,sed}}$ | `react_bot` | [Degradation in sediment](pesticide-in-the-sediment/degradation.md) |
| $pst_{\text{bur}}$ | `bury` | [Burial](pesticide-in-the-sediment/burial.md) |

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (3)</summary>

* **Incoming pesticide is lost when the reservoir is nearly empty:** when stored volume is `1.` cubic meter or less, `res_pest` is skipped. The day's incoming pesticide is not added to storage, and the outflow load stays zero ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40), [`res_control.f90#L41`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L41), [`res_control.f90#L217-L220`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L217-L220)) (from source reading).
* **Initial values are used as total mass:** the [water](../../../introduction-1/initialization/pest_water.ini/water.md) and [benthic](../../../introduction-1/initialization/pest_water.ini/benthic.md) values in `pest_water.ini` are copied into reservoir storage as kilograms, with no conversion by water or sediment volume ([`res_initial.f90#L110-L111`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L110-L111)). Channels treat the same values as concentrations (from source reading).
* **Printed storage and long-term totals are sums:** monthly and yearly averaging does nothing, so stored amounts print as sums of daily values. The yearly totals are never reset, so yearly and average-annual results keep growing ([`res_pesticide_module.f90#L118-L136`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_module.f90#L118-L136), [`res_pesticide_output.f90#L64-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pesticide_output.f90#L64-L84)) (from source reading).

</details>

### Changes from SWAT 2009

- SWAT 2009 (§8:4.3, Eq. 8:4.3.2) prints the sediment degradation term with a positive sign; it is a loss and is shown here as negative.
- Pesticide mass is carried in kilograms, the processes are applied one after another, each limited to the available pesticide, and breakdown products are added to storage.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.3, Eqs. 8:4.3.1–8:4.3.2, pp. 559–560. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=588)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
