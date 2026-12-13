# Aquifer salt fluxes and state variables

Aquifer salt output is written for each standard aquifer at daily, monthly, yearly, and average annual time steps. A period is active when the model has aquifers (`sp_ob%aqu > 0`), `cs_db%num_salts > 0`, and the [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) `aqu_salt` flag (`pco%salt_aqu%d`, `%m`, `%y`, or `%a`) is `y`. Output begins after skipped years (`time%yrs > pco%nyskip`), ignores `pco%day_print` and `pco%int_day`, and does not log opened filenames to `files_out.out`. [Daily file setup](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L345-L372), [monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L375-L402), [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L405-L432), [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L435-L462), [reporting gate](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L443), [aquifer output loop](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L563-L567), [data writes](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L35-L197)

* aquifer\_salt\_day.txt
* aquifer\_salt\_day.csv
* aquifer\_salt\_mon.txt
* aquifer\_salt\_mon.csv
* aquifer\_salt\_yr.txt
* aquifer\_salt\_yr.csv
* aquifer\_salt\_aa.txt
* aquifer\_salt\_aa.csv

A `.csv` copy is written only when `pco%csvout == "y"`. [CSV condition](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L365-L368)

* Each `.txt` file starts with the basin name and `prog`, a title line, a 9-line definitions legend, and the column-name row (`format 4i6,2i8,500e18.7`). Unlike the `.txt` preamble, each `.csv` file emits only the 1-line `bsn%name, prog` banner, a single `conc = mg/L; other = kg` line, and the column-name row. [TXT preamble](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L348-L364), [CSV preamble](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L365-L368), [Format](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L194)
* Every data row begins with six values: `jday`, `mon`, `day`, `yr`, `unit`, and `gis_id`. Then it holds seven groups of values in the order `gw`, `rchg`, `seep`, `irr`, `div`, `mass`, `conc`. Each group lists all `cs_db%num_salts` salts before the next group starts. The row ends with one `dssl_total` value. [Data row](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L36-L44)
* The column-name row is the fixed header record `salt_hdr_aqu`. It names eight salt columns in each group, in the order `so4`, `ca`, `mg`, `na`, `k`, `cl`, `co3`, `hco3`, for example `gw_so4` to `gw_hco3`. [Header record](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_aquifer.f90#L36-L100)
* The `dssl` value in each row is the first salt's `diss`, `salt(1)%diss`; the header names it `dssl_total` and the legend names it `dssl`. [Data](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L44), [Header](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_aquifer.f90#L99)
* In all four CSV periods, the unit line reads `conc = mg/L; other = kg`, whereas the `.txt` legends report `conc` in `g/m3` (numerically equal to `mg/L`) and label `_aa` flux and `dssl` lines as `kg/yr`. [Daily CSV heading](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L368), [Average annual CSV heading](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L458)

| Field | Description | Type | Unit |
| --- | --- | --- | --- |
| [jday](aquifer-salt/jday.md) | Julian day | integer | n/a |
| [mon](aquifer-salt/mon.md) | Month | integer | n/a |
| [day](aquifer-salt/day.md) | Day of the month | integer | n/a |
| [yr](aquifer-salt/yr.md) | Calendar year | integer | n/a |
| [unit](aquifer-salt/unit.md) | Aquifer number | integer | n/a |
| [gis\_id](aquifer-salt/gis_id.md) | GIS ID of the aquifer | integer | n/a |
| [gw\_so4 to gw\_hco3](aquifer-salt/gw.md) | Salt mass in groundwater discharge (aquifer --> stream) | real | kg |
| [rchg\_so4 to rchg\_hco3](aquifer-salt/rchg.md) | Salt mass in groundwater recharge (soil --> aquifer) | real | kg |
| [seep\_so4 to seep\_hco3](aquifer-salt/seep.md) | Salt mass in groundwater seepage (aquifer --> deep) | real | kg |
| [irr\_so4 to irr\_hco3](aquifer-salt/irr.md) | Groundwater irrigation salt diagnostic (zero on this revision) | real | kg |
| [div\_so4 to div\_hco3](aquifer-salt/div.md) | Diversion salt diagnostic (zero on this revision) | real | kg |
| [mass\_so4 to mass\_hco3](aquifer-salt/mass.md) | Salt mass stored in aquifer | real | kg |
| [conc\_so4 to conc\_hco3](aquifer-salt/conc.md) | Salt concentration in groundwater | real | g/m3 |
| [dssl\_total](aquifer-salt/dssl.md) | Net dissolved salt change from aquifer mineral chemistry | real | kg |

## Daily aquifer calculations

- **1-D aquifer execution and initialization.** The 1-D aquifer controller `aqu_1d_control` executes only when `ob(icmd)%dfn_tot == 0`; aquifers replaced by GWFlow cells skip this routine and leave `asaltb_d` at zero. Initial aquifer salt storage initializes from `aqu_d(iaq)%stor` (set from the aquifer's own `dep_bot`, `dep_wt` and `spyld` in `aqu_initial`), and `aqu_read_init_cs` looks up salt initialization by object index `aqu_init_dat_c_cs(iaq)%salt` rather than matching the aquifer's `aqu_ini` name. [Aquifer dispatch](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/command.f90#L302-L305), [Storage depth initialization](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_initial.f90#L172-L174), [Initial salt lookup](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_read_init_cs.f90#L74-L128)
- **Mineral chemistry ordering.** `salt_chem_aqu` runs before daily salt recharge `obcs(icmd)%hin(1)%salt` is added, unconditionally reads all eight ions (`1`–`8`), and sets `dssl_total` (`asaltb_d(iaq)%salt(1)%diss`) to the signed net change in dissolved aquifer salt across all configured ions:

$$
\Delta M_{\text{diss}} = M_{\text{after}} - M_{\text{before}}
$$

where $\Delta M_{\text{diss}}$ is `dssl_total` (`kg`), $M_{\text{before}}$ is total dissolved aquifer salt before mineral equilibrium (`kg`), and $M_{\text{after}}$ is total dissolved aquifer salt after equilibrium (`kg`). [Chemistry call order](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_1d_control.f90#L81-L83), [Eight-ion assumption](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_chem_aqu.f90#L106-L121), [Dissolution assignment](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/salt_chem_aqu.f90#L264)
- **Recharge, concentration, discharge, and seepage.** After adding `rchg` (`obcs(icmd)%hin(1)%salt`), the controller computes groundwater volume $V_{\text{gw}}$ from post-water-balance storage depth, evaluates intermediate concentration $C_m$, and sequentially removes discharge (`gw`, capped at available mass) and deep seepage (`seep`, capped at remaining mass) before updating final stored `mass` and `conc`:

$$
V_{\text{gw}} = \frac{S}{1000} \times (A_{\text{ha}} \times 10000), \qquad C_m = \frac{1000 \, M_m}{V_{\text{gw}}} \quad (V_{\text{gw}} > 0)
$$

where $V_{\text{gw}}$ is aquifer groundwater volume (`m3`), $S$ is aquifer storage depth `aqu_d(iaq)%stor` (`mm`), $A_{\text{ha}}$ is aquifer area (`ha`), $M_m$ is stored mass of salt $m$ (`kg`), and $C_m$ is concentration (`g/m3`). Discharge and seepage masses are computed sequentially:

$$
M_{\text{gw},m} = \min\!\left(M_m, \; \frac{C_m \, V_{\text{flo}}}{1000}\right), \qquad M_{\text{seep},m} = \min\!\left(M_m - M_{\text{gw},m}, \; \frac{C_m \, V_{\text{seep}}}{1000}\right)
$$

where $M_{\text{gw},m}$ is groundwater discharge salt (`kg`), $M_{\text{seep},m}$ is deep seepage salt (`kg`), $V_{\text{flo}}$ is groundwater discharge volume (`m3`), and $V_{\text{seep}}$ is deep seepage volume (`m3`). [Recharge, discharge, and seepage](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_1d_control.f90#L179-L223)
- **Always-zero irrigation and diversion groups.** On this revision, `irr_*` remains zero because the `salt_irrig` call in water allocation is commented out and `gwflow_pump_allo` is never called, while `div_*` has no writer anywhere in the source and remains zero. [Commented salt irrigation call](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/wallo_pou_deliv.f90#L69-L72)

## Reporting differences

* The `.txt` title ends in `daily`, `monthly`, `yearly`, or `average annual`. [Titles](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L350)
* In the monthly and yearly `.txt` legends, `mass` and `conc` end with `(averaged over month)` or `(averaged over year)`. In the average annual legend they end with `(averaged over years)`. [Monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L390-L391), [yearly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L420-L421), [average annual](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L450-L451)
* In the average annual `.txt` legend, `gw`, `rchg`, `seep`, `irr`, `div`, and `dssl` give the unit `kg/yr`; `mass` stays `kg` and `conc` stays `g/m3`. [Average annual legend](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/header_salt.f90#L445-L452)
* **Partial months and active-day divisors.** `aqu_salt_output` transfers monthly accumulators to yearly totals only when `time%end_mo == 1`, so any trailing partial month is omitted from `_yr` and `_aa`. Monthly rows divide daily sums of `mass` and `conc` by the calendar month length (`ndays(time%mo + 1) - ndays(time%mo)`), and yearly rows divide them by `time%day_end_yr`, which overstates active days in a partial first period when `time%day_start > 1`. [Monthly](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L72-L76), [month transfer](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L101-L129)
* **Average-annual (`_aa`) scaling defects.** At `time%end_yr == 1`, `asaltb_a` adds `asaltb_y` *before* `asaltb_y` divides `mass` and `conc` by `time%day_end_yr`, and at `time%end_sim == 1` only the seven ion groups are divided by `time%nbyr` (total simulation years, not printed years `time%yrs_prt` when `pco%nyskip > 0`, and `_a` is not zeroed afterward). Consequently:
  1. `mass_*` and `conc_*` in `aquifer_salt_aa` are daily sums per configured year (~365 times larger than average-annual daily means), despite the legend saying `(averaged over years)`.
  2. `dssl_total` (`asaltb_a%salt(1)%diss`) is **not** divided by `time%nbyr`, remaining cumulative `kg` across complete months despite the `.txt` legend unit `kg/yr`. [Average annual calculation](https://github.com/swat-model/swatplus/blob/9ad57fee5ef9aedf46cbf103cb8faa69d4e34f41/src/aqu_salt_output.f90#L120-L180)

[Back to the Salt Outputs index](README.md).
