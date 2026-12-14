# 1:3.1 Precipitation

The daily precipitation generator in SWAT+ uses a Markov chain–skewed model (Nicks, 1974). A first-order Markov chain defines each day as wet or dry ([1:3.1.1 Occurrence of Wet or Dry Day](1-3.1.1-occurrence-of-wet-or-dry-day.md)). When a wet day is generated, a skewed distribution with a monthly correction factor gives the precipitation amount ([1:3.1.2 Amount of Precipitation](1-3.1.2-amount-of-precipitation.md)). See **Source Code Implementation** below for how SWAT+ prepares and passes on these values.

### Source Code Implementation

The generator is used when a station's precipitation is simulated, and to fill missing measured days (see [1:2.1 Precipitation](../../chapter-1-2-atmospheric-water/1-2.1-precipitation.md)). It uses the skewed distribution only; the earlier exponential option is not implemented.

At initialization, each month's wet-day count is kept positive and converted to the fraction of wet days, which other weather-generator routines use:

[`cli_initwgn.f90#L193-L194`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L193-L194)

```fortran
        if (wgn(iwgn)%pcpd(mon) <= 0.) wgn(iwgn)%pcpd(mon) = .001
        wgn_pms(iwgn)%pr_wdays(mon) = wgn(iwgn)%pcpd(mon) / mdays
```

The generated depth, zero on a dry day, is stored as the next day's precipitation:

[`cli_pgen.f90#L67-L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgen.f90#L67-L68)

```fortran
      !! precip for the next day
      wst(iwst)%weat%precip_next = pcpgen
```

From source reading, the wet or dry status used for this next-day value lags by one extra day; see [1:3.1.1](1-3.1.1-occurrence-of-wet-or-dry-day.md).

### Related literature

* **Inherited from SWAT 2009:** Nicks (1974), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for the Markov chain–skewed precipitation generator.
