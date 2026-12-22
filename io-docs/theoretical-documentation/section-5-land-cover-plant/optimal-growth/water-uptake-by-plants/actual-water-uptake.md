# Actual Water Uptake

When upper soil layers lack sufficient water to satisfy potential root demand, SWAT+ allows lower soil layers in the root zone to compensate according to the plant uptake compensation factor ($epco$, ranging from $0.01$ to $1.00$):

$$
w'_{\text{up},ly} = w_{\text{up},ly} + w_{\text{demand}}\,epco \qquad \text{5:2.2.6}
$$

where:

- $w'_{\text{up},ly}$ is adjusted potential water uptake in layer $ly$ ($\text{mm H}_{2}\text{O}$).
- $w_{\text{up},ly}$ is uncompensated potential uptake ($\text{mm H}_{2}\text{O}$).
- $w_{\text{demand}}$ is unsatisfied demand from overlying layers ($\text{mm H}_{2}\text{O}$).
- $epco$ is the plant uptake compensation factor (dimensionless).

In SWAT+, layer 2 always uses full compensation ($epco = 1.0$) so thin top soil layers ($10\,\text{mm}$) do not artificially choke transpiration when shallow roots enter layer 2.

Because SWAT+ omits the legacy low-soil-water exponential reduction below $25\%$ available water capacity (see [Impact of Low Soil Water Content](impact-of-low-soil-water-content.md)), actual water extracted from layer $ly$ is limited by the plant-available water in the layer:

$$
w_{\text{actualup},ly} = \min\!\left[w'_{\text{up},ly},\,SW_{ly}\right] \qquad \text{5:2.2.7}
$$

where:

- $w_{\text{actualup},ly}$ is the actual water uptake from layer $ly$ ($\text{mm H}_{2}\text{O}$).
- $w'_{\text{up},ly}$ is adjusted potential water uptake in layer $ly$ ($\text{mm H}_{2}\text{O}$).
- $SW_{ly}$ is the water in layer $ly$ above the wilting point ($\text{mm H}_{2}\text{O}$).

Total daily plant water uptake and actual transpiration equal the sum across all $n$ root-zone layers, which cannot exceed the maximum plant transpiration:

$$
w_{\text{actualup}} = \sum_{ly=1}^{n} w_{\text{actualup},ly} \qquad \text{5:2.2.8}
$$

where:

- $w_{\text{actualup}}$ is total daily plant water uptake ($\text{mm H}_{2}\text{O}$).
- $n$ is the number of layers in the root zone.
- $w_{\text{actualup},ly}$ is the actual water uptake from layer $ly$ ($\text{mm H}_{2}\text{O}$).

$$
E_{t,\text{act}} = w_{\text{actualup}} \qquad \text{5:2.2.9}
$$

where:

- $E_{t,\text{act}}$ is actual daily plant transpiration ($\text{mm H}_{2}\text{O}$).
- $w_{\text{actualup}}$ is total daily plant water uptake ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:2.2.6 Compensated uptake | $w'_{\text{up},ly} = w_{\text{up},ly} + w_{\text{demand}}\,epco$ | **Modified in `pl_waterup`**: layer 2 always uses full compensation |
| 5:2.2.7 Supply-limited uptake | $w_{\text{actualup},ly} = \min\!\left[w'_{\text{up},ly},\,SW_{ly}\right]$ | **Exact match in `pl_waterup`** (`amin1 (wuse, soil(j)%phys(k)%st)`) |
| 5:2.2.8 Total plant uptake | $w_{\text{actualup}} = \sum_{ly=1}^{n} w_{\text{actualup},ly}$ | **Limited in `pl_waterup`**: the sum stops at `epmax(ipl)` |
| 5:2.2.9 Actual transpiration | $E_{t,\text{act}} = w_{\text{actualup}}$ | **Exact match in `pl_waterup`**: `sum_wuse` is added to `ep_day` |

Adjusted demand compensation, soil water capping, and cumulative uptake limit (`epmax(ipl)`) execute in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L128-L150):

```fortran
          !! let second layer compensate - 10 mm layer causes problems when root depth is shallow
          if (k == 2) then
            wuse = sum      !epco is always 1.0 for second layer
          else
            wuse = sum - sump * (1. - pcom(j)%plcur(ipl)%epco)
          end if

          ! adjust for impervious area
          ulu = hru(j)%luse%urb_lu
          !wuse = wuse * urbdb(ulu)%fcimp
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

Notice `soil(j)%phys(k)%st` stores water above wilting point in SWAT+ soil physics, and the commented impervious adjustment (`!wuse = wuse * urbdb(ulu)%fcimp`) at line 137 is inactive. Layer soil water extraction (`Max(1.e-6, st - wuse)`) and total profile soil water recalculation (`soil(j)%sw`) occur in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L209-L218):

```fortran
          soil(j)%phys(k)%st = Max(1.e-6, soil(j)%phys(k)%st - wuse)
          pcom(j)%plcur(ipl)%uptake(k) = wuse

        end do      !! soil layer loop

        !! update total soil water in profile
        soil(j)%sw = 0.
        do k = 1, soil(j)%nly
          soil(j)%sw = soil(j)%sw + soil(j)%phys(k)%st
        end do
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $epco$ | `pcom(j)%plcur(ipl)%epco` | [epco](../../../../introduction-1/hydrology/hydrology.hyd/epco.md) in `hydrology.hyd` |
| $SW_{ly}$ ($\text{mm H}_{2}\text{O}$) | `soil(j)%phys(k)%st` | Available layer soil water above wilting point |
| $w'_{\text{up},ly}$, $w_{\text{actualup},ly}$ ($\text{mm H}_{2}\text{O}$) | `wuse` | Before and after the supply limit in `pl_waterup` |
| $w_{\text{up},ly}$, $w_{\text{demand}}$ ($\text{mm H}_{2}\text{O}$) | `sum`, `sump` | Combined in `sum - sump * (1. - epco)` |
| $w_{\text{actualup}}$, $E_{t,\text{act}}$ ($\text{mm H}_{2}\text{O}$) | `sum_wuse`, `ep_day` | Plant total and HRU total in `pl_waterup` |

### Changes from SWAT 2009

- Forces `wuse = sum` (full compensation, `epco = 1.0`) when `k == 2` so shallow roots past the 10 mm top layer are not overly restricted.
- Enforces `sum_wuse <= epmax(ipl)` across layers, floors post-extraction `phys(k)%st` at `1.e-6` mm, omits impervious-fraction scaling on `wuse`, and removes the $< 0.25\,AWC$ exponential reduction.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:2.2.1 and §5:2.2.3, Eqs. 5:2.2.3 and 5:2.2.7–5:2.2.9 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
