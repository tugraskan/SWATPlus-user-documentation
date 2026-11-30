# Land-use change records

SWAT+ unconditionally opens `lu_change_out.txt` during output initialization; the file has no separate [print.prt](../../introduction-1/simulation-settings/print.prt/README.md) switch, has no units row or CSV counterpart (`csvout` does not apply), and ignores `nyskip`, `day_start`/`day_end`, and `int_day`. Its rows come from the decision-table actions listed below, so it contains only the title and column headings when none of those actions runs. [Output initialization](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/proc_open.f90#L16), [File opener](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_lu_change.f90#L8-L13)

The printed headings are `hru`, `year`, `mon`, `day`, `operation`, `lu_before`, and `lu_after`. The first five values identify the HRU, date, and operation. The last four visible fields depend on the operation. Every action below writes nine visible fields when the space-separated placeholders are read separately. There are no headings for fields 8 and 9. [Header](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/header_lu_change.f90#L10-L12), [Action writes](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L1001-L1253)

| Operation | Fields 6 and 7 under `lu_before` and `lu_after` | Unheaded fields 8 and 9 |
| --- | --- | --- |
| `LU_CHANGE` | Previous and new land-use management names | `0`, `0` |
| `SNOW_CHANGE` | Previous and new snow parameter set names | `0`, `0` |
| `HRU_FRACTION_CHANGE` | Filenames for the updated LSU and routing-unit element tables, in that order | `0`, `0` |
| `P_FACTOR`, `CONTOUR`, `STRIPCROP`, `TERRACE` | `null`, `null` | Previous and new USLE support-practice factor, dimensionless |
| `TILE_INSTALL` | Tile-drain name of the HRU's current `tiledrain` entry, then the name found for the action's `file_pointer` | `0`, `0` |
| `SEPTIC_INSTALL`, `FSTRIP_INSTALL`, `GRASSWW_INSTALL`, `USER_DEF_BMP` | The action's `file_pointer`, then the name found for it in that structure's database (septic, filter strip, grassed waterway, user BMP) | `0`, `0` |
| `GRASSWW_UNINSTALL` | Name of the HRU's current grassed waterway, then `null` | `0`, `0` |

For `HRU_FRACTION_CHANGE`, the writer prints the current value of `j` without assigning it from the action. That row's first value cannot reliably identify the HRUs affected by the update. The two filenames identify the inputs passed to the fraction-update routine. [Fraction change action](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L1001-L1006), [Fraction update inputs](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/hru_fr_change.f90#L1-L133)

On SWAT+ dev each structural action logs names from its own database ([structural action writers](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L1135-L1253)). Three source-reading caveats apply:

- `TILE_INSTALL` logs the HRU's current `tiledrain` index without a range check ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L1151-L1155)).
- In `GRASSWW_INSTALL` the line that stores the found index is commented out, so the index passed to the structure setup and logged is whatever value `istr1` already held ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L1208-L1223)). The logged name, and the waterway installed, may not match `file_pointer`.
- `istr1` is initialized to `0` once per `actions` call rather than before each structural case ([`actions.f90`](https://github.com/swat-model/swatplus/blob/aa4179fea9c9fbb9b00efc38e3d4def3b6a3f715/src/actions.f90#L60)), so an unmatched `file_pointer` in a subsequent structural action during the same call retains the earlier `istr1` value before range clamping. This comes from source reading.

[Back to Management](README.md).
