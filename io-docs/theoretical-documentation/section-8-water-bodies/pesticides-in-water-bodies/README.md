# Pesticides In Water Bodies

SWAT+ incorporates a simple mass balance developed by Chapra (1997) to model the transformation and transport of pesticides in water bodies. The model assumes a well-mixed layer of water overlying a sediment layer. Figure 8:4-1 illustrates the mechanisms affecting the pesticide mass balance in water bodies.

SWAT+ defines four different types of water bodies: ponds, wetlands, reservoirs and depressional/impounded areas. Pesticide processes are modeled only in reservoirs.

![Figure 8:4-1: Pesticide mass balance for well-mixed water body with sediment layer (after Chapra, 1997).](../../../.gitbook/assets/Picture3.png)

### Source Code Implementation

**Classification: Implemented with modifications (`res_control` invokes `res_pest` for all simulated pesticides in `pesticide.pes` when reservoir volume exceeds `1. m^3`, while wetland pesticide transformation in `wetland_control` remains commented out).**

[res_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90) calls `res_pest(jres)` whenever `cs_db%num_pests > 0` and copies `hcs2%pest` to outgoing reservoir constituents:

[res_control.f90#L216-L220](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_control.f90#L216-L220)

```fortran
        !! perform reservoir pesticide transformations
        if (cs_db%num_pests > 0) then
          call res_pest (jres)
          obcs(icmd)%hd(1)%pest = hcs2%pest
        end if
```

In contrast, [wetland_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90) leaves `!call res_pest(ires)` commented out so ponds and wetlands do not simulate Chapra (1997) pesticide fate:

[wetland_control.f90#L246-L247](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/wetland_control.f90#L246-L247)

```fortran
      !! perform reservoir pesticide transformations
      !call res_pest (ires)
```

Inside [res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90), calculations execute when `res(jres)%flo > 1.` m^3, looping over every basin pesticide `ipst = 1, cs_db%num_pests` and loading incoming water mass plus stored water (`tpest1`) and benthic (`tpest2`) mass (`mg pst`):

[res_pest.f90#L40-L50](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L40-L50)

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

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Active water-body call | `call res_pest (jres)` when `cs_db%num_pests > 0` | `res_control` (`wetland_control` call commented out) |
| Active volume threshold | `res(jres)%flo > 1.` m^3 | Gated in `res_pest` |
| Incoming & stored pools | `tpest1` (water + inflow), `tpest2` (benthic) | Loop over `cs_db%num_pests` in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
