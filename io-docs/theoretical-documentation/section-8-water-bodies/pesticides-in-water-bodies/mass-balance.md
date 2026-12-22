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
| 8:4.3.1 Water-column mass balance | $\Delta pst_{\text{lkwtr}} = pst_{\text{in}} - (pst_{\text{sol,o}} + pst_{\text{sorb,o}}) - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}}$ | **Implemented sequentially in `res_pest`** with non-negativity caps, a `1.e-10` cleanup floor, and optional daughter-metabolite additions into `res_water` |
| 8:4.3.2 Benthic sediment mass balance | $\Delta pst_{\text{lksed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \mp pst_{\text{dif}}$ | **Implemented sequentially in `res_pest`** with non-negativity caps, a `1.e-10` cleanup floor, and optional daughter-metabolite additions into `res_benthic` |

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

Within each daily iteration, `res_pest` updates `tpest1` and `tpest2` sequentially in this order: (1) water-column and benthic partitioning (`fd1`, `fp1`, `fd2`, `fp2`), (2) water-column degradation and daughter-metabolite addition, (3) volatilization, (4) settling from `tpest1` into `tpest2`, (5) resuspension from `tpest2` into `tpest1`, (6) diffusion (`difus > 0.` transfers sediment to water), (7) benthic degradation and daughter-metabolite addition, (8) burial from `tpest2`, and (9) dissolved then sorbed outflow from `tpest1`. At the end of the iteration, remaining pools below `1.e-10` are zeroed, final storage is written back to `res_water`, `res_benthic`, and `respst_d`, and total outflow is assigned to `hcs2%pest`:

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

Four implementation details affect overall mass closure and reporting:

- **Initialization, dry-reservoir skip, and unit comments:** [`res_initial.f90#L106-L111`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L106-L111) copies `pest_water_ini` values directly into `res_water` and `res_benthic` without volume/mass scaling. When `res(jres)%flo <= 1.` cubic meters ([`res_pest.f90#L40`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40)), `res_pest` skips the entire loop without zeroing `respst_d(jres)`, leaving prior-day diagnostics in memory while `hcs2%pest` stays `0.` ([`res_control.f90#L41`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L41)). Inline comments in `res_pest` retain `mg pst`, whereas routed constituent hydrographs and `res_pesticide_module` outputs use unscaled `kg`.
- **Daughter-metabolite mass additions:** Equations 8:4.3.1–8:4.3.2 show single-compound flux terms without parent-to-daughter transfers; in `res_pest`, parent decay adds daughter mass directly into `res_water` and `res_benthic`, subject to the cumulative `%metab` re-add, benthic water-`%react`, `soil_fr`, and loop-order defects documented on the water and sediment [degradation](pesticide-in-the-water/degradation.md) pages.
- **Residual truncation:** Floor checks at [`res_pest.f90#L193-L194`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L193-L194) snap remaining `tpest1` and `tpest2` below `1.e-10` to `0.0`.
- **Output aggregation caveats:** By source reading, the reservoir pesticide averaging operator (`respest_ave`) is a no-op and yearly accumulators (`respst_y`, `brespst_y`) are never reset between years, so printed monthly, yearly, and average-annual storage columns report sums rather than daily means.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\Delta pst_{\text{lkwtr}}$ | End-of-day `res_water(jres)%pest(ipst)` minus start-of-day value | Updated from `tpest1` in [`res_pest.f90#L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L48) and [`#L193-L199`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L193-L199) (`kg`) |
| $\Delta pst_{\text{lksed}}$ | End-of-day `res_benthic(jres)%pest(ipst)` minus start-of-day value | Updated from `tpest2` in [`res_pest.f90#L49`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L49) and [`#L194-L200`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L194-L200) (`kg`) |
| $pst_{\text{in}}$ | `respst_d(jres)%pest(ipst)%tot_in = obcs(icmd)%hin(1)%pest(ipst)` | Incoming pesticide load in [`res_pest.f90#L47-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L47-L48) (`kg`) |
| $pst_{\text{sol,o}}$ | `respst_d(jres)%pest(ipst)%sol_out = solpesto` | Dissolved export; see [Outflow](pesticide-in-the-water/outflow.md) |
| $pst_{\text{sorb,o}}$ | `respst_d(jres)%pest(ipst)%sor_out = sorpesto` | Particulate export; see [Outflow](pesticide-in-the-water/outflow.md) (`solpesto + sorpesto` routed via `hcs2%pest`) |
| $pst_{\text{deg,wtr}}$ | `respst_d(jres)%pest(ipst)%react` | Water-column degradation loss; see [Degradation (Water)](pesticide-in-the-water/degradation.md) |
| $pst_{\text{vol,wtr}}$ | `respst_d(jres)%pest(ipst)%volat = volatpst` | Volatilization loss; see [Volatilization](pesticide-in-the-water/volatilization.md) |
| $pst_{\text{stl,wtr}}$ | `respst_d(jres)%pest(ipst)%settle = setlpst` | Settling transfer from water to sediment; see [Settling](pesticide-in-the-water/settling.md) |
| $pst_{\text{rsp,wtr}}$ | `respst_d(jres)%pest(ipst)%resus = resuspst` | Resuspension transfer from sediment to water; see [Resuspension](pesticide-in-the-sediment/resuspension.md) |
| $pst_{\text{dif}}$ | `respst_d(jres)%pest(ipst)%difus = difus` | Diffusive transfer (`> 0.` sediment to water); see [Diffusion](pesticide-in-the-sediment/diffusion.md) |
| $pst_{\text{deg,sed}}$ | `respst_d(jres)%pest(ipst)%react_bot` | Benthic degradation loss; see [Degradation (Sediment)](pesticide-in-the-sediment/degradation.md) |
| $pst_{\text{bur}}$ | `respst_d(jres)%pest(ipst)%bury = bury` | Deep-sediment burial loss; see [Burial](pesticide-in-the-sediment/burial.md) |

### Changes from SWAT 2009

SWAT 2009 (§8:4.3, Eqs. 8:4.3.1–8:4.3.2) wrote the water and sediment balances in `mg pst` from simultaneous daily fluxes (with a sign typo writing $+pst_{\text{deg,sed}}$ instead of $-pst_{\text{deg,sed}}$ in Eq. 8:4.3.2). SWAT+ tracks mass in unscaled `kg` (though inline comments retain `mg pst`), evaluates all processes sequentially on `tpest1` and `tpest2` with non-negativity caps, subtracts benthic degradation correctly, adds parent-to-daughter metabolite transfers inside the loop, zeroes residual pools below `1.e-10`, skips `res_pest` when stored volume is `<= 1.` cubic meter, and applies the opposite sign convention (`difus > 0.` sediment to water) across the two compartments.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §8:4.3, Eqs. 8:4.3.1–8:4.3.2. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=588)
- Chapra, S. C. (1997). *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
