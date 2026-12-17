# Inorganic/Soluble Phosphorus

The amount of soluble, inorganic phosphorus in the stream may be increased by the mineralization of organic phosphorus and diffusion of inorganic phosphorus from the streambed sediments. The soluble phosphorus concentration in the stream may be decreased by the uptake of inorganic P by algae. The change in soluble phosphorus for a given day is:

$$\Delta \text{solP}_{\text{str}} = \left( \beta_{P,4} \cdot \text{orgP}_{\text{str}} + \frac{\sigma_2}{1000 \cdot \text{depth}} - \alpha_2 \cdot \mu_a \cdot \text{algae} \right) \cdot TT \qquad \text{7:3.3.4}$$

where $\Delta \text{solP}_{\text{str}}$ is the change in solution phosphorus concentration ($\text{mg P/L}$), $\beta_{P,4}$ is the rate constant for mineralization of organic phosphorus ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{orgP}_{\text{str}}$ is the organic phosphorus concentration at the beginning of the day ($\text{mg P/L}$), $\sigma_2$ is the benthos (sediment) source rate for soluble P ($\text{mg P}/(\text{m}^2\cdot\text{day})$ or $\text{mg P}/(\text{m}^2\cdot\text{hr})$), $\text{depth}$ is the depth of water in the channel ($\text{m}$), $\alpha_2$ is the fraction of algal biomass that is phosphorus ($\text{mg P/mg alg}$), $\mu_a$ is the local growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). Equations 7:3.3.2 and 7:3.1.16 calculate $\beta_{P,4}$ and $\mu_a$, and Chapter 7:1 reviews depth and travel time.

The user defines the benthos source rate for soluble P at $20\,^\circ\text{C}$, adjusted to local water temperature:

$$\sigma_2 = \sigma_{2,20} \cdot 1.074^{(T_{\text{water}} - 20)} \qquad \text{7:3.3.5}$$

where $\sigma_2$ is the benthos source rate for soluble P ($\text{mg P}/(\text{m}^2\cdot\text{day})$ or $\text{mg P}/(\text{m}^2\cdot\text{hr})$), $\sigma_{2,20}$ is the benthos source rate at $20\,^\circ\text{C}$, and $T_{\text{water}}$ is the average water temperature ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Implemented with modifications (`ch_watqual4` computes unused `rs2_s`/`dispin`/`alg_P_m` and updates `ht3%solp` with explicit Euler over `tday`, using bankfull depth `sd_chd%chd` without the `1000.` L/m^3 conversion on benthic release).**

Earlier in the routine, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) computes `rs2_s`, `dispin`, and `alg_P_m` for the semi-analytic path:

[ch_watqual4.f90#L116](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L116)

```fortran
      rs2_s =  Theta(ch_nut(jnut)%rs2,thrs2,wtmp) * ben_area    !ch_hyd(jhyd)%l *ch_hyd(jhyd)%w * rt_delt
```

[ch_watqual4.f90#L133](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L133)

```fortran
        dispin = ht3%solp + rs2_s / (ht1%flo * 1000.)
```

[ch_watqual4.f90#L222](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L222)

```fortran
        alg_P_m = -alg_m * ch_nut(jnut)%ai2
```

In the final phosphorus step, [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) comments out `wq_semianalyt` and evaluates an active explicit-Euler update using `tday`:

[ch_watqual4.f90#L321-L329](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L321-L329)

```fortran
        !! calculate dissolved phosphorus concentration at end of day QUAL2E section 3.4.2 equation III-25
        factk = 0.
        factm = -bc4_m + ch_nut(jnut)%ai2 * alg_m
        !ht3%solp = wq_semianalyt (tday, rt_delt, factm, 0., ht5%solp, dispin)
        xx = Theta (ch_nut(jnut)%bc4, thbc4,wtmp) * ht3%sedp
        yy = Theta(ch_nut(jnut)%rs2, thrs2, wtmp) / (sd_chd(jrch)%chd)
        zz = ch_nut(jnut)%ai2 * Theta(gra,thgra,wtmp) * algin
        ht3%solp = ht3%solp + (xx + yy - zz) * tday
        if (ht3%solp < 1.e-6) ht3%solp = 0.
```

By source reading, note that the benthic term `yy = Theta(ch_nut(jnut)%rs2, thrs2, wtmp) / (sd_chd(jrch)%chd)` uses bankfull channel depth `sd_chd(jrch)%chd` rather than instantaneous flow depth `rchdep` (`sd_chd(jrch)` is also indexed by reach index `jrch`), and omits the `1000.` denominator factor (`L/m^3`) in Equation 7:3.3.4—producing benthic soluble P concentration gains `1000` times larger per unit depth than Equation 7:3.3.4 specifies. `ht3%solp` is the only kinetic transformation actively modifying concentration inside `ch_watqual4` (unless overwritten by `bsn_cc%qual2e == 1`).

Table 7:3-3 lists SWAT+ channel nutrient parameters (`nutrients.cha`) used in in-stream phosphorus calculations (reconciling legacy `.wwq` and `.swq` names).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `AI2` ($\alpha_2$, $\text{mg P/mg alg}$) | `ch_nut(jnut)%ai2` (`default 0.015`) | [alg\_p](../../../../introduction-1/channels/nutrients.cha/alg_p.md) in `nutrients.cha` |
| `RHOQ` ($\rho_{a,20}$, $1/\text{day}$) | `ch_nut(jnut)%rhoq` (`default 2.5`) | [alg\_resp](../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| `BC4` ($\beta_{P,4,20}$, $1/\text{day}$) | `ch_nut(jnut)%bc4` (`default 0.35`) | [ptlp\_solp](../../../../introduction-1/channels/nutrients.cha/ptlp_solp.md) in `nutrients.cha` |
| `RS5` ($\sigma_{5,20}$, $1/\text{day}$) | `ch_nut(jnut)%rs5` (`default 0.05`) | [ptlp\_stl](../../../../introduction-1/channels/nutrients.cha/ptlp_stl.md) in `nutrients.cha` |
| `RS2` ($\sigma_{2,20}$, $\text{mg P}/(\text{m}^2\cdot\text{day})$) | `ch_nut(jnut)%rs2` (`default 0.05`) | [ben\_disp](../../../../introduction-1/channels/nutrients.cha/ben_disp.md) (`yy` omits `1000.` and uses `sd_chd(jrch)%chd`) |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
