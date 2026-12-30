# Fertilizer Application

The fertilizer and manure operations add nitrogen and phosphorus to a hydrologic response unit (HRU). Product composition determines the nutrient mass delivered, while the application method sets the fraction placed in the top soil layer interacting with surface runoff and the remainder placed in the second model layer:

$$
F_{\ell} =
\begin{cases}
s\,F, & \ell = 1,\\
(1 - s)\,F, & \ell = 2.
\end{cases} \qquad \text{6:1.7.1}
$$

where:

* $F_{\ell}$ is the product mass applied to soil layer $\ell$ (kg/ha),
* $\ell$ is the soil layer index (1 for the surface layer, normally the top 10 mm, and 2 for the layer immediately below),
* $s$ is the surface placement fraction (dimensionless), and
* $F$ is the total application rate (kg/ha).

### Mineral and Organic Nutrient Additions

Mineral nitrogen enters each layer as nitrate and ammonium, and mineral phosphorus enters the labile phosphorus pool:

$$
N_{\text{nitrate}} = F_{\ell}\,f_{\text{minN}}\,(1 - a) \qquad \text{6:1.7.2}
$$

where:

* $N_{\text{nitrate}}$ is the nitrate added to layer $\ell$ (kg N/ha),
* $F_{\ell}$ is the product mass applied to layer $\ell$ (kg/ha),
* $f_{\text{minN}}$ is the mineral nitrogen mass fraction of the product (dimensionless), and
* $a$ is the ammonium fraction of mineral nitrogen (dimensionless).

$$
N_{\text{ammonium}} = F_{\ell}\,f_{\text{minN}}\,a \qquad \text{6:1.7.3}
$$

where:

* $N_{\text{ammonium}}$ is the ammonium added to layer $\ell$ (kg N/ha),
* $F_{\ell}$ is the product mass applied to layer $\ell$ (kg/ha),
* $f_{\text{minN}}$ is the mineral nitrogen mass fraction of the product (dimensionless), and
* $a$ is the ammonium fraction of mineral nitrogen (dimensionless).

$$
P_{\text{labile}} = F_{\ell}\,f_{\text{minP}} \qquad \text{6:1.7.4}
$$

where:

* $P_{\text{labile}}$ is the labile phosphorus added to layer $\ell$ (kg P/ha),
* $F_{\ell}$ is the product mass applied to layer $\ell$ (kg/ha), and
* $f_{\text{minP}}$ is the mineral phosphorus mass fraction of the product (dimensionless).

For organic nitrogen and phosphorus, a configurable fresh organic weighting factor replaces the fixed 0.5 split used in SWAT 2009 Equations 6:1.7.3, 6:1.7.4, 6:1.7.6, and 6:1.7.7. The nominal fresh and humus shares are:

$$
X_{\text{fresh}} = r\,F_{\ell}\,f_{\text{org},X} \qquad \text{6:1.7.5}
$$

where:

* $X_{\text{fresh}}$ is the nominal fresh organic addition of nutrient $X$ (N or P) to layer $\ell$ (kg/ha),
* $r$ is the fresh organic weighting factor (dimensionless),
* $F_{\ell}$ is the product mass applied to layer $\ell$ (kg/ha), and
* $f_{\text{org},X}$ is the organic mass fraction of nutrient $X$ in the product (dimensionless).

$$
X_{\text{humus}} = (1 - r)\,F_{\ell}\,f_{\text{org},X} \qquad \text{6:1.7.6}
$$

where:

* $X_{\text{humus}}$ is the nominal humus addition of nutrient $X$ (N or P) to layer $\ell$ (kg/ha),
* $r$ is the fresh organic weighting factor (dimensionless),
* $F_{\ell}$ is the product mass applied to layer $\ell$ (kg/ha), and
* $f_{\text{org},X}$ is the organic mass fraction of nutrient $X$ in the product (dimensionless).

The specific receiving organic pools depend on the active carbon-cycling option and whether the product uses the fertilizer or manure composition database.

### Manure Water Addition

A manure application also adds the liquid water associated with its dry-matter mass:

$$
W_{\ell} = k\,F_{\ell}\,\frac{w}{1 - w} \qquad \text{6:1.7.7}
$$

where:

* $W_{\ell}$ is the water depth added to soil layer $\ell$ (mm),
* $k$ is the unit conversion factor ($10^{-4}\ \text{mm per kg/ha}$),
* $F_{\ell}$ is the dry manure mass applied to layer $\ell$ (kg/ha), and
* $w$ is the water mass fraction of wet manure (dimensionless, $w < 1$).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Layer placement | 6:1.7.1 | Direct in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L73-L78) and [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L82). |
| Mineral N and P additions | 6:1.7.2–6:1.7.4 | Direct per receiving layer (SWAT 2009 Eqs. 6:1.7.1, 6:1.7.2, and 6:1.7.5) in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L80-L86) and [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L84-L85), [`#L167-L171`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L167-L171). |
| Organic N and P partitioning | 6:1.7.5–6:1.7.6 | Modified from SWAT 2009 Eqs. 6:1.7.3–6:1.7.4 and 6:1.7.6–6:1.7.7 using `rtof`, with carbon-mode pool bugs noted below ([`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L88-L131), [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L87-L142)). |
| Manure water addition | 6:1.7.7 | Direct in [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L82); unguarded if `frac_water == 1.`. |

#### Dispatch and routine excerpts

[`mgt_operatn.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_operatn.f90#L46-L85), [`read_mgtops.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/read_mgtops.f90#L107-L141), and [`mgt_sched.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L375-L414) dispatch scheduled `fert` and `manu` operations; [`actions.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/actions.f90#L366-L416) handles decision-table `fertilize` and `manure` actions (ignoring explicit target HRUs other than `ihru`).

[`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L73-L92)

```fortran
      do l = 1, 2
        if (l == 1) then
          fr_ly = chemapp_db(fertop)%surf_frac
        else
          fr_ly = 1. - chemapp_db(fertop)%surf_frac
        endif

        !! add mineral n and p for all methods
        soil1(j)%mn(l)%no3 = soil1(j)%mn(l)%no3 + fr_ly * frt_kg *          &
                       (1. - fertdb(ifrt)%fnh3n) * fertdb(ifrt)%fminn
        soil1(j)%mn(l)%nh4 = soil1(j)%mn(l)%nh4 + fr_ly * frt_kg *          &
                       fertdb(ifrt)%fnh3n * fertdb(ifrt)%fminn
        soil1(j)%mp(l)%lab = soil1(j)%mp(l)%lab + fr_ly * frt_kg *          &
                       fertdb(ifrt)%fminp

        !! add total organic n and p for all methods
        soil1(j)%tot(l)%n = soil1(j)%tot(l)%n + rtof * fr_ly * frt_kg *     &
                       fertdb(ifrt)%forgn
        soil1(j)%tot(l)%p = soil1(j)%tot(l)%p + rtof * fr_ly * frt_kg *     &
                       fertdb(ifrt)%forgp
```

[`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L67-L85)

```fortran
      frac_solids = (1. - manure_om(ifrt)%frac_water)
      liq_manure_kg = frt_kg/(frac_solids) - frt_kg
      liq_manure_mm = liq_manure_kg * .0001 !this results in mm/ha units

      do l = 1, 2
        fr_ly = 0.
        if (l == 1) then
          fr_ly = surf_frac
        else
          fr_ly = 1. - surf_frac
        endif

        fr_mass = fr_ly * frt_kg ! mass of applied manure in kg/ha to the soil layer

        ! soil(j)%phys(l)%st = soil(j)%phys(l)%st + fr_ly * frt_kg / 10.
        soil(j)%phys(l)%st = soil(j)%phys(l)%st + fr_ly * liq_manure_mm

        soil1(j)%mn(l)%no3 = soil1(j)%mn(l)%no3 + fr_mass *          &
            (1. - manure_om(ifrt)%fnh3n) * manure_om(ifrt)%fminn
```

#### Source-code discrepancies and alternate paths

The following suspected defects are logged in [Model issues](../../../../MODEL_ISSUES.md):

* **Static-carbon fertilizer P:** [`pl_fert.f90#L106-L107`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L106-L107) initializes `hact(l)%p` from `hsta(l)%p`, overwriting prior active humus P.
* **SWAT-C (`cswat == 2`) fertilizer and manure partitioning:** [`pl_fert.f90#L59`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L59) divides organic C mass (`kg C/ha`) by nutrient fractions (`fminn + forgn + 1.e-5`); [`#L114-L125`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L114-L125) applies `1. - rtof` to both slow humus and metabolic/structural litter (total `2(1 - rtof)`). [`pl_manure.f90#L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L114) and [`#L137-L142`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L137-L142) double-count organic N (`(2 - rtof)`) and multiply `org_c` (`kg C/ha`) by `forgn` instead of `fr_mass` when computing `meta_n`. Both routines clamp `meta_fr` to `[0.01, 0.7]`.
* **Manure lookup and water guard:** Callers pass the `manure_db` row index straight into `manure_om` without resolving `iorg_min` ([`manure_db_read.f90#L51-L57`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_db_read.f90#L51-L57), [`manure_orgmin_read.f90#L46-L52`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/manure_orgmin_read.f90#L46-L52)), and `frac_water == 1.` divides by zero at [`pl_manure.f90#L68`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L68).
* **Standing water, salts, and constituents:** Scheduled `fert` calls [`pl_fert_wet.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert_wet.f90#L62-L77) whenever `wet(j)%flo > 0.` (decision-table `fertilize` also requires `surf_frac == 1`); `pl_fert_wet` updates pond pools only under `cswat == 2` while logging summary totals in all modes. Dry-field `fert` comments out `salt_fert` and `cs_fert` ([`mgt_sched.f90#L392-L393`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mgt_sched.f90#L392-L393)); manure calls both, gated on `iorg_min > 1` ([`salt_fert.f90#L29`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/salt_fert.f90#L29), [`cs_fert.f90#L28`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cs_fert.f90#L28)), and `cs_fert` writes both layers' shares into layer 1 ([`cs_fert.f90#L45-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/cs_fert.f90#L45-L47)). Manure allocation ([`mallo_control.f90#L25-L64`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/mallo_control.f90#L25-L64)) calls `pl_fert` and has source-zero indexing and inverted storage checks.

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| $F$ | `frt_kg` | Schedule `op_data3` or decision-table `const` |
| $F_{\ell}$ | `fr_ly * frt_kg` (`fr_mass`) | Computed in [`pl_fert.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_fert.f90#L73-L78) / [`pl_manure.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L71-L79) |
| $s$ | `chemapp_db(fertop)%surf_frac` | [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) in `chem_app.ops` |
| $f_{\text{minN}}, f_{\text{minP}}, a, f_{\text{org},X}$ | `fertdb` or `manure_om` (`fminn`, `fminp`, `fnh3n`, `forgn`, `forgp`) | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $N_{\text{nitrate}}$, $N_{\text{ammonium}}$, $P_{\text{labile}}$ | Additions to `soil1(j)%mn(l)%no3`, `%nh4`, `%mp(l)%lab` | Computed in `pl_fert` / `pl_manure` |
| $X_{\text{fresh}}$, $X_{\text{humus}}$ | Additions to `tot`, `rsd`/`meta`/`str`, `hact`/`hsta`/`hs` | Pool depends on `bsn_cc%cswat` |
| $r$ | `man_coef%rtof` | [rtof](../../../introduction-1/carbon/carbon.bsn/rtof.md) in `carbon.bsn` |
| $W_{\ell}$ | `fr_ly * liq_manure_mm` | Added to `soil(j)%phys(l)%st` in [`pl_manure.f90#L82`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L82) |
| $w$ | `manure_om(ifrt)%frac_water` | Water fraction in [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| $k$ | `0.0001` | Built-in conversion (`mm` per `kg/ha`) in [`pl_manure.f90#L69`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/pl_manure.f90#L69) |

### Changes from SWAT 2009

* Replaces the fixed 0.5 organic nitrogen and phosphorus split (Equations 6:1.7.3–6:1.7.4 and 6:1.7.6–6:1.7.7) with a configurable weighting factor and adds separate manure composition, manure water addition, and ponded-water fertilizer routines.
* Retires the SWAT 2009 bacterial foliage and soil loading equations (Equations 6:1.7.8–6:1.7.14) and the standalone continuous fertilizer operation (§6:1.9); repeated applications use management schedules or decision tables.

Table 6:1-7: SWAT 2009 fertilizer variables mapped to SWAT+ equivalents (replaces legacy Table 6:1-7 image).

| SWAT 2009 variable | SWAT+ field | Origin |
| --- | --- | --- |
| `MONTH/DAY` or `HUSC` (`.mgt`) | `mon`/`day` or `hu_sch` | `management.sch` (`mgt_operatn`) |
| `MGT_OP = 3` (`.mgt`) | `op_typ = fert` / `manu` (or `fertilize` / `manure` action) | `management.sch` or `lum.dtl` |
| `FERT_ID` (`.mgt`) | `op_data1` (or `option`) | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or `manure_db.frt` |
| `FRT_KG` (`.mgt`) | `op_data3` (or `const`) | `management.sch` or `lum.dtl` |
| `FRT_SURFACE` (`.mgt`) | `chemapp_db%surf_frac` | [surf_frac](../../../introduction-1/management-practices/chem_app.ops/surf_frac.md) in `chem_app.ops` |
| `FMINN`, `FMINP`, `FORGN`, `FORGP`, `FNH3N` (`fert.dat`) | `fminn`, `fminp`, `forgn`, `forgp`, `fnh3n` | [fertilizer.frt](../../../introduction-1/databases/fertilizer.frt/README.md) or [manure_om.frt](../../../introduction-1/databases/manure_om.frt/README.md) |
| `BACTPDB`, `BACTLPDB`, `BACTKDDB` (`fert.dat`), `BACT_SWF` (`.bsn`) | Retired in fertilizer/manure paths | Not read by `fert_parm_read` or `pl_fert`/`pl_manure` |

### Related literature

* Neitsch, S. L., J. G. Arnold, J. R. Kiniry, and J. R. Williams. (2011). *Soil and Water Assessment Tool Theoretical Documentation, Version 2009*. Texas Water Resources Institute, Technical Report No. 406, §6:1.7 (Eqs. 6:1.7.1–6:1.7.14, Table 6:1-7, pp. 362–365) and §6:1.9 (pp. 368–369). [Report](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=389)
