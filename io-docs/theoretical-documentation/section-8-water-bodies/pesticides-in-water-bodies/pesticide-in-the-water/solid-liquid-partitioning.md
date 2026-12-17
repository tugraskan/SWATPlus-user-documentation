# Solid-Liquid Partitioning

Pesticides partition into particulate and dissolved forms as a function of the pesticide's partition coefficient and the water body's suspended solid concentration:

$$F_d = \frac{1}{1 + K_d \cdot conc_{\text{sed}}} \qquad \text{8:4.1.1}$$

$$F_p = \frac{K_d \cdot conc_{\text{sed}}}{1 + K_d \cdot conc_{\text{sed}}} = 1 - F_d \qquad \text{8:4.1.2}$$

where $F_d$ is the fraction of total pesticide in the dissolved phase, $F_p$ is the fraction of total pesticide in the particulate phase, $K_d$ is the pesticide partition coefficient ($\text{m}^3\text{/g}$ or $\text{L/kg}$), and $conc_{\text{sed}}$ is the concentration of suspended solids in the water ($\text{g/m}^3$ or $\text{kg/L}$).

When a measured partition coefficient is unavailable, it can be estimated from the octanol-water partition coefficient $K_{\text{ow}}$ (Chapra, 1997):

$$K_d = 3.085 \cdot 10^{-8} \cdot K_{\text{ow}} \qquad \text{8:4.1.3}$$

and $K_{\text{ow}}$ can be estimated from pesticide solubility (Chapra, 1997):

$$\log(K_{\text{ow}}) = 5.00 - 0.670 \cdot \log(pst'_{\text{sol}}) \qquad \text{8:4.1.4}$$

$$pst'_{\text{sol}} = \frac{pst_{\text{sol}}}{MW} \cdot 10^3 \qquad \text{8:4.1.5}$$

where $pst'_{\text{sol}}$ is pesticide solubility ($\mu\text{mol/L}$), $pst_{\text{sol}}$ is solubility ($\text{mg/L}$), and $MW$ is molecular weight ($\text{g/mol}$).

### Source Code Implementation

**Classification: Implemented with modifications (`res_pest` implements Equations 8:4.1.1–8:4.1.2 directly from database `soil_ads` and sediment organic carbon `carbon`, using sediment-volume-adjusted water volume `res%flo - res%sed / 2.65`, while $K_{\text{ow}}$ Equations 8:4.1.3–8:4.1.5 are omitted).**

[res_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90) computes mean depth, suspended sediment-to-water mass ratio `sedmass_watervol` (deducting particle volume at density `2.65 t/m^3`), `kd = pestdb(ipest_db)%koc * res_sed(jsed)%carbon / 100.`, dissolved fraction `fd1` (capped at `1.`), and particulate fraction `fp1 = 1. - fd1`:

[res_pest.f90#L51-L60](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/res_pest.f90#L51-L60)

```fortran
        !! calculate average depth of reservoir
        depth = res(jres)%flo / (res_wat_d(jres)%area_ha * 10000.)
        !! sor conc/sol conc = Koc * frac_oc = Kd -> (sor mass/mass sed) / (sol mass/mass water) = Kd
        !! -> sor mass/sol mass = Kd * (kg sed)/(L water) --> sol mass/tot mass = 1 / (1 + Kd * (kg sed)/(L water))
        !! water column --> kg sed/L water = t/m3 = t / (m3 - (t * m3/t)) --> sedvol = sed/particle density(2.65)
        sedmass_watervol = (res(jres)%sed) / (res(jres)%flo - (res(jres)%sed / 2.65))
        kd = pestdb(ipest_db)%koc * res_sed(jsed)%carbon / 100.
        fd1 = 1. / (1. + kd * sedmass_watervol)
        fd1 = amin1 (1., fd1)
        fp1 = 1. - fd1
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $K_d$ (`(mg/kg)/(mg/L)`) | `koc * res_sed(jsed)%carbon / 100.` | [soil\_ads](../../../../introduction-1/databases/pesticide.pes/soil_ads.md) (`pesticide.pes`) and [carbon](../../../../introduction-1/reservoirs/sediment.res/carbon.md) (`sediment.res`) |
| $conc_{\text{sed}}$ (`t/m^3`) | `res(jres)%sed / (res(jres)%flo - res(jres)%sed / 2.65)` | Adjusted for solid sediment volume in `res_pest` |
| $F_d$, $F_p$ | `fd1 = amin1(1., 1./(1. + kd*sedmass_watervol))`, `fp1 = 1. - fd1` | Water-column fractions in `res_pest` |
| $K_{\text{ow}}$ Eqs. 8:4.1.3–5 | Not implemented | Derived directly from `koc` and `carbon` |

### Related literature

- Chapra, S.C. 1997. *Surface Water-Quality Modeling*. McGraw-Hill, Boston.
