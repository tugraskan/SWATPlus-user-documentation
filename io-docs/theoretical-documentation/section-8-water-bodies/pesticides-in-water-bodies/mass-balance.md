# Mass Balance

The processes modeled in the water and sediment compartments combine into mass balance equations for the well-mixed water body and the well-mixed sediment layer:

$$\Delta pst_{\text{lkwtr}} = pst_{\text{in}} - (pst_{\text{sol,o}} + pst_{\text{sorb,o}}) - pst_{\text{deg,wtr}} - pst_{\text{vol,wtr}} - pst_{\text{stl,wtr}} + pst_{\text{rsp,wtr}} \pm pst_{\text{dif}} \qquad \text{8:4.3.1}$$

$$\Delta pst_{\text{lksed}} = -pst_{\text{deg,sed}} + pst_{\text{stl,wtr}} - pst_{\text{rsp,wtr}} - pst_{\text{bur}} \pm pst_{\text{dif}} \qquad \text{8:4.3.2}$$

where $\Delta pst_{\text{lkwtr}}$ is the change in pesticide mass in the water layer ($\text{mg pst}$), $\Delta pst_{\text{lksed}}$ is the change in pesticide mass in the sediment layer ($\text{mg pst}$), $pst_{\text{in}}$ is incoming pesticide mass ($\text{mg pst}$), $pst_{\text{sol,o}}$ and $pst_{\text{sorb,o}}$ are dissolved and particulate outflow ($\text{mg pst}$), $pst_{\text{deg,wtr}}$ and $pst_{\text{deg,sed}}$ are water and sediment degradation losses ($\text{mg pst}$), $pst_{\text{vol,wtr}}$ is volatilization loss ($\text{mg pst}$), $pst_{\text{stl,wtr}}$ is settling to sediment ($\text{mg pst}$), $pst_{\text{rsp,wtr}}$ is resuspension from sediment ($\text{mg pst}$), $pst_{\text{dif}}$ is diffusive transfer ($\text{mg pst}$), and $pst_{\text{bur}}$ is burial loss ($\text{mg pst}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` updates `tpest1` and `tpest2` sequentially across each flux with non-negativity caps, floors values below `1.e-10` to `0.`, and assigns outgoing `hcs2%pest`).**

At the end of each pesticide iteration, [res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) snaps remaining `tpest1` and `tpest2` below `1.e-10` to `0.`, writes final water and benthic storage back to `res_water`, `res_benthic`, and daily balance output `respst_d`, and exports total outflow `hcs2%pest(ipst) = solpesto + sorpesto`:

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

Note that when `res(jres)%flo <= 1.` m^3, `res_pest` skips the entire loop without zeroing `respst_d(jres)`, leaving prior-day balance diagnostics in memory.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Minimum residual pool | `1.e-10` | Floored to `0.0` in `res_pest` |
| End-of-day water & benthic mass | `res_water(jres)%pest`, `res_benthic(jres)%pest` | Saved from `tpest1`, `tpest2` and copied to `respst_d` |
| Total outflow mass | `hcs2%pest(ipst) = solpesto + sorpesto` | Exported to downstream routing in `res_control` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
