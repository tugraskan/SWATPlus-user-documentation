# Water Quality Parameters

In addition to sediment, nutrients, pesticides, and pathogens, SWAT+ calculates daily HRU loadings of chlorophyll a (as a proxy for algal biomass), carbonaceous biological oxygen demand (CBOD), and dissolved oxygen delivered to the stream network. These constituents affect primary production, biochemical oxygen consumption, and aquatic habitat conditions in receiving channels.

This chapter reviews the governing equations for surface-runoff chlorophyll a, organic-carbon-based CBOD, and dissolved oxygen relative to saturation concentration. Unlike earlier SWAT versions in which landscape water quality estimation was optional, SWAT+ evaluates all three constituents unconditionally on every HRU and day.

### Source Code Implementation

**Classification: Direct unconditional dispatch (`swr_subwq` in `hru_control`).**

At the end of daily HRU runoff and routing lag updates, [`hru_control.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hru_control.f90#L661-L662) calls `swr_subwq` unconditionally on every simulated day:

```fortran
        !! compute chl-a, CBOD and dissolved oxygen loadings
        call swr_subwq
```

Inside [`swr_subwq.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/swr_subwq.f90#L106-L110), chlorophyll a (`chl_a`), CBOD (`cbodu`), and dissolved oxygen (`doxq`) are evaluated whenever daily HRU water yield `qdr(j)` exceeds `1.e-4` mm and reset to zero otherwise:

```fortran
        else
          chl_a(j) = 0.
          cbodu(j) = 0.
          doxq(j) = 0.
        end if
```

Process equations and code blocks are detailed in [Algae](algae.md), [Carbonaceous Biological Oxygen Demand](carbonaceous-biological-oxygen-demand/README.md), and [Dissolved Oxygen](dissolved-oxygen/README.md).

Table 4:5-0: SWAT+ variables computed for HRU landscape water quality parameters.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Chlorophyll a concentration ($\text{mg/L}$ in code proxy) | `chl_a(j)` | Computed daily in `swr_subwq`; see [Algae](algae.md) |
| Carbonaceous BOD concentration ($\text{mg/L}$) | `cbodu(j)` | Computed daily in `swr_subwq`; see [CBOD](carbonaceous-biological-oxygen-demand/README.md) |
| Dissolved oxygen concentration ($\text{mg/L}$) | `doxq(j)` | Computed daily in `swr_subwq`; see [Dissolved Oxygen](dissolved-oxygen/README.md) |
| HRU daily water yield (mm) | `qdr(j)` | Wet-day threshold (`qdr(j) > 1.e-4`); see [Section 2](../../section-2-hydrology/README.md) |

### Related literature

Landscape water quality proxy relationships follow Cluis et al. (1988) for chlorophyll a, Thomann and Mueller (1987) for CBOD, American Public Health Association (1985) for saturation dissolved oxygen, and Stefan and Preud’homme (1993) for water temperature estimation (see also Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ evaluates `swr_subwq` unconditionally on all HRUs whenever `qdr(j) > 1.e-4`, uses simplified runtime expressions relative to the legacy SWAT 2009 equations (`chl_a` proxy in `swr_subwq`, coupled soil carbon `sed_c` option under `cswat == 2`, and exponential CBOD attenuation for dissolved oxygen), and passes results through `hru_hyds`.
