# Phosphorus Cycle

The phosphorus cycle is similar to the nitrogen cycle. The death of algae transforms algal phosphorus into organic phosphorus. Organic phosphorus is mineralized to soluble phosphorus which is available for uptake by algae. Organic phosphorus may also be removed from the stream by settling. This section summarizes the equations used to simulate the phosphorus cycle in the stream.

### Source Code Implementation

**Classification: Implemented with modifications (temperature factors `thrs2`, `thrs5`, `thbc4` match QUAL2E, `wq_semianalyt` bypasses organic P `sedp`, and soluble P `solp` is updated via an explicit-Euler step before any `qual2e == 1` override).**

[ch_watqual4.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90) defines the temperature adjustment factors for benthic soluble P release, organic P settling, and organic P mineralization:

[ch_watqual4.f90#L38](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L38)

```fortran
      real :: thrs2 = 1.074
```

[ch_watqual4.f90#L41](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L41)

```fortran
      real :: thrs5 = 1.024
```

[ch_watqual4.f90#L45](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_watqual4.f90#L45)

```fortran
      real :: thbc4 = 1.047
```

Unlike the nitrogen and organic phosphorus species (which return unchanged whenever `tday <= rt_delt`), soluble inorganic phosphorus `ht3%solp` uses an explicit-Euler formula weighted by `tday`. If `bsn_cc%qual2e == 1`, `sd_channel_control3` overwrites both `ht2%sedp` and `ht2%solp` from `ht1`.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Benthic soluble P $\theta$ | `thrs2 = 1.074` | Hardcoded in `ch_watqual4` |
| Organic P settling $\theta$ | `thrs5 = 1.024` | Hardcoded in `ch_watqual4` |
| Organic P mineralization $\theta$ | `thbc4 = 1.047` | Hardcoded in `ch_watqual4` |

### Related literature

- Brown, L.C., and T.O. Barnwell, Jr. 1987. *The Enhanced Stream Water Quality Models QUAL2E and QUAL2E-UNCAS: Documentation and User Model*.
