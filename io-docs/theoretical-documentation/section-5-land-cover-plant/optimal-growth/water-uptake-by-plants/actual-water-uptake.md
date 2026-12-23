# Actual Water Uptake

When upper soil layers lack sufficient water to satisfy potential root demand, SWAT+ allows lower soil layers in the root zone to compensate according to the plant uptake compensation factor ($epco$, ranging from $0.01$ to $1.00$):

$$w'_{\text{up},ly} = w_{\text{up},ly} + w_{\text{demand}}\,epco \qquad \text{5:2.2.3}$$

where $w'_{\text{up},ly}$ is adjusted potential water uptake in layer $ly$ ($\text{mm H}_{2}\text{O}$), $w_{\text{up},ly}$ is uncompensated potential uptake ($\text{mm H}_{2}\text{O}$), and $w_{\text{demand}}$ is unsatisfied demand from overlying layers ($\text{mm H}_{2}\text{O}$). In SWAT+, layer 2 always uses full compensation ($epco = 1.0$) so thin top soil layers ($10\,\text{mm}$) do not artificially choke transpiration when shallow roots enter layer 2.

Because SWAT+ omits the legacy low-soil-water exponential reduction below $25\%$ available water capacity (see [Impact of Low Soil Water Content](impact-of-low-soil-water-content.md)), actual water extracted from layer $ly$ is bounded directly by current layer plant-available soil water above wilting point storage:

$$w_{\text{actualup},ly} = \min\!\left[w'_{\text{up},ly},\,SW_{ly}\right] \qquad \text{5:2.2.7}$$

Total daily plant water uptake and actual transpiration equal the sum across all $n$ root-zone layers, capped at $E_t$:

$$w_{\text{actualup}} = \sum_{ly=1}^{n} w_{\text{actualup},ly} \qquad \text{5:2.2.8}$$

$$E_{t,\text{act}} = w_{\text{actualup}} \qquad \text{5:2.2.9}$$

where $w_{\text{actualup}}$ is total daily plant water uptake ($\text{mm H}_{2}\text{O}$) and $E_{t,\text{act}}$ is actual daily plant transpiration ($\text{mm H}_{2}\text{O}$).

### Source Code Implementation

**Classification: Modified implementation (`pl_waterup` forces layer-2 compensation, omits impervious urban multiplier, caps by `phys(k)%st`).**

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

Table 5:2-2: SWAT+ input variables that pertain to plant water uptake.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $epco$ | `pcom(j)%plcur(ipl)%epco` | [epco](../../../../introduction-1/hydrology/hydrology.hyd/epco.md) in `hydrology.hyd` |
| $SW_{ly}$ ($\text{mm H}_{2}\text{O}$) | `soil(j)%phys(k)%st` | Available layer soil water above wilting point |
| $w_{\text{actualup},ly}$, $E_{t,\text{act}}$ ($\text{mm}$) | `wuse`, `sum_wuse` -> `ep_day` | Extracted and summed across layers in `pl_waterup` |

### Related literature

Plant uptake compensation and layer water extraction follow Neitsch et al. (2011).

### Changes from SWAT 2009

- Forces `wuse = sum` (full compensation, `epco = 1.0`) when `k == 2` so shallow roots past the 10 mm top layer are not overly restricted.
- Enforces `sum_wuse <= epmax(ipl)` across layers, floors post-extraction `phys(k)%st` at `1.e-6` mm, omits impervious-fraction scaling on `wuse`, and removes the $< 0.25\,AWC$ exponential reduction.
