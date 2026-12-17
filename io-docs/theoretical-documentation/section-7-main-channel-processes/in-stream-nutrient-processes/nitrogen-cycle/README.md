# Nitrogen Cycle

In aerobic water, there is a stepwise transformation from organic nitrogen to ammonia, to nitrite, and finally to nitrate. Organic nitrogen may also be removed from the stream by settling. This section summarizes the equations used to simulate the nitrogen cycle in the stream.

### Source Code Implementation

**Classification: Significantly modified (temperature adjustment factors `thrs3`, `thrs4`, `thbc1`–`thbc3` match QUAL2E, but `ch_watqual4` doubles `bc1_k` and `bc3_k`, omits `cordo` and algal N exchange, and `wq_semianalyt` bypasses nitrogen reactions whenever `tday <= rt_delt`).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) defines the nitrogen temperature adjustment factors in `ch_watqual4`:

[ch_watqual4.f90#L39-L40](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L39-L40)

```fortran
      real :: thrs3 = 1.074
      real :: thrs4 = 1.024
```

[ch_watqual4.f90#L42-L44](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L42-L44)

```fortran
      real :: thbc1 = 1.083
      real :: thbc2 = 1.047
      real :: thbc3 = 1.047
```

Because `tday <= rt_delt` holds on every call to `wq_k2m` and `wq_semianalyt`, outgoing `orgn`, `no2`, and `no3` return unchanged from `ch_watqual4`, `nh3` only gains benthic loading `ammoin`, and when `bsn_cc%qual2e == 1`, `sd_channel_control3` overwrites `ht2%orgn` and `ht2%no3` directly from inflow masses `ht1` via `n_sol_part`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Ammonium benthic $\theta$ | `thrs3 = 1.074` | Hardcoded in `ch_watqual4` |
| Organic N settling $\theta$ | `thrs4 = 1.024` | Hardcoded in `ch_watqual4` |
| NH3->NO2, NO2->NO3, OrgN->NH3 $\theta$ | `thbc1 = 1.083`, `thbc2 = 1.047`, `thbc3 = 1.047` | Hardcoded in `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
