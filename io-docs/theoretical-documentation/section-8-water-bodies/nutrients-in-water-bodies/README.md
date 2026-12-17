# Nutrients In Water Bodies

SWAT+ incorporates a simple empirical model to predict the trophic status of water bodies. For detailed lake water quality studies, external distributed water quality models such as WASP are typically used.

SWAT+ defines four types of water bodies: ponds, wetlands, reservoirs, and depressional/impounded areas. Nutrient processes modeled in reservoirs, ponds, and wetlands share the same water-body nutrient balance, while depressional potholes outside wetland storage do not run separate water-body nutrient settling.

### Source Code Implementation

**Classification: Implemented with modifications (`res_control` and `wetland_control` share the unified `res_nutrient` subroutine using `wbody` and `wbody_prm`, though `wetland_control` passes HRU index `j` instead of object index `icmd` and omits `no2` and `chla` writeback).**

In [res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90), active reservoirs call `res_nutrient(iob)` immediately after `res_sediment` using [nutrients.res](../../../introduction-1/reservoirs/nutrients.res/README.md) parameters:

[res_control.f90#L213-L214](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L213-L214)

```fortran
        !! perform reservoir nutrient balance
        call res_nutrient (iob)
```

In [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90), wetlands and paddies point `wbody` and `wbody_prm` to wetland storage and invoke the same `res_nutrient` routine using [nut](../../../introduction-1/wetlands/wetland.wet/nut.md) in `wetland.wet`, passing HRU index `j` (which `res_nutrient` reads via `ob(iob)%wst` rather than `icmd = ob` object index) and writing back `no3`, `nh3`, `orgn`, `sedp`, and `solp` (omitting `no2` and `chla`):

[wetland_control.f90#L212-L219](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L212-L219)

```fortran
      !! perform reservoir nutrient balance
      call res_nutrient (j)

      wet(j)%no3 = wbody%no3
      wet(j)%nh3 = wbody%nh3
      wet(j)%orgn =wbody%orgn
      wet(j)%sedp = wbody%sedp
      wet(j)%solp = wbody%solp
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Reservoir nutrient call | `call res_nutrient (iob)` | Dispatched in `res_control` |
| Wetland nutrient call | `call res_nutrient (j)` | Dispatched in `wetland_control` (passes HRU index `j`; omits `no2`/`chla` copy) |
| Reservoir nutrient input | `reservoir.res` -> `nutrients.res` | [nutrients.res](../../../introduction-1/reservoirs/nutrients.res/README.md) |
| Wetland nutrient input | `wetland.wet` -> `nutrients.res` | [nut](../../../introduction-1/wetlands/wetland.wet/nut.md) in `wetland.wet` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
