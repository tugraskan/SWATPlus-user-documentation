# Local Respiration Rate of Algae

The local respiration or death rate of algae represents the net effect of three processes: the endogenous respiration of algae, the conversion of algal phosphorus to organic phosphorus, and the conversion of algal nitrogen to organic nitrogen. The user defines the local respiration rate of algae at $20\,^\circ\text{C}$. The respiration rate is adjusted to the local water temperature using the relationship:

$$\rho_a = \rho_{a,20} \cdot 1.047^{(T_{\text{water}} - 20)} \qquad \text{7:3.1.17}$$

where $\rho_a$ is the local respiration rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\rho_{a,20}$ is the local algal respiration rate at $20\,^\circ\text{C}$ ($\text{day}^{-1}$ or $\text{hr}^{-1}$), and $T_{\text{water}}$ is the average water temperature for the day or hour ($^\circ\text{C}$).

### Source Code Implementation

**Classification: Directly implemented (computes `Theta(ch_nut(jnut)%rhoq, thrho, wtmp)` with `thrho = 1.047` in `ch_watqual4`, though downstream algal N, P, and DO respiration sinks are bypassed or omitted).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) sets `thrho = 1.047`:

[ch_watqual4.f90#L36](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L36)

```fortran
      real :: thrho = 1.047
```

In [ch_read_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90), nonpositive inputs for `rhoq` ([alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md)) default to `2.5` (replacing the legacy `0.3` default) before `ch_read_nut` divides by `real(time%step)`:

[ch_read_nut.f90#L72](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_read_nut.f90#L72)

```fortran
      if (ch_nut(ich)%rhoq <= 0.) ch_nut(ich)%rhoq = 2.5      !! previous 0.3
```

Because `alg_m2 = alg_m - alg_m1 = 0.` and `wq_semianalyt` returns `algin` whenever `tday <= rt_delt`, algal respiration does not alter outgoing algae, organic N/P, or dissolved oxygen in `ch_watqual4`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\rho_{a,20}$ (`1/day`) | `ch_nut(jnut)%rhoq` (fallback `2.5`, `/ time%step`) | [alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md) in `nutrients.cha` (`ch_read_nut`) |
| $\theta_{\rho}$ | `thrho = 1.047` | Hardcoded in `ch_watqual4` |
| $\rho_a$ (`1/day`) | `Theta(ch_nut(jnut)%rhoq, thrho, wtmp)` | Subtracted in `factk` inside `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
