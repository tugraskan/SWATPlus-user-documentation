# Volatilization

Pesticide in the dissolved phase is available for volatilization. The amount of pesticide removed from the water via volatilization is:

$$pst_{\text{vol,wtr}} = v_v \cdot SA \cdot \frac{F_d \cdot pst_{\text{lkwtr}}}{V} \qquad \text{8:4.1.8}$$

where $pst_{\text{vol,wtr}}$ is the amount removed via volatilization ($\text{mg pst}$), $v_v$ is the volatilization mass-transfer coefficient ($\text{m/day}$), $SA$ is the water body surface area ($\text{m}^2$), $F_d$ is the dissolved fraction, $pst_{\text{lkwtr}}$ is the pesticide mass in the water ($\text{mg pst}$), and $V$ is the water volume ($\text{m}^3$).

The volatilization mass-transfer coefficient can be estimated using two-film theory (Whitman, 1923; Lewis and Whitman, 1924; Chapra, 1997):

$$v_v = K_l \cdot \frac{H_e}{H_e + R \cdot T_K \cdot (K_l / K_g)} \qquad \text{8:4.1.9}$$

where $K_l$ and $K_g$ are liquid and gaseous laminar mass-transfer velocities ($\text{m/day}$), $H_e$ is Henry's constant ($\text{atm}\cdot\text{m}^3/\text{mol}$), $R$ is the universal gas constant ($8.206 \cdot 10^{-5}\,\text{atm}\cdot\text{m}^3/(\text{K}\cdot\text{mol})$), and $T_K$ is temperature ($\text{K}$). For stagnant-film or semi-empirical wind estimation (Chapra, 1997):

$$K_l = \frac{D_l}{z_l}, \qquad K_g = \frac{D_g}{z_g} \qquad \text{8:4.1.10}$$

$$K_l = K_{l,\text{O}_2} \cdot \left(\frac{32}{MW}\right)^{0.25} \qquad \text{8:4.1.11}$$

$$K_g = 168 \cdot u_w \cdot \left(\frac{18}{MW}\right)^{0.25} \qquad \text{8:4.1.12}$$

where $D_l, D_g$ are diffusivities ($\text{m}^2/\text{day}$), $z_l, z_g$ are film thicknesses ($\text{m}$), $K_{l,\text{O}_{2}}$ is oxygen transfer velocity ($\text{m/day}$), $MW$ is molecular weight, and $u_w$ is wind speed ($\text{m/s}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` implements Equation 8:4.1.8 using user-supplied `aq_volat / depth` capped at remaining `tpest1`; two-film Equations 8:4.1.9–8:4.1.12 are reference estimation methods not computed in code).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) evaluates `volatpst = pestdb(ipest_db)%aq_volat * fd1 * tpest1 / depth` (noting `SA / V = 1 / depth`), caps loss at remaining `tpest1`, and records `respst_d(jres)%pest(ipst)%volat`:

[res_pest.f90#L89-L97](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L89-L97)

```fortran
        !! determine pesticide lost through volatilization
        volatpst = pestdb(ipest_db)%aq_volat * fd1 * tpest1 / depth
        if (volatpst > tpest1) then
          volatpst = tpest1
          tpest1 = 0.
        else
          tpest1 = tpest1 - volatpst
        end if
        respst_d(jres)%pest(ipst)%volat = volatpst
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $v_v$ (`m/day`) | `pestdb(ipest_db)%aq_volat` | [aq\_volat](../../../../introduction-1/databases/pesticide.pes/aq_volat.md) in `pesticide.pes` |
| Volatilization loss $pst_{\text{vol,wtr}}$ | `min(tpest1, aq_volat * fd1 * tpest1 / depth)` | Divided by mean `depth` (`V / SA`) in `res_pest` |
| Two-film Eqs. 8:4.1.9–12 | Not implemented | Reference equations for selecting `aq_volat` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
- Lewis, W.K., and W.G. Whitman. 1924. Principles of gas absorption. *Ind. Eng. Chem.* 16:1215-1220.
- Whitman, W.G. 1923. The two-film theory of gas adsorption. *Chem. Metallurg. Eng.* 29:146-148.
