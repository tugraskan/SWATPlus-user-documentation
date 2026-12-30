# Actual Water Uptake

If upper layers in the soil profile do not contain enough water to meet the potential water uptake, lower layers are allowed to compensate. The adjusted potential water uptake is:

$$w'_{\text{up},ly} = w_{\text{up},ly} + w_{\text{demand}}\,epco \qquad \text{5:2.2.3}$$

where:

- $w'_{\text{up},ly}$ is the adjusted potential water uptake for layer $ly$ (mm H₂O)
- $w_{\text{up},ly}$ is the [potential water uptake](README.md) for layer $ly$ (mm H₂O)
- $w_{\text{demand}}$ is the water uptake demand not met by overlying soil layers (mm H₂O)
- $epco$ is the plant uptake compensation factor, from 0.01 to 1.00

Once the potential water uptake has been adjusted for compensation, the actual amount of water uptake from the soil layer is calculated:

$$w_{\text{actualup},ly} = \min\!\left[w'_{\text{up},ly},\,\left(SW_{ly} - WP_{ly}\right)\right] \qquad \text{5:2.2.4}$$

where:

- $w_{\text{actualup},ly}$ is the actual water uptake for layer $ly$ (mm H₂O)
- $w'_{\text{up},ly}$ is the adjusted potential water uptake for layer $ly$ (mm H₂O)
- $SW_{ly}$ is the amount of water in the soil layer on a given day (mm H₂O)
- $WP_{ly}$ is the water content of layer $ly$ at wilting point (mm H₂O)

The total water uptake for the day is calculated:

$$w_{\text{actualup}} = \sum_{ly=1}^{n} w_{\text{actualup},ly} \qquad \text{5:2.2.5}$$

where:

- $w_{\text{actualup}}$ is the total plant water uptake for the day (mm H₂O)
- $w_{\text{actualup},ly}$ is the actual water uptake for layer $ly$ (mm H₂O)
- $n$ is the number of layers in the soil profile

The total plant water uptake for the day calculated with equation 5:2.2.5 is also the actual amount of transpiration that occurs on the day, and it is never more than the maximum plant transpiration:

$$E_{t,\text{act}} = w_{\text{actualup}} \qquad \text{5:2.2.6}$$

where:

- $E_{t,\text{act}}$ is the actual amount of transpiration on a given day (mm H₂O)
- $w_{\text{actualup}}$ is the total plant water uptake for the day (mm H₂O)

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Compensation | 5:2.2.3 | Implemented differently: the potential uptake of all overlying layers is used in place of the unmet demand; see known implementation issues below |
| Layer uptake | 5:2.2.4 | Implemented |
| Total uptake | 5:2.2.5 | Implemented, limited to the plant's potential transpiration |
| Transpiration | 5:2.2.6 | Implemented |

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $w'_{\text{up},ly}$, $w_{\text{actualup},ly}$ | `wuse` | Calculated for each layer in `pl_waterup` |
| $w_{\text{up},ly}$ | `sum - sump` | [Potential uptake](README.md) |
| $w_{\text{demand}}$ | `sump` in place of the unmet demand | See below |
| $epco$ | `pcom(j)%plcur(ipl)%epco` | [epco](../../../../introduction-1/hydrology/hydrology.hyd/epco.md) |
| $SW_{ly} - WP_{ly}$ | `soil(j)%phys(k)%st` | Layer water held above wilting point |
| $w_{\text{actualup}}$, $E_{t,\text{act}}$ | `sum_wuse`, added to `ep_day` | Summed over layers, then over plants |
| $n$ | layers down to the root depth | Deeper layers supply nothing |

**Compensation.** The code adds `epco` times the potential uptake of all overlying layers, whether or not they met it, and always gives the second layer the full amount. [pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L129-L133):

```fortran
          if (k == 2) then
            wuse = sum      !epco is always 1.0 for second layer
          else
            wuse = sum - sump * (1. - pcom(j)%plcur(ipl)%epco)
          end if
```

**Limits.** Each layer is limited to its water above wilting point, and the running total to the plant's potential transpiration. [pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L138-L150):

```fortran
          wuse = amin1 (wuse, soil(j)%phys(k)%st)

          sum_wuse = sum_wuse + wuse
          if (sum_wuse > epmax(ipl)) then
            wuse = epmax(ipl) - sum_wusep
            sum_wuse = epmax(ipl)
          end if
          sump = sum
          sum_wusep = sum_wuse

          if (soil(j)%phys(k)%st < wuse) then
            wuse = soil(j)%phys(k)%st
          end if
```

**Removal and total.** The water taken is removed from the layer, and each plant's total is added to the day's transpiration. [pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L209-L210):

```fortran
          soil(j)%phys(k)%st = Max(1.e-6, soil(j)%phys(k)%st - wuse)
          pcom(j)%plcur(ipl)%uptake(k) = wuse
```

[pl_waterup.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L231):

```fortran
        ep_day = ep_day + sum_wuse
```

Plants in a community take water one after another from the same layers, in the order they are listed.

<details>
<summary>Known implementation issues in the reviewed SWAT+ build (1)</summary>

* **Compensation moves uptake upward without a shortage:** Because the potential uptake of the overlying layers is added whether or not it was met ([`pl_waterup.f90#L129-L133`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L129-L133)), water is drawn from higher in the profile than equation 5:2.2.1 gives, even when no layer is short. For example, take a well-watered soil with layers ending at 10, 300, 600, and 1500 mm, a root depth of 1500 mm, and 5 mm of potential transpiration. The second layer supplies 4.32 mm instead of its 4.00 mm share, and the deepest layer supplies nothing (from source reading).

</details>

### Changes from SWAT 2009

- The second soil layer always receives full compensation.
- There is no separate reduction for [dry soil](impact-of-low-soil-water-content.md) before the layer limit is applied.

| SWAT 2009 variable (file) | SWAT+ |
| --- | --- |
| EPCO (.bsn, .hru) | [epco](../../../../introduction-1/hydrology/hydrology.hyd/epco.md) in hydrology.hyd |

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, Sections 5:2.2.1–5:2.2.2, Equations 5:2.2.3 and 5:2.2.7–5:2.2.9, pp. 327–329. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=353)
