# Point Source Loadings

A point source supplies water and constituent loads at a specified location in the watershed. Examples include a wastewater discharge and an inflow measured at the boundary of the modeled area. The source supplies a prescribed hydrograph. Its receiving objects combine it with other inflows before simulating transport and transformation.

A daily record supplies one day's volume and loads. A monthly or yearly record can specify a representative daily volume and loads for that period. A constant hydrograph supplies the same quantities each day. To prepare representative daily values from period totals, divide each total by the number of days it represents.

$$
X_{\text{day}} = \frac{X_{\text{period}}}{N}
$$

where $X_{\text{day}}$ is the representative daily water volume or constituent load (m³/day, metric tonnes/day for sediment, or the constituent amount unit per day), $X_{\text{period}}$ is the corresponding period total (m³, metric tonnes, or the constituent amount unit), and $N$ is the period length (days).

A source can split its discharge among several receiving objects. Each connection passes a fraction of the selected source hydrograph, and each receiver sums its contributions.

$$
X_{\text{in}} = \sum_i f_i X_i
$$

where $X_{\text{in}}$ is the daily water volume or constituent load entering the receiver, $X_i$ is the corresponding daily volume or load from upstream connection $i$ (both in the daily units defined above), $f_i$ is the dimensionless connection fraction, and $i$ indexes incoming connections.

### Source Code Implementation

#### Inputs used in point-source routing

| Input | How SWAT+ uses it |
| --- | --- |
| [Recall type](../../../introduction-1/point-sources-and-inlets/recall.rec/type.md), [file name](../../../introduction-1/point-sources-and-inlets/recall.rec/fname.md), and [hydrograph records](../../../introduction-1/point-sources-and-inlets/filename.rec/README.md) | Select the time resolution and supply water volume, sediment, organic N and P, nitrate, ammonium, nitrite, soluble P, and other water-quality fields. The hydrograph stores volume in m³, sediment in metric tonnes, and nutrient loads in kg of N or P. [hydrograph_module.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hydrograph_module.f90#L31-L50) |
| [Salt recall](../../../introduction-1/point-sources-and-inlets/salt_recall.rec/README.md) and [constituent recall](../../../introduction-1/point-sources-and-inlets/cs_recall.rec/README.md) | Supply separate salt and generic constituent masses by date when the corresponding constituent groups are enabled. [recall_read_salt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_salt.f90#L196-L201), [recall_read_cs.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_cs.f90#L195-L200) |
| [Export coefficients](../../../introduction-1/point-sources-and-inlets/exco.exc/README.md) and [organic-mineral hydrograph](../../../introduction-1/point-sources-and-inlets/exco_om.exc/README.md) | The named organic-mineral row initializes the standalone export-coefficient object's fixed hydrograph. [exco_read_om.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_om.f90#L67-L84) |
| [Pesticides](../../../introduction-1/point-sources-and-inlets/exco_pest.exc/README.md), [pathogens](../../../introduction-1/point-sources-and-inlets/exco_path.exc/README.md), [salts](../../../introduction-1/point-sources-and-inlets/exco_salt.exc/README.md), and [metals](../../../introduction-1/point-sources-and-inlets/exco_hmet.exc/README.md) | Set the enabled constituent slots on standalone export-coefficient objects. [exco_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_db_read.f90#L56-L60), [exco_read_pest.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_pest.f90#L86-L89), [exco_read_path.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_path.f90#L87-L90), [exco_read_salt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_salt.f90#L86-L89), [exco_read_hmet.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_hmet.f90#L87-L90) |
| [Object connectivity](../../../introduction-1/connectivity/README.md) and [delivery ratios](../../../introduction-1/routing-units/delratio.del/README.md) | Connectivity defines each destination, hydrograph type, and fraction. A delivery-ratio object scales an incoming hydrograph using field-specific ratios. [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L373-L382), [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L360-L366) |

#### Record selection and delivery

[recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L163-L172) stores daily records by day of year, monthly records by month, and yearly records in one slot for each simulation year. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L326-L350) uses the selected row as the day's hydrograph. Daily and monthly branches check both year bounds. The yearly branch joins the bounds with OR, so a normal start-to-end interval cannot exclude any year. The type 4 constant organic-mineral dispatch is commented out, and the reader attempts its lookup before the export-coefficient database loads. Subdaily type 0 is a suspected bug because the reader backs up to the current record, then writes using a zero index without reading the payload or incrementing the step. [recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L44-L47), [recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L134-L161), [recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L180-L192), [main.f90.in](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/main.f90.in#L46-L48)

[command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L336-L350) shows the monthly and yearly selection and the commented constant branch.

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

[hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L160-L168) loads the separate `recall.con` and `exco.con` connection files. Standalone export-coefficient objects receive their hydrographs at initialization. Their downstream receivers fetch those hydrographs through their connections each day. [exco_read_om.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_om.f90#L77-L84), [hyd_connect.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/hyd_connect.f90#L515-L525)

[command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L185-L188) shows the receiving-object sum for channels and other non-landscape objects. Landscape receivers take the total from a recall source as surface runon. Enabled constituent hydrographs are accumulated separately. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L176-L181), [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L206-L210)

```fortran
              ! all objects other than hru's
              ! fraction of organics
              ht1 = frac_in * ob(iob)%hd(ihyd)
              ob(icmd)%hin = ob(icmd)%hin + ht1
```

Recall dispatch explicitly loads salt and generic constituent series. Their annual branches also use OR for the year test. Their constant branches refer to slot one, although the readers allocate records only for daily, monthly, and annual types. The pesticide reader allocates a pesticide series but reads the payload into the organic-mineral hydrograph, and neither pesticide nor pathogen time series has a corresponding recall dispatch. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L352-L356), [recall_salt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_salt.f90#L82-L113), [recall_cs.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_cs.f90#L74-L97), [recall_read_salt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_salt.f90#L129-L152), [recall_read_cs.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read_cs.f90#L128-L151), [recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L242-L265)

#### Equation-to-code status

| Equation or behavior | Status | Implementation at 43ce5456 |
| --- | --- | --- |
| Representative daily load, $X_{\text{day}}$ | Not implemented | Monthly and yearly selections reuse the supplied value on each day. Convert period totals before supplying records. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L336-L347) |
| Receiving-object sum, $X_{\text{in}}$ | Direct | Connection fractions scale incoming water volumes and loads before addition. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L185-L188), [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L206-L210) |
| Timed recall and constant export-coefficient objects | SWAT+ addition | Daily and monthly selection works through recall. Suspected bugs affect subdaily and yearly recall; constant organic-mineral recall is inactive. Standalone export-coefficient objects use the fixed hydrograph set at startup. [recall_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_read.f90#L134-L172), [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L320-L350), [exco_read_om.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_read_om.f90#L77-L84) |
| Separate constituent inputs | SWAT+ addition | Recall loads salts and generic constituents through their own readers. Standalone export-coefficient objects have separate pesticide, pathogen, metal, and salt inputs. The incomplete recall paths above are suspected bugs. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L352-L356), [exco_db_read.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/exco_db_read.f90#L56-L60) |
| Negative daily recall flow | Code-only safeguard | The diversion branch removes selected constituent masses from the first connected channel when storage exceeds 10 m³ and caps the removal by available mass. Salt and generic constituent routines apply analogous checks when enabled. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L326-L332), [recall_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_nut.f90#L20-L73), [recall_salt.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_salt.f90#L32-L46), [recall_cs.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_cs.f90#L32-L46) |
| Delivery-ratio adjustment | SWAT+ addition | A delivery-ratio object scales its incoming hydrograph. Routing-unit elements can apply their own delivery ratios, including to export-coefficient elements. [command.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/command.f90#L360-L366), [dr_ru.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/dr_ru.f90#L21-L38), [ru_control.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/ru_control.f90#L92-L105) |

### Changes from SWAT 2009

SWAT 2009 used watershed configuration commands to load time series and constant discharges into the channel network. SWAT+ defines the hydrographs as objects, with explicit connections that carry fractional contributions to receiving objects. See the timing and constituent limitations above for this source revision.

### Related literature

- **Tier A (Primary checked).** Neitsch et al. (2011), §6:2.6, documents legacy point-source periods and commands in prose. The equations above describe daily input preparation and connection bookkeeping. [SWAT 2009 Theoretical Documentation, p. 379](https://swat.tamu.edu/media/99192/swat2009-theory.pdf#page=406), [theory references](../../references.md).
- **Tier D (SWAT+ module paper).** Bieger et al. (2017) describes the spatial representation and connections that underlie SWAT+ object routing. [Introduction to SWAT+](https://doi.org/10.1111/1752-1688.12482), [theory references](../../references.md).
- **Tier E (Code-only safeguard).** The low-storage and available-mass checks for daily diversions come from the pinned implementation. [recall_nut.f90](https://github.com/swat-model/swatplus/blob/43ce5456613df2a4e6910464865557d657c34ff5/src/recall_nut.f90#L23-L33)
