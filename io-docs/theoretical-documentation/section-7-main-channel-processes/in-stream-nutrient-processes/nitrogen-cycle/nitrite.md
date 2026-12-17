# Nitrite

The amount of nitrite ($\text{NO}_{2}^-$) in the stream will be increased by the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$ and decreased by the conversion of $\text{NO}_{2}^-$ to $\text{NO}_{3}^-$. The conversion of $\text{NO}_{2}^-$ to $\text{NO}_{3}^-$ occurs more rapidly than the conversion of $\text{NH}_{4}^+$ to $\text{NO}_{2}^-$, so the amount of nitrite present in the stream is usually very small. The change in nitrite for a given day is:

$$\Delta \text{NO2}_{\text{str}} = \left( \beta_{N,1} \cdot \text{NH4}_{\text{str}} - \beta_{N,2} \cdot \text{NO2}_{\text{str}} \right) \cdot TT \qquad \text{7:3.2.8}$$

where $\Delta \text{NO2}_{\text{str}}$ is the change in nitrite concentration ($\text{mg N/L}$), $\beta_{N,1}$ is the rate constant for biological oxidation of ammonia nitrogen ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{NH4}_{\text{str}}$ is the ammonium concentration at the beginning of the day ($\text{mg N/L}$), $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{NO2}_{\text{str}}$ is the nitrite concentration at the beginning of the day ($\text{mg N/L}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equation 7:3.2.5 computes $\beta_{N,1}$ and Chapter 7:1 reviews travel time.

The rate constant for biological oxidation of nitrite to nitrate varies as a function of in-stream oxygen concentration and temperature:

$$\beta_{N,2} = \beta_{N,2,20} \cdot (1 - \exp[-0.6 \cdot Ox_{\text{str}}]) \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.2.9}$$

where $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\beta_{N,2,20}$ is the rate constant at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $Ox_{\text{str}}$ is the dissolved oxygen concentration in the stream ($\text{mg O}_{2}\text{/L}$), and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$). The factor $(1 - \exp[-0.6 \cdot Ox_{\text{str}}])$ inhibits nitrification at low dissolved oxygen concentrations.

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` omits `cordo` from `bc2_k`, passes `factk` (`-rk2_k`) rather than `-bc1_k` into `bc1_m`, and `wq_k2m`/`wq_semianalyt` bypass nitrite transformations whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates `bc2_k` without the low-oxygen inhibition factor `cordo` and computes `bc1_m` using the preceding `factk = -rk2_k` instead of `-bc1_k`:

[ch_watqual4.f90#L275-L277](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L275-L277)

```fortran
        bc2_k = -Theta (ch_nut(jnut)%bc2, thbc2, wtmp)
        bc1_m = wq_k2m (tday, rt_delt, factk, ht3%nh3, ammoin)
        bc2_m = wq_k2m (tday, rt_delt, bc2_k, ht3%no2, ht3%no2)
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) then sets `factm = -bc1_m + bc2_m` and updates `ht3%no2` with `wq_semianalyt` (`prock = 0.`), which returns `ht3%no2` unchanged whenever `tday <= rt_delt`:

[ch_watqual4.f90#L291-L293](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L291-L293)

```fortran
        factm = -bc1_m + bc2_m
        ht3%no2 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%no2, ht3%no2)
        if (ht3%no2 < 1.e-6) ht3%no2 = 0.
```

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\beta_{N,1,20}$ (`1/day`) | `ch_nut(jnut)%bc1` (`bc1_m` passed `-rk2_k`) | [nh3n\_no2n](../../../../introduction-1/channels/nutrients.cha/nh3n_no2n.md) in `nutrients.cha` |
| $\beta_{N,2,20}$ (`1/day`) | `ch_nut(jnut)%bc2` (`bc2_k` omits `cordo`) | [no2n\_no3n](../../../../introduction-1/channels/nutrients.cha/no2n_no3n.md) in `nutrients.cha` |
| $\text{NO2}_{\text{str}}$ update | Bypassed when `tday <= rt_delt` | `wq_k2m` returns `0.` and `wq_semianalyt` returns `ht3%no2` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
