# Algae

During the day, algae increase the stream's dissolved oxygen concentration via photosynthesis. At night, algae reduce the concentration via respiration. As algae grow and die, they form part of the in-stream nutrient cycle. This section summarizes the equations used to simulate algal growth in the stream.

### Source Code Implementation

**Classification: Implemented with modifications (growth rate `gra` and temperature factor `thgra` are computed in `ch_watqual4`, but `algcon_out` is bypassed by `wq_semianalyt` on `tday <= rt_delt` and algal N and DO coupling variables are omitted from downstream updates).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) declares the algal growth temperature adjustment coefficient (`thgra = 1.047`) used by `ch_watqual4` alongside respiration and settling parameters:

[ch_watqual4.f90#L35](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L35)

```fortran
      real :: thgra = 1.047
```

While [ch_watqual4](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) derives `alg_no3_m`, `alg_nh4_m`, `alg_P_m`, and `alg_m_o2`, only `gra` and `algin` actively feed into the explicit-Euler soluble phosphorus uptake term (`ht3%solp`); nitrogen and dissolved oxygen updates ignore the computed algal source/sink terms and `wq_semianalyt` returns `algin` before `[0, 5000] mg/L` clamping.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Growth temperature factor | `thgra = 1.047` | Hardcoded local constant in `ch_watqual4` |
| Nutrient & DO algal coupling | `alg_no3_m`, `alg_nh4_m`, `alg_m_o2` unused | Computed in `ch_watqual4` but omitted from N and DO updates |
| Active algal P uptake | Uses `gra` and `algin` in `ht3%solp` | Explicit-Euler uptake in `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
