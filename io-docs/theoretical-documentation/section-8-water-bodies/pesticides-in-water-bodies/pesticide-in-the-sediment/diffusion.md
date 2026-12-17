# Diffusion

Pesticide in the dissolved phase is available for diffusive exchange between the water and sediment layers, moving from higher dissolved concentration to lower dissolved concentration:

$$pst_{\text{dif}} = \left| v_d \cdot SA \cdot \left( \frac{F_{d,\text{sed}} \cdot pst_{\text{lksed}}}{V_{\text{tot}}} - \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \right) \right| \qquad \text{8:4.2.12}$$

where $pst_{\text{dif}}$ is the pesticide transferred by diffusion ($\text{mg pst}$), $v_d$ is the diffusive mixing velocity ($\text{m/day}$), $SA$ is water body surface area ($\text{m}^2$), $F_{d,\text{sed}}$ and $F_d$ are dissolved fractions in sediment and water, $pst_{\text{lksed}}$ and $pst_{\text{lkwtr}}$ are sediment and water pesticide masses ($\text{mg pst}$), $V_{\text{tot}}$ is active sediment volume ($\text{m}^3$), and $V$ is water volume ($\text{m}^3$).

The diffusive mixing velocity $v_d$ can be estimated from sediment porosity and molecular weight (Chapra, 1997):

$$v_d = \frac{69.35}{365} \cdot \phi \cdot MW^{-2/3} \qquad \text{8:4.2.13}$$

where $\phi$ is sediment porosity and $MW$ is molecular weight ($\text{g/mol}$).

### Source Code Implementation

**Classification: Significantly modified (Equation 8:4.2.12 is implemented directly in `res_pest`, but `res_initial` computes `aq_mix = mol_wt * (1. - res_sed(ires)%bd / 2.65)`, omitting both the `69.35 / 365` factor and `-2/3` exponent on `mol_wt` and indexing `res_sed` by reservoir position `ires`).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) evaluates signed bidirectional diffusion (`difus > 0.` transfers from sediment to water; `difus < 0.` transfers from water to sediment), caps transfer at the donor compartment mass, and records `respst_d(jres)%pest(ipst)%difus`:

[res_pest.f90#L123-L143](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L123-L143)

```fortran
        !! determine pesticide diffusing from sediment to water
        difus = res_ob(jres)%aq_mix(ipst) *                                 &
              (fd2 * tpest2 / pestdb(ipest_db)%ben_act_dep - fd1 * tpest1 / depth)
        if (difus > 0.) then
          if (difus > tpest2) then
            difus = tpest2
            tpest2 = 0.
          else
            tpest2 = tpest2 - Abs(difus)
          end if
          tpest1 = tpest1 + Abs(difus)
        else
          if (Abs(difus) > tpest1) then
            difus = -tpest1
            tpest1 = 0.
          else
            tpest1 = tpest1 - Abs(difus)
          end if
          tpest2 = tpest2 + Abs(difus)
        end if
        respst_d(jres)%pest(ipst)%difus = difus
```

During reservoir initialization, [res_initial.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90) populates initial water/benthic storages and assigns `res_ob(ires)%aq_mix(ipest)`:

[res_initial.f90#L106-L114](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_initial.f90#L106-L114)

```fortran
          !! initialize pesticides in reservoir water and benthic from input data
          init = res_init(i)%pest
          do ipest = 1, cs_db%num_pests
            ipest_db = cs_db%pest_num(ipest)
            res_water(ires)%pest(ipest) = pest_water_ini(init)%water(ipest)
            res_benthic(ires)%pest(ipest) = pest_water_ini(init)%benthic(ipest)
            !! calculate mixing velocity using molecular weight and porosity
            res_ob(ires)%aq_mix(ipest) = pestdb(ipest_db)%mol_wt * (1. - res_sed(ires)%bd / 2.65)
          end do
```

By source reading, `res_initial` differs from Equation 8:4.2.13 in three ways: it sets `res_ob(ires)%aq_mix(ipest) = mol_wt * porosity` (causing mixing velocity to rise linearly with molecular weight instead of scaling as $MW^{-2/3}$), omits `69.35 / 365`, and indexes `res_sed(ires)` directly by reservoir object number `ires` rather than `res_dat(idat)%sed`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Diffusive mixing velocity $v_d$ (`m/day`) | `mol_wt * (1. - res_sed(ires)%bd / 2.65)` | [mol\_wt](../../../../introduction-1/databases/pesticide.pes/mol_wt.md), [bd](../../../../introduction-1/reservoirs/sediment.res/bd.md) in `res_initial` (omits `** (-2/3)` and `69.35/365`) |
| Active sediment depth $D_{\text{sed}}$ (`m`) | `pestdb(ipest_db)%ben_act_dep` | [ben\_act\_dep](../../../../introduction-1/databases/pesticide.pes/ben_act_dep.md) in `pesticide.pes` |
| Diffusive flux $pst_{\text{dif}}$ (`mg pst`) | `difus` (capped at donor pool) | Signed gradient exchange in `res_pest` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
