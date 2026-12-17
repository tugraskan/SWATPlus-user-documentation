# Nitrate

The amount of nitrate ($\text{NO}_{3}^-$) in the stream may be increased by the oxidation of $\text{NO}_{2}^-$. The nitrate concentration in the stream may be decreased by the uptake of $\text{NO}_{3}^-$ by algae. The change in nitrate for a given day is:

$$\Delta \text{NO3}_{\text{str}} = \left( \beta_{N,2} \cdot \text{NO2}_{\text{str}} - (1 - fr_{\text{NH4}}) \cdot \alpha_1 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.2.10}$$

where $\Delta \text{NO3}_{\text{str}}$ is the change in nitrate concentration ($\text{mg N/L}$), $\beta_{N,2}$ is the rate constant for biological oxidation of nitrite to nitrate ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{NO2}_{\text{str}}$ is the nitrite concentration at the beginning of the day ($\text{mg N/L}$), $fr_{\text{NH4}}$ is the fraction of algal nitrogen uptake from the ammonium pool, $\alpha_1$ is the fraction of algal biomass that is nitrogen ($\text{mg N/mg alg}$), $\mu_a$ is the local growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equations 7:3.2.9, 7:3.2.7, and 7:3.1.16 calculate $\beta_{N,2}$, $fr_{\text{NH4}}$, and $\mu_a$, respectively, and Chapter 7:1 reviews travel time.

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` computes algal nitrate uptake `alg_no3_m` but omits it from `ht3%no3`, `wq_semianalyt` bypasses nitrate transformations when `tday <= rt_delt`, and `bsn_cc%qual2e == 1` overwrites `ht2%no3` directly from inflow `ht1`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) evaluates algal nitrate uptake `alg_no3_m`, which is never added to `factm` (`-bc2_m`) in [ch_watqual4](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90):

[ch_watqual4.f90#L220](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L220)

```fortran
        alg_no3_m = -alg_m * (1. - f1) * ch_nut(jnut)%ai1
```

[ch_watqual4.f90#L296-L300](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L296-L300)

```fortran
        factk = 0.
        factm = -bc2_m

        ht3%no3 = wq_semianalyt (tday, rt_delt, factm, 0., ht3%no3, ht3%no3)
        if (ht3%no3 < 1.e-6) ht3%no3 = 0.
```

Table 7:3-2 lists SWAT+ channel nutrient parameters (`nutrients.cha`) that pertain to in-stream nitrogen calculations (reconciling legacy `.wwq` and `.swq` names).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `AI1` ($\alpha_1$, $\text{mg N/mg alg}$) | `ch_nut(jnut)%ai1` (`default 0.08`, unused in N updates) | [alg\_n](../../../../introduction-1/channels/nutrients.cha/alg_n.md) in `nutrients.cha` |
| `RHOQ` ($\rho_{a,20}$, $1/\text{day}$) | `ch_nut(jnut)%rhoq` (`default 2.5`, unused in `orgn`) | [alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| `BC3` ($\beta_{N,3,20}$, $1/\text{day}$) | `ch_nut(jnut)%bc3` (`default 0.21`) | [ptln\_nh3n](../../../../introduction-1/channels/nutrients.cha/ptln_nh3n.md) in `nutrients.cha` |
| `RS4` ($\sigma_{4,20}$, $1/\text{day}$) | `ch_nut(jnut)%rs4` (`default 0.05`) | [ptln\_stl](../../../../introduction-1/channels/nutrients.cha/ptln_stl.md) in `nutrients.cha` |
| `BC1` ($\beta_{N,1,20}$, $1/\text{day}$) | `ch_nut(jnut)%bc1` (`default 0.55`) | [nh3n\_no2n](../../../../introduction-1/channels/nutrients.cha/nh3n_no2n.md) in `nutrients.cha` |
| `RS3` ($\sigma_{3,20}$, $\text{mg N}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rs3` (`default 0.50`) | [ben\_nh3n](../../../../introduction-1/channels/nutrients.cha/ben_nh3n.md) in `nutrients.cha` |
| `P_N` ($f_{\text{NH4}}$) | `ch_nut(jnut)%p_n` (`default 0.50`, unused in `nh3`/`no3`) | [nh3\_pref](../../../../introduction-1/channels/nutrients.cha/nh3_pref.md) in `nutrients.cha` |
| `BC2` ($\beta_{N,2,20}$, $1/\text{day}$) | `ch_nut(jnut)%bc2` (`default 1.10`) | [no2n\_no3n](../../../../introduction-1/channels/nutrients.cha/no2n_no3n.md) in `nutrients.cha` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
