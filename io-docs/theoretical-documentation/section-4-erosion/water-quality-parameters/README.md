# Water Quality Parameters

In addition to sediment, nutrients, pesticides, and pathogens, SWAT+ calculates daily HRU loadings of chlorophyll a (as a proxy for algal biomass), carbonaceous biological oxygen demand (CBOD), and dissolved oxygen delivered to the stream network. These constituents affect primary production, biochemical oxygen consumption, and aquatic habitat conditions in receiving channels.

This chapter reviews the governing equations for surface-runoff chlorophyll a, organic-carbon-based CBOD, and dissolved oxygen relative to saturation concentration. Unlike earlier SWAT versions in which landscape water quality estimation was optional, SWAT+ evaluates all three constituents unconditionally on every HRU and day.

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Chlorophyll a (algae proxy) | 4:5.1.1–4:5.1.4 | Divergent (`swr_subwq`, `hru_hyds`). Replaces 4:5.1.1–4:5.1.4 with a linear nitrogen-based proxy (`0.1 * 100 * (sedorgn + surqno3) / qdr`) and scales by `cnv_kg`; see [Algae](algae.md). |
| Carbonaceous BOD | 4:5.2.1–4:5.2.2 | Modified (`swr_subwq`, `hru_hyds`). Adds `cswat == 2` carbon flux, normalizes by `qdr(j)`, divides `cbodu` by an extra `10000.`, and applies `cnv_ppm` in `hru_hyds`; see [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand/README.md). |
| Carbon enrichment ratio | 4:5.2.3–4:5.2.4 | Direct (`pest_enrsb`). Uses shared CREAMS `enratio` (capped at `3.0`) in static soil carbon mode (`cswat /= 2`); see [Enrichment Ratio](carbonaceous-biological-oxygen-demand/enrichment-ratio.md). |
| Surface runoff dissolved oxygen | 4:5.3.1 | Modified (`swr_subwq`, `hru_hyds`). Replaces overland travel-time subtraction with `soxy * exp(-0.1 * cbodu(j))` and applies `cnv_ppm` in `hru_hyds`; see [Dissolved Oxygen](dissolved-oxygen/README.md). |
| Oxygen saturation concentration | 4:5.3.2 | Direct (`swr_subwq`). Evaluates APHA / QUAL2E saturation polynomial from `wtmp`; see [Oxygen Saturation Concentration](dissolved-oxygen/oxygen-saturation-concentration.md). |

This chapter overview owns the daily HRU landscape water quality dispatch in [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L661-L662), which calls `swr_subwq` unconditionally at the end of daily HRU runoff and lag updates:

[`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L661-L662)

```fortran
        !! compute chl-a, CBOD and dissolved oxygen loadings
        call swr_subwq
```

Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L106-L110), chlorophyll a (`chl_a(j)`), CBOD (`cbodu(j)`), and dissolved oxygen (`doxq(j)`) are computed whenever daily HRU water yield `qdr(j)` exceeds `1.e-4` mm and reset to zero otherwise:

[`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L106-L110)

```fortran
        else
          chl_a(j) = 0.
          cbodu(j) = 0.
          doxq(j) = 0.
        end if
```

Process equations and detailed source-code blocks are given in [Algae](algae.md), [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand/README.md), and [Dissolved Oxygen](dissolved-oxygen/README.md).

### Changes from SWAT 2009

SWAT+ evaluates `swr_subwq` unconditionally on all HRUs whenever `qdr(j) > 1.e-4` mm, substitutes simplified runtime expressions for chlorophyll a (`chl_a`) and dissolved oxygen (`doxq`), adds a coupled soil carbon option (`hsc_d(j)%sed_c` under `cswat == 2`) for CBOD, and exports loadings to `ob(icmd)%hd(3)` in `hru_hyds`.

### Related literature

* American Public Health Association. (1985). *Standard methods for the examination of water and wastewater* (16th ed.). American Public Health Association, Inc.
* Cluis, D., P. Couture, R. Bégin, and S. A. Visser. (1988). Potential eutrophication assessment in rivers; relationship between produced and exported loads. *Schweizerische Zeitschrift für Hydrologie*, 50, 166–181.
* Menzel, R. G. (1980). Enrichment ratios for water quality modeling. In W. G. Knisel (Ed.), *CREAMS: A field scale model for chemicals, runoff, and erosion from agricultural management systems* (pp. 486–492). USDA Conservation Research Report No. 26.
* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §4:5. [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
* Stefan, H. G., and E. B. Preud'homme. (1993). Stream temperature estimation from air temperature. *Water Resources Bulletin*, 29(1), 27–45.
* Thomann, R. V., and J. A. Mueller. (1987). *Principles of surface water quality modeling and control*. Harper & Row Publishers, New York.
