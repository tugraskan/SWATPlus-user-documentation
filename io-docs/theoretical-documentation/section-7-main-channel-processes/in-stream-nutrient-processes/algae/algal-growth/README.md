# Algal Growth

Growth and decay of algae/chlorophyll $a$ is calculated as a function of the growth rate, the respiration rate, the settling rate and the amount of algae present in the stream. The change in algal biomass for a given day is:

$$\Delta \text{algae} = \left( (\mu_a \cdot \text{algae}) - (\rho_a \cdot \text{algae}) - \left(\frac{\sigma_1}{\text{depth}} \cdot \text{algae}\right) \right) \cdot TT \qquad \text{7:3.1.2}$$

where $\Delta \text{algae}$ is the change in algal biomass concentration ($\text{mg alg/L}$), $\mu_a$ is the local specific growth rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\rho_a$ is the local respiration or death rate of algae ($\text{day}^{-1}$ or $\text{hr}^{-1}$), $\sigma_1$ is the local settling rate for algae ($\text{m/day}$ or $\text{m/hr}$), $\text{depth}$ is the depth of water in the channel ($\text{m}$), $\text{algae}$ is the algal biomass concentration at the beginning of the day ($\text{mg alg/L}$), and $TT$ is the flow travel time in the reach segment ($\text{day}$ or $\text{hr}$). The calculation of depth and travel time are reviewed in Chapter 7:1.

### Source Code Implementation

**Classification: Significantly modified (`ch_watqual4` reformulates Equation 7:3.1.2 via two `wq_semianalyt` calls with `[0, 5000] mg/L` clamping, omits net growth-respiration difference `alg_m2`, and returns `algin` unchanged when `tday <= rt_delt`).**

In [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90), net growth minus respiration rate `factk` is passed identically to two `wq_semianalyt` calls (`alg_m1` and `alg_m`), making `alg_m2 = alg_m - alg_m1` identically zero:

[ch_watqual4.f90#L211-L216](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L211-L216)

```fortran
        factk = Theta(gra,thgra,wtmp) - Theta(ch_nut(jnut)%rhoq, thrho, wtmp)
        algcon = 1000. * ht3%chla / ch_nut(jnut)%ai0
        alg_m1 = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)

        alg_m = wq_semianalyt (tday, rt_delt, 0., factk, algcon, algin)
        alg_m2 = alg_m - alg_m1
```

Then [ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) applies `-alg_set` with source `alg_m` to compute `algcon_out`, applying a `[1.e-6, 5000.] mg/L` floor and cap:

[ch_watqual4.f90#L226-L229](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L226-L229)

```fortran
        algcon_out = wq_semianalyt (tday, rt_delt, alg_m, -alg_set, algcon, algin)

        if (algcon_out < 1.e-6) algcon_out = 0.
        if (algcon_out > 5000.) algcon_out = 5000.
```

Because `tday <= rt_delt` (`<= 1.`) always holds in `ch_watqual4`, `wq_semianalyt` returns `algin` on `#L213`, `#L215`, and `#L226`, so `algcon_out` only changes when incoming biomass is clamped below `1.e-6` or above `5000 mg alg/L`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\mu_a - \rho_a$ (`1/day`) | `factk = Theta(gra,thgra,wtmp) - Theta(rhoq,thrho,wtmp)` | Growth ([alg\_grow](../../../../../introduction-1/channels/nutrients.cha/alg_grow.md)) minus respiration ([alg\_resp](../../../../../introduction-1/channels/nutrients.cha/alg_resp.md)) in `ch_watqual4` |
| $\sigma_1 / \text{depth}$ (`1/day`) | `alg_set = Theta(rs1,thrs1,wtmp) / rchdep` | Settling ([alg\_stl](../../../../../introduction-1/channels/nutrients.cha/alg_stl.md)) divided by depth in `ch_watqual4` |
| Outflow algal biomass (`mg alg/L`) | `algcon_out` clamped to `[0., 5000.]` | Semi-analytic solver (returns `algin` when `tday <= rt_delt`) |
| `alg_m2` | `alg_m - alg_m1 = 0.` | Identical `wq_semianalyt` calls in `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
