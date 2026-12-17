# Local Settling Rate of Algae

The local settling rate of algae represents the net removal of algae due to settling. The user defines the local settling rate of algae at $20\,^\circ\text{C}$. The settling rate is adjusted to the local water temperature using the relationship:

$$\sigma_1 = \sigma_{1,20} \cdot 1.024^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.18}$$

where $\sigma_1$ is the local settling rate of algae ($\text{m/day}$ or $\text{m/hr}$), $\sigma_{1,20}$ is the local algal settling rate at $20\,^\circ\text{C}$ ($\text{m/day}$ or $\text{m/hr}$), and $T_{\text{water}}$ is the average water temperature for the day or hour ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Implemented with modifications (`ch_watqual4` computes `Theta(ch_nut(jnut)%rs1, thrs1, wtmp) / rchdep` with `thrs1 = 1.024` only when `rchdep > 0.001` m, and `wq_semianalyt` bypasses settling whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) sets `thrs1 = 1.024`:

[ch_watqual4.f90#L37](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L37)

```fortran
      real :: thrs1 = 1.024
```

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) divides the temperature-adjusted settling velocity by reach depth `rchdep` when `rchdep > 0.001` m:

[ch_watqual4.f90#L223-L224](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L223-L224)

```fortran
        alg_set = 0.
        if (rchdep > 0.001) alg_set = Theta (ch_nut(jnut)%rs1, thrs1, wtmp) / rchdep
```

In [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90), nonpositive inputs for `rs1` ([alg\_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md)) default to `1.0` m/day before dividing by `real(time%step)`:

[ch_read_nut.f90#L92](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L92)

```fortran
      if (ch_nut(ich)%rs1 <= 0.) ch_nut(ich)%rs1 = 1.0
```

Table 7:3-1 lists SWAT+ channel nutrient parameters (`nutrients.cha`) used across the algae calculations (reconciling legacy `.wwq` and `.swq` names).

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| `AI0` ($\alpha_0$, $\mu\text{g chla/mg alg}$) | `ch_nut(jnut)%ai0` (`default 50.`) | [chla\_alg](../../../../../introduction-1/channels/nutrients.cha/chla_alg.md) in `nutrients.cha` |
| `IGROPT` (growth option) | `ch_nut(jnut)%igropt` (`default 2`) | [q2e\_alg](../../../../../introduction-1/channels/nutrients.cha/q2e_alg.md) in `nutrients.cha` |
| `MUMAX` ($\mu_{\max}$, $1/\text{day}$) | `ch_nut(jnut)%mumax` (`default 2.0`) | [alg\_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md) in `nutrients.cha` |
| `K_L` ($K_L$, $\text{kJ}/(\text{m}^2\cdot\text{min})$ in; $\text{MJ}/(\text{m}^2\cdot\text{hr})$ used) | `ch_nut(jnut)%k_l` (`default 0.75 * 0.06`) | [lt\_co](../../../../../introduction-1/channels/nutrients.cha/lt_co.md) in `nutrients.cha` |
| `TFACT` ($fr_{\text{phosyn}}$) | `ch_nut(jnut)%tfact` (`default 0.3`) | [slr\_act](../../../../../introduction-1/channels/nutrients.cha/slr_act.md) in `nutrients.cha` |
| `LAMBDA0` ($k_{l,0}$, $1/\text{m}$) | `ch_nut(jnut)%lambda0` (`default 1.0`) | [lt\_nonalg](../../../../../introduction-1/channels/nutrients.cha/lt_nonalg.md) in `nutrients.cha` |
| `LAMBDA1` ($k_{l,1}$) | `ch_nut(jnut)%lambda1` (`default 0.03`) | [alg\_shd\_l](../../../../../introduction-1/channels/nutrients.cha/alg_shd_l.md) in `nutrients.cha` (clamped at `lambda0`) |
| `LAMBDA2` ($k_{l,2}$) | `ch_nut(jnut)%lambda2` (`default 0.054`) | [alg\_shd\_nl](../../../../../introduction-1/channels/nutrients.cha/alg_shd_nl.md) in `nutrients.cha` (clamped at `lambda0`) |
| `K_N` ($K_N$, $\text{mg N/L}$) | `ch_nut(jnut)%k_n` (`default 0.02`) | [const\_n](../../../../../introduction-1/channels/nutrients.cha/const_n.md) in `nutrients.cha` |
| `K_P` ($K_P$, $\text{mg P/L}$) | `ch_nut(jnut)%k_p` (`default 0.025`) | [const\_p](../../../../../introduction-1/channels/nutrients.cha/const_p.md) in `nutrients.cha` |
| `RHOQ` ($\rho_{a,20}$, $1/\text{day}$) | `ch_nut(jnut)%rhoq` (`default 2.5`) | [alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` |
| `RS1` ($\sigma_{1,20}$, $\text{m/day}$) | `ch_nut(jnut)%rs1` (`default 1.0`) | [alg\_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md) in `nutrients.cha` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
