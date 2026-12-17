# Bacteria Decay

In the SWAT 2009 channel formulation (Bowie et al., 1985; Neitsch et al., 2011), first-order decay governs changes in stream bacteria concentrations over daily flow travel time, historically tracked separately for less-persistent ($bact_{\text{lprch}}$) and persistent ($bact_{\text{prch}}$) pools:

$$bact_{\text{lprch},i} = bact_{\text{lprch},i-1}\,\exp\!\left(-\mu_{\text{lprch,die}}\right) \qquad \text{7:5.1.1}$$

$$bact_{\text{prch},i} = bact_{\text{prch},i-1}\,\exp\!\left(-\mu_{\text{prch,die}}\right) \qquad \text{7:5.1.2}$$

where $bact_{\text{lprch},i}$ is less-persistent bacteria concentration on day $i$ ($\text{\# cfu/100 mL}$), $bact_{\text{prch},i}$ is persistent bacteria concentration on day $i$ ($\text{\# cfu/100 mL}$), and $\mu_{\text{lprch,die}}$, $\mu_{\text{prch,die}}$ are first-order die-off rate constants in streams ($1/\text{day}$). Each rate constant varies with stream water temperature $T_{\text{water}}$ ($^{\circ}\text{C}$):

$$\mu_{\text{lprch,die}} = \mu_{\text{lprch,die,20}}\,\theta_{\text{bact}}^{\left(T_{\text{water}} - 20\right)} \qquad \text{7:5.1.3}$$

$$\mu_{\text{prch,die}} = \mu_{\text{prch,die,20}}\,\theta_{\text{bact}}^{\left(T_{\text{water}} - 20\right)} \qquad \text{7:5.1.4}$$

where $\mu_{\text{lprch,die,20}}$ and $\mu_{\text{prch,die,20}}$ are die-off constants at $20\,^{\circ}\text{C}$ ($1/\text{day}$), and $\theta_{\text{bact}}$ is the dimensionless temperature adjustment factor.

In SWAT+, fixed less-persistent and persistent stream variables are generalized to an arbitrary number of pathogens parameterized in the pathogen database, scaling exponential die-off over reach travel time $t_{\text{day}} = \min(1,\,TT/24)$ after mixing inflow and reach water mass.

### Source Code Implementation

**Classification: Generalized with suspected wiring defects (`ch_rtpath` evaluates `Theta` die-off over `tday`, but uses uninitialized zero indices `jrch`/`iob`/`icmd`/`iwst` and indexes `path_db(ipath)` by list order).**

Reach temperature estimation, total pathogen mass assembly, exponential `Theta` die-off over `tday`, and reach concentration calculation execute in [`ch_rtpath.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ch_rtpath.f90#L75-L105):

```fortran
      if (rtwtr > 0. .and. rchdep > 0.) then

        wtmp = 5.0 + 0.75 * wst(iwst)%weat%tave
        if (wtmp <= 0.) wtmp = 0.1

        do ipath = 1, cs_db%num_paths
          !isp_ini = hru(ihru)%dbs%soil_plant_init
          !ipath_db = sol_plt_ini(isp_ini)%path

          !! total pathogen mass in reach
          path_tot = obcs(iob)%hd(1)%path(ipath) * ob(icmd)%hin%flo + ch(jrch)%bactp * rchwtr

          !! compute pathogen die-off
          tday = rttime / 24.0            !! calculate flow duration
          if (tday > 1.0) tday = 1.0
          path_tot = path_tot * Exp(-Theta(path_db(ipath)%do_stream, path_db(ipath)%t_adj,wtmp) * tday)
          path_tot = Max(0., path_tot)

          !! new concentration
          netwtr = ob(icmd)%hin%flo  + rchwtr

          !! change made by CS while running region 4; date 2 jan 2006
          if (path_tot < 1.e-6) path_tot = 0.0
          if (netwtr >= 1.) then
            ch_water(jrch)%path(ipath) = path_tot / netwtr
          else
            ch_water(jrch)%path(ipath) = 0.
          end if

        end do
      end if
```

By source reading, note two defects in `ch_rtpath`: (1) local `jrch`, `iob`, `icmd`, `iwst`, `rchwtr` (plus `rtwtr`, `rchdep`, `rttime`) stay at `0` because no channel arguments or module reach indices are set inside `ch_rtpath` (`lines 68–73`, skipping lines 75–105 or indexing element `0`); and (2) `path_db(ipath)` uses raw list index `ipath` instead of matched `cs_db%path_num(ipath)` (`constit_db_read`).

Table 7:5-1: SWAT+ input variables that pertain to bacteria die-off in streams.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $\mu_{\text{die},20}$ ($1/\text{day}$) | `path_db(ipath)%do_stream` | Stream die-off rate in [do\_stream](../../../introduction-1/databases/pathogens.pth/do_stream.md) (`pathogens.pth`) |
| $\theta_{\text{bact}}$ (dimensionless) | `path_db(ipath)%t_adj` | Temperature adjustment factor in [t\_adj](../../../introduction-1/databases/pathogens.pth/t_adj.md) (`pathogens.pth`) |
| Stream water temperature ($^{\circ}\text{C}$) | `wtmp = 5.0 + 0.75 * wst(iwst)%weat%tave` | Linear air-temperature proxy floored at `0.1` °C in `ch_rtpath` |

### Related literature

- Bowie et al. (1985), *Rates, Constants, and Kinetics Formulations in Surface Water Quality Modeling* (first-order bacteria die-off).
- Neitsch et al. (2011), *SWAT Theoretical Documentation, Version 2009*, Section 7:5.1 (Equations 7:5.1.1–7:5.1.4).

### Changes from SWAT 2009

SWAT+ consolidates persistent and less-persistent stream decay coefficients (`wdprch`, `wdlprch`, `thbact`) into generalized pathogen records (`pathogens.pth`: `do_stream`, `t_adj`) scaled by flow duration `tday = min(1., rttime / 24.)`, though reach index wiring in `ch_rtpath` and outgoing `%path` copy in `sd_channel_control3` remain incomplete.
