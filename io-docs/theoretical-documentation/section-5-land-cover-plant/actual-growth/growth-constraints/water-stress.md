# Water Stress

Water stress ranges from $0.0$ under optimal soil water conditions to $1.0$ when actual plant water uptake falls completely below maximum transpiration demand. Daily water deficit stress compares actual plant transpiration to potential maximum plant transpiration:

$$wstrs = 1 - \frac{E_{t,\text{act}}}{E_t} = 1 - \frac{w_{\text{actualup}}}{E_t} \qquad \text{5:3.1.1}$$

where $wstrs$ is daily water stress ($0\text{--}1$), $E_t$ is maximum plant transpiration on a given day ($\text{mm H}_{2}\text{O}$), $E_{t,\text{act}}$ is actual daily plant transpiration ($\text{mm H}_{2}\text{O}$), and $w_{\text{actualup}}$ is total daily plant water uptake ($\text{mm H}_{2}\text{O}$). Maximum transpiration is covered in Chapter 2:2, and plant water uptake in Chapter 5:2.

SWAT+ also evaluates two additional soil-water-related constraints in the same routine: an aeration stress factor when total profile soil water exceeds field capacity ($SW > FC$), reducing growth satisfaction nonlinearly above the crop's critical saturation fraction, and an optional root-zone salinity stress factor when salt modeling is enabled.

### Source Code Implementation

**Classification: Extended implementation (`pl_waterup` stores water satisfaction `strsw = 1 - wstrs`, adds waterlogging `strsa`, and adds optional salinity `strss`).**

Excess-moisture aeration stress (`strsa`) is evaluated whenever profile water exceeds field capacity (`soil(j)%sumfc`) in [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L82-L90):

```fortran
      if (soil(j)%sw > soil(j)%sumfc) then
        satco = (soil(j)%sw - soil(j)%sumfc) / (soil(j)%sumul - soil(j)%sumfc)
        scparm = 100. * (satco - pldb(idp)%aeration) / (1.0001 - pldb(idp)%aeration)
        if (scparm > 0.) then
          pcom(j)%plstr(ipl)%strsa = 1. - (scparm / (scparm + Exp(2.9014 - .03867 * scparm)))
        else
          pcom(j)%plstr(ipl)%strsa = 1.
        end if
      end if
```

Following root-zone water extraction (`sum_wuse`), [`pl_waterup.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_waterup.f90#L221-L231) records salinity satisfaction `strss` (from `reduc_salt_min`, owned in [Impact of Low Soil Water Content](../../optimal-growth/water-uptake-by-plants/impact-of-low-soil-water-content.md)) and water satisfaction `strsw = sum_wuse / epmax(ipl)` (equal to $1 - wstrs$; defaulted to `1.` at lines 93–94 when `epmax(ipl) <= 1.e-6`):

```fortran
        pcom(j)%plstr(ipl)%strss = 1
        if(salt_tol_sim.eq.1) then
          if(cs_db%num_salts.gt.0) then
            pcom(j)%plstr(ipl)%strss = reduc_salt_min
          endif
        endif

        !new epco adjustment requires epmax adjustment of water stress is too high
        pcom(j)%plstr(ipl)%strsw = sum_wuse / epmax(ipl)

        ep_day = ep_day + sum_wuse
```

Table: SWAT+ water, aeration, and salinity stress variables in `pl_waterup`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $1 - wstrs$ | `pcom(j)%plstr(ipl)%strsw` | `sum_wuse / epmax(ipl)` (`1.` when `epmax <= 1.e-6`) in `pl_waterup` |
| Crop aeration threshold | `pldb(idp)%aeration` | Critical soil saturation fraction in [plants.plt](../../../../introduction-1/databases/plants.plt/README.md) |
| Aeration & salinity satisfaction | `strsa`, `strss` | Profile excess moisture (`sw > sumfc`) and `reduc_salt_min` in `pl_waterup` |

### Related literature

Transpiration-based water deficit stress ($wstrs$, Equation 5:3.1.1) follows Neitsch et al. (2011).

### Changes from SWAT 2009

SWAT+ stores water stress as satisfaction `strsw = 1 - wstrs` in `pl_waterup` and adds waterlogging aeration stress (`strsa`) plus optional salt-tolerance stress (`strss`).
