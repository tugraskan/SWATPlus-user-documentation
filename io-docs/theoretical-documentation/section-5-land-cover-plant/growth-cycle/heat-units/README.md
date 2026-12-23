# Heat Units

Temperature is one of the primary environmental factors governing plant development. Each plant species has a minimum (base) temperature below which growth ceases, an optimum temperature, and an upper threshold. Above the base temperature, development progresses more rapidly as daily mean temperature increases.

Historical canning-crop studies (Boswell, 1926, 1929; Magoon and Culpepper, 1932; Barnard, 1948; Phillips, 1950) established heat unit summation as a reliable measure linking thermal time to plant maturity. SWAT+ uses a direct summation heat index without an upper high-temperature cutoff:

$$HU = \overline{T}_{\text{av}} - T_{\text{base}} \qquad \text{when } \overline{T}_{\text{av}} > T_{\text{base}} \qquad \text{5:1.1.1}$$

where $HU$ is the heat units accumulated on a given day ($\text{heat units}$), $\overline{T}_{\text{av}}$ is the mean daily air temperature ($^{\circ}\text{C}$), and $T_{\text{base}}$ is the plant's minimum temperature for growth ($^{\circ}\text{C}$).

![Figure 5:1-1: Mean daily temperature recorded for Greenfield, Indiana](../../../../.gitbook/assets/gc1.jpg)

The total heat units required for a plant to reach physiological maturity are termed potential heat units:

$$PHU = \sum_{d=1}^{m} HU \qquad \text{5:1.1.2}$$

where $PHU$ is the potential heat units required for maturity ($\text{heat units}$), $HU$ is the heat units accumulated on day $d$ starting from planting ($d = 1$), and $m$ is the number of days required to reach maturity.

### Source Code Implementation

**Classification: Direct implementation (`pl_nut_demand` normalized heat-unit increment).**

Daily thermal-time accumulation is evaluated inside [`pl_nut_demand.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_nut_demand.f90#L63-L72) for every active, non-dormant plant in the HRU community. SWAT+ increments the normalized accumulated heat unit fraction `phuacc` by dividing daily positive $\overline{T}_{\text{av}} - T_{\text{base}}$ (Equation 5:1.1.1) by the plant's maturity heat units `phumat` (and tracks a parallel perennial/tree fraction `phuacc_p`):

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

Table: SWAT+ input variables that pertain to plant heat unit accumulation.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $T_{\text{base}}$ ($^{\circ}\text{C}$) | `pldb(idp)%t_base` | [tmp\_base](../../../../introduction-1/databases/plants.plt/tmp_base.md) in `plants.plt` |
| $\overline{T}_{\text{av}}$ ($^{\circ}\text{C}$) | `w%tave` | Daily HRU mean air temperature; see [Chapter 1:1](../../../section-1-climate/chapter-1-1-energy/README.md) |
| $PHU$ (heat units) | `pcom(j)%plcur(ipl)%phumat` | Initialized in `plant_init` from `days_mat` / weather normals or plant schedule |
| $fr_{\text{PHU}}$ | `pcom(j)%plcur(ipl)%phuacc` | Cumulative daily thermal fraction updated in `pl_nut_demand` |

### Related literature

Heat unit theory draws on Boswell (1926, 1929), Magoon and Culpepper (1932), Barnard (1948), and Phillips (1950), as implemented in SWAT 2009 (Neitsch et al., 2011).

### Changes from SWAT 2009

SWAT+ normalizes daily heat units into `phuacc` inside `pl_nut_demand` (maintaining `phuacc` and `phuacc_p`) and automatically derives default `phumat` from weather-generator monthly temperatures and crop `days_mat` in `plant_init` when management schedules do not prescribe fixed values.
