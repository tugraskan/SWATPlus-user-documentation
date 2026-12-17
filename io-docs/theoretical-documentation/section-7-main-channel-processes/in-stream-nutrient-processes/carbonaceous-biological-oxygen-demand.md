# Carbonaceous Biological Oxygen Demand

The carbonaceous oxygen demand (CBOD) of the water is the amount of oxygen required to decompose the organic material in the water. CBOD is added to the stream with loadings from surface runoff or point sources. Within the stream, two processes are modeled that impact CBOD levels, both of which serve to reduce the carbonaceous biological oxygen demand as the water moves downstream. The change in CBOD within the stream on a given day is calculated:

$$\Delta \text{cbod} = -(\kappa_1 \cdot \text{cbod} + \kappa_3 \cdot \text{cbod}) \cdot TT \qquad \text{7:3.4.1}$$

where $\Delta \text{cbod}$ is the change in carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$), $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{cbod}$ is the carbonaceous biological oxygen demand concentration ($\text{mg CBOD/L}$), $\kappa_3$ is the settling loss rate of CBOD ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). The calculation of travel time is reviewed in Chapter 7:1.

The user defines the carbonaceous deoxygenation rate at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_1 = \kappa_{1,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.2}$$

where $\kappa_1$ is the CBOD deoxygenation rate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\kappa_{1,20}$ is the CBOD deoxygenation rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

The user defines the settling loss rate of CBOD at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\kappa_3 = \kappa_{3,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.4.3}$$

where $\kappa_3$ is the settling loss rate of CBOD ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\kappa_{3,20}$ is the settling loss rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` computes unused `cbodo`/`cbodoin`, divides `rk3` by `rchdep` when `rchdep > 0.001` m, and `wq_semianalyt` bypasses `ht3%cbod` decay whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) declares the CBOD temperature adjustment factors (`thrk1 = 1.047` and `thrk3 = 1.024`):

[ch_watqual4.f90#L46](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L46)

```fortran
      real :: thrk1 = 1.047
```

[ch_watqual4.f90#L48](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L48)

```fortran
      real :: thrk3 = 1.024
```

In [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90), `cbodo` and `cbodoin` are computed as `min(ht3%cbod, ht3%dox)` but unused, `rk1_m` is evaluated from `wq_k2m`, `rk3_k` is divided by `rchdep` (`rchdep > 0.001`), and `wq_semianalyt` updates `ht3%cbod` (returning `ht3%cbod` unchanged when `tday <= rt_delt`):

[ch_watqual4.f90#L240-L249](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L240-L249)

```fortran
        cbodo = min (ht3%cbod, ht3%dox)
        cbodoin = min (ht3%cbod, ht3%dox)
        rk1_k = -Theta (ch_nut(jnut)%rk1, thrk1,wtmp)
        rk1_m = wq_k2m (tday, rt_delt, rk1_k, ht3%cbod, ht3%cbod)
        !! calculate corresponding m-term
        rk3_k=0.
        if (rchdep > 0.001)  rk3_k = -Theta (ch_nut(jnut)%rk3, thrk3, wtmp) / rchdep
        factm = rk1_m
        factk = rk3_k
        ht3%cbod = wq_semianalyt (tday, rt_delt, factm, factk, ht3%cbod, ht3%cbod)
```

Table 7:3-4 lists SWAT+ channel nutrient parameters (`nutrients.cha`) used in in-stream CBOD calculations (reconciling legacy `.swq` names).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `RK1` ($\kappa_{1,20}$, $1/\text{day}$) | `ch_nut(jnut)%rk1` (`default 1.71`) | [cbn\_bod\_co](../../../introduction-1/channels/nutrients.cha/cbn_bod_co.md) in `nutrients.cha` |
| `RK3` ($\kappa_{3,20}$, $1/\text{day}$) | `ch_nut(jnut)%rk3` (`struct default 2.`) | [cbn\_bod\_stl](../../../introduction-1/channels/nutrients.cha/cbn_bod_stl.md) divided by `rchdep > 0.001` |
| $\text{cbod}$ update | Bypassed when `tday <= rt_delt` | `wq_k2m` returns `0.` and `wq_semianalyt` returns `ht3%cbod` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
