# Heat Units

Temperature is one of the primary environmental factors governing plant development. Each plant species has a minimum (base) temperature below which growth ceases, an optimum temperature, and an upper threshold. Above the base temperature, development progresses more rapidly as daily mean temperature increases.

Historical canning-crop studies (Boswell, 1926, 1929; Magoon and Culpepper, 1932; Barnard, 1948; Phillips, 1950) established heat unit summation as a reliable measure linking thermal time to plant maturity. SWAT+ uses a direct summation heat index without an upper high-temperature cutoff:

$$
HU = \overline{T}_{\text{av}} - T_{\text{base}} \qquad \text{when } \overline{T}_{\text{av}} > T_{\text{base}} \qquad \text{5:1.1.1}
$$

where:

- $HU$ is the number of heat units accumulated on a given day (heat units).
- $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$).
- $T_{\text{base}}$ is the plant's minimum temperature for growth ($^{\circ}\text{C}$).

![Figure 5:1-1: Mean daily temperature recorded for Greenfield, Indiana](../../../../.gitbook/assets/gc1.jpg)

The total heat units required for a plant to reach physiological maturity are termed potential heat units:

$$
PHU = \sum_{d=1}^{m} HU \qquad \text{5:1.1.2}
$$

where:

- $PHU$ is the potential heat units required for maturity (heat units).
- $d$ is the day counter starting from planting ($d = 1$).
- $m$ is the number of days required to reach maturity.
- $HU$ is the number of heat units accumulated on a given day (heat units).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| 5:1.1.1 Daily heat units | $HU = \overline{T}_{\text{av}} - T_{\text{base}} \qquad \text{when } \overline{T}_{\text{av}} > T_{\text{base}}$ | **Normalized in `pl_nut_demand`**: the increment is divided by `phumat` as it is accumulated, and negative increments are set to `0.` |
| 5:1.1.2 Potential heat units to maturity | $PHU = \sum_{d=1}^{m} HU$ | **Precomputed in `plant_init`** from weather-generator temperatures and `days_mat` when days to maturity are positive, instead of being read from management input |

Daily thermal-time accumulation is evaluated inside [`pl_nut_demand.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L63-L72) for every active, non-dormant plant in the HRU community. The running fraction `phuacc` ($fr_{\text{PHU}}$ on later pages) is the state that all other plant routines read. SWAT+ increments the normalized accumulated heat unit fraction `phuacc` by dividing daily positive $\overline{T}_{\text{av}} - T_{\text{base}}$ (Equation 5:1.1.1) by the plant's maturity heat units `phumat` (and tracks a parallel perennial/tree fraction `phuacc_p`):

```fortran
        !! update accumulated heat units for the plant
        delg = 0.
        if (pcom(j)%plcur(ipl)%phumat > 0.1) then
          delg = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat
          delg_p = (w%tave - pldb(idp)%t_base) / pcom(j)%plcur(ipl)%phumat_p
        end if
        if (delg < 0.) delg = 0.
        if (delg_p < 0.) delg_p = 0.
        pcom(j)%plcur(ipl)%phuacc = pcom(j)%plcur(ipl)%phuacc + delg
        pcom(j)%plcur(ipl)%phuacc_p = pcom(j)%plcur(ipl)%phuacc_p + delg_p
```

Unlike SWAT 2009, SWAT+ computes plant `phumat` during initialization (`plant_init`) from weather-generator daily temperature normals and database `days_mat` whenever days to maturity are positive, rather than reading `PHU` strictly from management inputs.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $\overline{T}_{\text{av}}$ ($^{\circ}\text{C}$) | `w%tave` | Daily HRU mean air temperature; see [Chapter 1:1](../../../section-1-climate/chapter-1-1-energy/README.md) |
| $PHU$ (heat units) | `pcom(j)%plcur(ipl)%phumat` | Initialized in `plant_init` from `days_mat` / weather normals or plant schedule |
| $HU$ (heat units) | `w%tave - pldb(idp)%t_base` | Evaluated inside `delg` in `pl_nut_demand`; never stored on its own |

### Changes from SWAT 2009

SWAT+ normalizes daily heat units into `phuacc` inside `pl_nut_demand` (maintaining `phuacc` and `phuacc_p`) and automatically derives default `phumat` from weather-generator monthly temperatures and crop `days_mat` in `plant_init` when management schedules do not prescribe fixed values.

### Related literature

- Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §5:1.1, Eqs. 5:1.1.1–5:1.1.2 (SWAT 2009 numbering). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf)
- Barnard, J.D. 1948. Heat units as a measure of canning crop maturity. The Canner 106:28.
- Boswell, V.G. 1926. The influence of temperature upon the growth and yield of garden peas. Proc. Amer. Soc. Hort. Sci. 23:162-168.
- Boswell, V.G. 1929. Factors influencing yield and quality of peas—Biophysical and biochemical studies. Maryland Agr. Exp. Sta. Bul. 306.
- Magoon, C.A. and C.W. Culpepper. 1932. Response of sweet corn to varying temperatures from time of planting to canning maturity. U.S.D.A. tech. Bull. 312.
- Phillips, E.E. 1950. Heat summation theory as applied to canning crops. The
