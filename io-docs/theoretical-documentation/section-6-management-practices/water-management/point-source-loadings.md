# Point Source Loadings

A point source supplies water and constituent loads at a specified location in the watershed—for example, a wastewater treatment discharge or a measured boundary inflow. The source injects a prescribed hydrograph, and receiving objects combine it with other upstream inflows before simulating transport and transformation.

A daily record specifies one day's volume and loads directly. A monthly or yearly record can specify a representative daily value applied throughout that period, while a constant export-coefficient source supplies the same quantities each day. When preparing representative daily values from period totals, divide each period total by the number of days it represents:

$$
X_{\text{day}} = \frac{X_{\text{period}}}{N}
$$

where:

* $X_{\text{day}}$ is the representative daily water volume or constituent load ($\text{m}^3$/day, metric tons/day for sediment, or constituent mass/day),
* $X_{\text{period}}$ is the corresponding period total ($\text{m}^3$, metric tons, or constituent mass), and
* $N$ is the length of the averaging period (days).

A source can split its discharge among several receiving objects. Each connection passes a fraction of the selected source hydrograph, and each receiver sums its incoming contributions:

$$
X_{\text{in}} = \sum_i f_i X_i
$$

where:

* $X_{\text{in}}$ is the combined daily water volume or constituent load entering the receiver ($\text{m}^3$/day, metric tons/day, or constituent mass/day),
* $X_i$ is the daily volume or load from upstream connection $i$ (in the same daily units), and
* $f_i$ is the connection fraction for upstream link $i$ (dimensionless).

### Source Code Implementation

| Process | Equation | Relationship to current SWAT+ code |
| --- | --- | --- |
| Representative daily load $X_{\text{day}}$ | Unnumbered | Not implemented; [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L336-L347) reuses supplied monthly/yearly values directly each day, so period totals must be converted beforehand. |
| Receiving-object load sum $X_{\text{in}}$ | Unnumbered | Direct for non-HRU receivers in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L185-L188) and [`command.f90#L206-L210`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L206-L210); HRU receivers route total recall inflow to surface run-on (`#L176-L182`). |
| Negative daily recall diversion | Code-only safeguard | When daily recall `flo < 0`, [`command.f90#L330-L332`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L330-L332) invokes [`recall_nut.f90#L21-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_nut.f90#L21-L38) (and `recall_salt`/`recall_cs` when enabled) to remove mass only if channel storage exceeds `10.` m³. |
| Delivery-ratio scaling | SWAT+ addition | `dr` objects multiply incoming organic-mineral loads in [`command.f90#L360-L366`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L360-L366); routing-unit elements compute or apply delivery ratios in [`dr_ru.f90#L20-L38`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dr_ru.f90#L20-L38) and [`ru_control.f90#L92-L106`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L92-L106). |

#### Record selection, delivery, and constituent paths

[`hyd_connect.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L160-L168) loads `recall.con` and `exco.con`. Standalone export-coefficient objects are initialized once at startup ([`exco_read_om.f90#L67-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_om.f90#L67-L84)) and are excluded from the daily command chain ([`hyd_connect.f90#L515-L525`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L515-L525)). [`recall_read.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L163-L172) loads daily, monthly, and yearly recall slots, and [`command.f90#L320-L350`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L320-L350) assigns the active day's hydrograph:

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L336-L350)

```fortran
              case (2)    !monthly
                if (time%yrc >= recall(irec)%start_yr .and. time%yrc <= recall(irec)%end_yr) then
                    ob(icmd)%hd(1) = recall(irec)%hd(time%mo,time%yrs)
                else
                    ob(icmd)%hd(1) = hz
                end if
              case (3)    !yearly
                if (time%yrc >= recall(irec)%start_yr .or. time%yrc <= recall(irec)%end_yr) then
                  ob(icmd)%hd(1) = recall(irec)%hd(1,time%yrs)
                else
                  ob(icmd)%hd(1) = hz
                end if
              !case (4)    !average annual
              !  ob(icmd)%hd(1) = recall(irec)%hd(1,1)
              end select
```

Receiving non-HRU objects accumulate fractional incoming organic-mineral hydrographs in [`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L185-L188) (and enabled constituents at [`#L206-L210`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L206-L210)):

[`command.f90`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L185-L188)

```fortran
              ! all objects other than hru's
              ! fraction of organics
              ht1 = frac_in * ob(iob)%hd(ihyd)
              ob(icmd)%hin = ob(icmd)%hin + ht1
```

Recall dispatch invokes `recall_salt` ([`recall_salt.f90#L31-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_salt.f90#L31-L47), [`#L82-L114`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_salt.f90#L82-L114)) and `recall_cs` ([`recall_cs.f90#L31-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_cs.f90#L31-L47), [`#L74-L97`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_cs.f90#L74-L97)) when active ([`command.f90#L354-L356`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L354-L356)).

Multiple suspected defects in these paths are recorded in [MODEL_ISSUES.md](../../../../MODEL_ISSUES.md): subdaily `typ = 0` recall reads no payload and writes index `0` ([`recall_read.f90#L45-L47`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L45-L47), [`#L149-L161`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L149-L161)); `recall_read` runs before `exco_db_read` ([`main.f90.in#L46-L48`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L46-L48)) and `case (4)` is commented out ([`command.f90#L348-L349`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L348-L349)); yearly `typ = 3` branches in `command`, `recall_salt`, and `recall_cs` join year bounds with `.or.` instead of `.and.`; salt and generic constituent readers allocate only types `1–3` ([`recall_read_salt.f90#L196-L202`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_salt.f90#L196-L202), [`recall_read_cs.f90#L195-L201`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_cs.f90#L195-L201)) while dispatch reads slot `1` for type `4`; the pesticide recall reader writes payloads into `recall(i)%hd` ([`recall_read.f90#L242-L265`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L242-L265)) and neither pesticide, pathogen, nor heavy-metal recall has daily dispatch; and `command` `case ("dr")` passes `idr = ob(iob)%props` (the last incoming object's `props`) instead of `ob(icmd)%props` into [`constit_hyd_mult.f90#L19-L37`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/constit_hyd_mult.f90#L19-L37).

#### Input parameter mapping

| Term or result | Source-code value | Origin |
| --- | --- | --- |
| Recall time resolution and hydrograph data | `recall(irec)%typ`, `recall(irec)%filename`, `hd` slots | Input ([type](../../../introduction-1/point-sources-and-inlets/recall.rec/type.md), [fname](../../../introduction-1/point-sources-and-inlets/recall.rec/fname.md), [filename.rec](../../../introduction-1/point-sources-and-inlets/filename.rec/README.md)) via [`hydrograph_module.f90#L31-L50`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L31-L50) |
| Salt and generic constituent recall series | `salt_recall` and `cs_recall` hydrographs | Input ([salt_recall.rec](../../../introduction-1/point-sources-and-inlets/salt_recall.rec/README.md), [cs_recall.rec](../../../introduction-1/point-sources-and-inlets/cs_recall.rec/README.md)) |
| Fixed organic-mineral export coefficients | `exco` and `exco_om` initial hydrograph | Input ([exco.exc](../../../introduction-1/point-sources-and-inlets/exco.exc/README.md), [exco_om.exc](../../../introduction-1/point-sources-and-inlets/exco_om.exc/README.md)) via [`exco_read_om.f90#L67-L84`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_om.f90#L67-L84) |
| Export-coefficient constituent slots | `exco_pest`, `exco_path`, `exco_salt`, `exco_hmet` | Input ([exco_pest.exc](../../../introduction-1/point-sources-and-inlets/exco_pest.exc/README.md), [exco_path.exc](../../../introduction-1/point-sources-and-inlets/exco_path.exc/README.md), [exco_salt.exc](../../../introduction-1/point-sources-and-inlets/exco_salt.exc/README.md), [exco_hmet.exc](../../../introduction-1/point-sources-and-inlets/exco_hmet.exc/README.md)) via [`exco_db_read.f90#L56-L60`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_db_read.f90#L56-L60), [`exco_read_pest.f90#L84-L91`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_pest.f90#L84-L91), [`exco_read_path.f90#L85-L92`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_path.f90#L85-L92), [`exco_read_salt.f90#L84-L91`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_salt.f90#L84-L91), [`exco_read_hmet.f90#L85-L92`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_hmet.f90#L85-L92) |
| Receiving-object connections and delivery ratios | `ob(icmd)%hin`, `frac_in`, `delratio` | Input ([connectivity](../../../introduction-1/connectivity/README.md), [delratio.del](../../../introduction-1/routing-units/delratio.del/README.md)) via [`hyd_connect.f90#L373-L382`](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L373-L382) |

### Changes from SWAT 2009

* SWAT 2009 used watershed configuration commands (rechour, recday, recmon, recyear, and reccnst) to load point-source time series and constant discharges directly into the channel network.
* SWAT+ defines point sources and inlets as recall and export-coefficient objects linked to receiving objects through explicit connection fractions, with optional delivery-ratio scaling.

### Related literature

* Neitsch et al. (2011), Section 6:2.6, p. 379, describes legacy point-source periods and commands in prose (no numbered equations). Included in the [theory references](../../references.md). [SWAT 2009 Theoretical Documentation, p. 379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=406).
* Bieger et al. (2017), *J. Am. Water Resour. Assoc.* 53(1):115–130, describes the spatial representation and connections that underlie SWAT+ object routing (included in the [theory references](../../references.md)). [Introduction to SWAT+](https://doi.org/10.1111/1752-1688.12482).
