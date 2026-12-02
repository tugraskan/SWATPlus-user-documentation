# 1:3.1 Precipitation

The daily precipitation generator in SWAT+ uses a Markov chain–skewed model (Nicks, 1974). A first-order Markov chain defines each day as wet or dry ([1:3.1.1 Occurrence of Wet or Dry Day](1-3.1.1-occurrence-of-wet-or-dry-day.md)). When a wet day is generated, a skewed distribution normalized by a monthly correction factor is used to generate the precipitation amount ([1:3.1.2 Amount of Precipitation](1-3.1.2-amount-of-precipitation.md)). See **Source Code Implementation** below for SWAT+ routines and parameter initialization details.

## Source Code Implementation

In SWAT+ (`43ce5456`), daily precipitation occurrence and depth are simulated in [`cli_pgen.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_pgen.f90#L46-L68); the earlier exponential distribution option is not implemented in this version of SWAT+.

When monthly transition probabilities `pr_ww` (`wet_wet`) or `pr_wd` (`wet_dry`) are missing or invalid (`pr_ww <= pr_wd` or `pr_wd <= 0`), [`cli_initwgn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cli_initwgn.f90#L178-L196) estimates them from the monthly wet-day count `pcpd` (`pr_wd = 0.75 * pcpd / mdays`, `pr_ww = 0.25 + pr_wd`); otherwise, it recomputes `pcpd = mdays * pr_wd / (1. - pr_ww + pr_wd)`.

### Related literature

* **Inherited from SWAT 2009:** Nicks (1974), cited in [SWAT 2009 Theoretical Documentation](https://swat.tamu.edu/media/99192/swat2009-theory.pdf) for the Markov chain–skewed precipitation generator.
