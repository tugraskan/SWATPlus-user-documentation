# Agent Guidelines: SWAT+ User Documentation Review

This repository contains the GitBook documentation for SWAT+ input and output files under `io-docs/`.

## Review Target (set for every review)

The SWAT+ source and the branches change between reviews. Before editing, settle these with the user, and state them back:

| Value | Meaning |
| ----- | ------- |
| Source commit | Full 40-character SHA that every claim and link refers to (`<sha>`; `<short-sha>` is its first 8 characters) |
| Source branch / version | Where that commit comes from, e.g. a release tag or a development branch (`<source>`) |
| Source checkout | A local SWAT+ clone that contains the commit |
| Docs branch | Branch of this repository to commit to |

Do not take these from earlier commits, existing page links or the logs: they record past reviews.

## Truth Source

- **Match the tools to the target.** Use Tamandua MCP tools before grepping or making assumptions, after confirming the server's index reports `<sha>` (its `provenance` tool). Server names differ between agents. If no server matches, build an index for that source, or read the files at the commit (`git show <sha>:src/<file>`, `git grep <pattern> <sha>`) and say that you did.
- **Do not change the source checkout.** Its `HEAD` may be another commit; read at `<sha>`.
- Useful queries:
  - `file_io`: which routines open, read, rewind, backspace and close an input file.
  - `find_procedure`: reader subroutines, line numbers, local variables and format strings.
  - `describe_type`: derived types, field declarations, initial values and inline source comments.
  - `module_variable`: global state instances and array allocations.
  - `uses` & `writers`: whether an input field is read in calculations, and what assigns it.
- **Check what the code does with a value, not only that it reads it:**
  - Comparisons and `select case` branches: which entered text or numbers actually take each branch.
  - Initial values and fallbacks: what happens for `null`, zero, or a name that matches nothing, and whether any warning can fire.
  - Conversions and overwrites: whether the entered value is replaced, rescaled or copied elsewhere before use.
  - Which object's value is used when two files supply the same quantity.
  - Pointer aliasing, dimensional math, and calibration paths: verify Fortran `pointer` (`=>`) associations before claiming missing writebacks; check unit conversions, threshold magnitudes, and inline unit comments against actual module/output declarations dimensionally rather than trusting comments or prior audit rows; and when checking `cal_parm_select.f90`, verify startup call order (`proc_db` runs before `proc_cal` in `main.f90.in`) and whether any precomputed derived constant read at runtime is actually recomputed after calibration.
  - Allocation, delayed-start, and domain guards: check whether allocations omit `source = 0.`, whether delayed-start skips (such as operational dates) leave precomputed rates or pools zeroed/uninitialized, and whether divisions or fluxes lack `> 0.` denominator guards or lower bounds against negative values.

## Documentation Standards for Input Families (`io-docs/introduction-1/`)

1. **Focus on the Attribute:**
   - **Every column in an input-file table must have its own attribute markdown page.** No field should appear in a table row without a corresponding `.md` file and a link to it. If a page does not yet exist, create one following the standards below.
   - **Fill empty stub pages:** Pages containing only YAML frontmatter, heading, and a `**Code reference:**` line must be completed with physical meaning, units, formulas (where applicable), and any runtime overrides or clamping.
   - **Formulas & Subtle Source-Line Links:** Wherever a parameter enters a calculation, include the concise KaTeX formula and subtly link inline Fortran routine mentions directly to their exact pinned line or line range at `<sha>` (e.g., `` [`smp_bmpfixed.f90`](https://github.com/swat-model/swatplus/blob/<sha>/src/smp_bmpfixed.f90#L56) ``) in the same first pass.
   - **Pages pinned to another commit:** when reviewing them for a new target, recheck each statement and line range before changing the SHA. Do not search-and-replace SHAs.
   - Keep attribute markdown pages concise (1–3 short paragraphs).
   - Define the parameter clearly: physical meaning, units, default value, and valid range.
   - Describe how SWAT+ interprets or converts the value (e.g. volume calculations).
   - Avoid long listings of internal simulation subsystems, architecture details, or irrelevant code.

2. **Fortran Realities & Nuances:**
   - **Unused Fields:** If an attribute is parsed by a reader but never read or evaluated during simulation (`reads=none`), explicitly state:
     `*(Note: In SWAT+ <source> (<short-sha>), this column is parsed into memory but is not used in simulation calculations).*`
   - **Legacy / Historical Pages Removed from Source:** Do **not** keep legacy or historical documentation pages for input files that no longer exist in the target SWAT+ source (`<short-sha>`)—remove those pages, their links, and their `io-docs/SUMMARY.md` entries. However, if an input file or reader *does* exist in the target source code—even if the reader is uncalled or its parsed fields have `reads=none` (e.g., `outside_rcv.wal` / `water_orcv_read.f90`)—**keep** its documentation and clearly note its uncalled/unused status.
   - **Historical Defaults & Ranges:** The Default and Range columns in input tables come from historical sources and match what SWAT+ Editor uses. Keep them even when they differ from Fortran struct initial values (which are usually `0.`). Change them only if they are physically impossible, and flag such cases to the user before editing.
   - **Runtime Overrides:** If a reader enforces runtime fallbacks (e.g., nonpositive values being reset to a hardcoded number rather than the struct default), document this behavior.
   - **Unread Example Tokens:** If shipped example files include extra trailing tokens (e.g., `WEIR` in `wetland.wet`) that list-directed read discards, document them as unread tokens so users are not confused.
   - **Outdated / Misleading Field Names (Editor Rename Candidates):** When an input or SWAT+ Editor column name is clearly outdated or misleading—meaning the label describes a different physical quantity or deprecated behavior than what the target source actually computes (e.g., `chla_co`/`secchi_co` in `nutrients.res` acting as soluble N/P loss rates `nsolr`/`psolr`, or `shp_co1`/`shp_co2` in `hydrology.res` acting as outflow smoothing lags `lag_up`/`lag_down`)—log it in `EDITOR_RENAME_CANDIDATES.md` at the repository root (outside `io-docs/`). Do **not** log ordinary abbreviations or stylistic differences that still mean the same physical quantity (e.g., `area_ps` vs. `psa`, `evap_co` vs. `evrsv`). Include the family, input file, current label, Fortran/calibration identifier, actual behavior with pinned source link, and suggested Editor rename. Name the commit in the row.
   - **Suspected Model Issues:** When the code looks defective (a branch that cannot be reached, a fallback that cannot work, a warning that cannot fire), describe the behavior briefly on the user page and add a row to `MODEL_ISSUES.md` at the repository root. Do not present a suspected defect as intended behavior.
   - **Strong Claims:** Before committing a statement that something has no effect or does not work, try to disprove it: search for other writers and readers, calibration paths and other routines. Say it came from source reading unless a model run confirmed it.

3. **KaTeX & Math Formatting in GitBook:**
   - **Standalone display equations with `where` definitions (modeled on `io-docs/introduction-1/soils/soils.sol/anion_excl.md`):**
     - Place every calculation equation in its own standalone display-math block (`$$...$$` surrounded by blank lines above and below — never inline inside a prose paragraph and never as a raw backticked Fortran assignment).
     - Follow every display equation immediately with a `where ...` clause (a `where ...` sentence for 1–4 symbols, or `where:` with a markdown bullet list for 5+ symbols) defining each symbol, its units, and the input parameter it represents.
     - Reserve inline `$...$` math for standalone symbols, simple bounds/comparisons (e.g. `$\le 10^{-6}$`), or brief unit identities.
   - **Never put underscores inside `\text{...}`** (e.g., do not write `\text{wet_ob}`). GitBook's markdown parser unescapes `\_` to `_`, causing KaTeX to fail with `'_' allowed only in math mode`.
   - **Avoid unbraced subscripts after punctuation/braces in inline `$...$` math:** Never write `}_2`, `}_l`, etc. inside inline `$...$` (e.g., use `\text{FC}_{l}` instead of `\text{FC}_l`, and plain text for prose units like `` `mm H2O/mm soil` `` instead of `$\text{mm H}_2\text{O/mm soil}$`). Unbraced `}_<alnum>` acts as a CommonMark/GFM opening italic `_` and breaks inline math rendering when paired with another `_` in the same paragraph.
   - Use clean, standard mathematical symbols (`$$V_{\text{evol}} = \text{area} \times \text{depth} \times 10$$` or `$$x_1 = b^2 + 4c(1 - V/V_{\text{pvol}})$$`) and define every symbol in the `where ...` clause below the equation.

4. **Table & Link Integrity:**
   - Every column in an input table must link to a valid local markdown page (`[field](field.md)`).
   - Ensure foreign-key pointers to other files (e.g., `initial.res`, `nutrients.res`, `res_rel.dtl`) link to real, existing paths without placeholder filenames like `untitled.md`.
   - Use clean Markdown tables rather than raw HTML `<table>` markup.
   - Keep both table cells and YAML `description:` frontmatter free of invisible Unicode characters (such as zero-width spaces `\u200b`) and `&#x20;` entities.
   - Register any newly added input files or attribute pages in `io-docs/SUMMARY.md`.

## Documentation Standards for Output Families (`io-docs/swat+-output-files/`)

1. **Source-First File Inventory:**
   - Search `<sha>` for every file opened (`open_output_file`, `open (`) and logged (`write (9000`) across the family's `header_*.f90`, `output_*_init.f90`, and writer routines, then verify call reachability from `proc_open.f90` and `command.f90`.
   - Document outputs present at `<sha>` even if missing from existing docs.
   - If a file is opened and has a header written, but its data writer is uncalled or commented out, keep the page, explicitly state its header-only or dormant status, and log suspected defects in `MODEL_ISSUES.md`.
   - Keep `io-docs/swat+-output-files/output-family-index.md` and `io-docs/SUMMARY.md` in sync.

2. **Trace Printed Values End-to-End (Not Only `write` Statements):**
   - Trace actual assignments (`writers` or `git grep`) to every field of the printed derived types, and inspect any overloaded `+`, `*`, or `/` operators used in monthly, yearly, and `_aa` aggregation.
   - Explicitly document unpopulated structs, always-zero columns, unincremented `_aa` accumulators, and unit or scaling mismatches rather than inferring behavior from headers or `write` statements alone.

3. **Verify `print.prt` Timing, Gating, and Aggregation:**
   - Check every guard around each writer: `print.prt` `d`/`m`/`y`/`a` flags, `pco%nyskip`, `pco%day_print` / `pco%int_day`, `time%end_mo == 1` partial-month behavior at simulation end, `time%end_yr == 1`, `time%end_sim == 1`, `pco%csvout`, `pco%use_obj_lbls`, and cross-file switches or prerequisites (such as `codes.bsn`, `carbon.bsn`, or object-count guards).
   - Clearly distinguish `_aa` time averages (including the exact divisor: `time%yrs_prt`, `max(yrs_prt, 1.0)`, or `yrs_prt_int`) from end-of-simulation snapshots and uncalled legacy slots.

4. **TXT vs CSV Parity, Tables, and Link Verification:**
   - Compare `.txt` and `.csv` outputs side by side (header row, units row presence or mismatch, column order/count, and list-directed formatting).
   - Convert legacy raw HTML `<table>` blocks to Markdown tables, and follow the same KaTeX, YAML frontmatter, and `#L` pinning rules as Input Families.
   - Recheck every prose claim and linked `#L` target line against `<sha>` even when `tools/check_docs.py` already passes (`badUrls=0`, `badLines=0`).

5. **Optional Runtime Verification (Scratch Runs):**
   - When a compiled `<sha>` binary and small test project are available, run short scratch tests (e.g., 1–2 full years plus a partial-year run and alternate mode switches when relevant) with `csvout = y` and the family's `print.prt` rows enabled, then run `python tools/check_output_run.py <run_dir>` to spot header/units/data column mismatches, header-only files, all-zero outputs/columns, and `_aa`-zero-while-`_yr`-nonzero bugs.
   - Mark issues verified by runtime execution as `confirmed by run` in `MODEL_ISSUES.md`.

## Workflow & Git Conventions

- **Branch:** Work on and commit to the docs branch settled for this review.
- **Shared Folder / Parallel Worktree:** If the checkout has uncommitted work or another tool is using it, add a separate worktree (`git worktree add <path> <docs branch>`) instead of switching branches. Fetch first and fast-forward. When multiple sessions share one worktree, check `git diff --cached --name-only` before staging and commit explicit file paths with `git commit --only -- <files>` (never `git add -A` or `git add .`) so a sibling session's staged files are never swept into your commit.
- **Iteration Cadence (Single-Pass, Token-Efficient):** Review and update family-by-family:
  1. Scope discovery strictly to `io-docs/introduction-1/<family>/` or `io-docs/swat+-output-files/<family>/` and the matching slice of `io-docs/SUMMARY.md`; avoid dumping whole-repo listings or full file batches into context.
  2. Batch Tamandua queries (`file_io` -> `describe_type` + `uses` -> targeted `writers`/`find_procedure`) to gather unused fields, runtime overrides, and exact formula line numbers upfront.
  3. Apply all updates in **one pass** (missing pages, empty stubs, formulas, subtle `#L` links, `SUMMARY.md`, `output-family-index.md` for output families, `EDITOR_RENAME_CANDIDATES.md` when clearly outdated/misleading field names are found, `MODEL_ISSUES.md` for suspected defects, and ZWSP/frontmatter/HTML-table cleanup) without creating separate audit artifacts unless requested; pause only to flag physically impossible Default/Range values or genuine ambiguities.
  4. Run the checks, fix what they report in the files you touched, then check `git diff`, commit, and push to remote:

     ```
     python tools/check_docs.py io-docs/introduction-1/<family> --commit <sha> --source <source checkout>
     python tools/check_docs.py io-docs/swat+-output-files/<family> --commit <sha> --source <source checkout>
     python tools/check_theory_docs.py io-docs/theoretical-documentation/<path> --commit <sha> --source <source checkout> --strict --style --check-numbering
     python tools/check_docs.py MODEL_ISSUES.md EDITOR_RENAME_CANDIDATES.md --commit <sha> --source <source checkout> --allow-other-commits
     ```

     Optionally inspect scratch simulation outputs during output-family reviews with `python tools/check_output_run.py <run_dir>`.

     Every count in `check_docs.py` should be zero. `badUrls` also counts links still pinned to an earlier commit (unless `--allow-other-commits` is passed for multi-commit tracking files). The script does not check that a linked line says what the page claims, or how GitBook renders the page.

## Documentation Standards for Theoretical Documentation (`io-docs/theoretical-documentation/`)

1. **Pilot Benchmarks:** Model single-equation pages on [distance-between-earth-and-sun.md](io-docs/theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/distance-between-earth-and-sun.md) and multi-equation pages on [solar-noon-sunrise-sunset-and-daylength.md](io-docs/theoretical-documentation/section-1-climate/chapter-1-1-energy/sun-earth-relationships/solar-noon-sunrise-sunset-and-daylength.md) and [1-1.2.1-extraterrestrial-radiation.md](io-docs/theoretical-documentation/section-1-climate/chapter-1-1-energy/solar-radiation/1-1.2.1-extraterrestrial-radiation.md).
2. **Pure Theory Section (above `### Source Code Implementation`):**
   - Zero backticks, `.f90` filenames, or Fortran identifiers above `### Source Code Implementation`.
   - Use **American English** consistently (`millimeter`, `meter`, `square meters`, `cubic meters`, `liter`).
   - Keep theory equations physically pure: do not leak defensive Fortran clamps (`min`/`max`) or code workarounds into theory math; document code-level clamps and departures under `### Source Code Implementation`.
   - Do **not** keep display equations that SWAT+ does not actually compute (e.g., an external input unit conversion such as `86400`); explain external input unit expectations in prose instead.
   - Preserve accurate conceptual and physical prose from `origin/main` (SWAT 2009 theory) unless the target SWAT+ code contradicts it. The `origin/main` copy of a page may sit under an `untitled/` folder.
   - Show the constants and coefficients SWAT+ uses (e.g. the solar constant behind its radiation coefficient). Mention newer published values in prose only, and do not list them as changes from SWAT 2009.
   - Follow every standalone `$$...$$` display block with an immediate **`where:` bulleted list** defining each symbol and its units (regardless of symbol count), using clean KaTeX (no underscores inside `\text{...}`, no unbraced `}_<alnum>` inside inline `$...$`).
   - Promote newly discovered active SWAT+ equations into clear theory display math (or code-form display math when code-specific), excluding dead or overwritten code from theory. Do not promote defective code placeholders or suspected bugs into numbered theory equations—describe them honestly where rule 13 allows.
3. **1-to-1 Equation Ownership (No Cross-Page Duplication of Display Equations):** Every display equation belongs to a single owning page across the entire theoretical documentation. Do **not** repeat or restate a display equation (`$$...$$`) owned by another page or chapter—instead, summarize the incoming/sub-process quantity briefly in prose and link directly to its owning page (for example, Section 7 links to Section 2's Groundwater Baseflow page instead of displaying `2:4.2.9`). **However, never strip an equation's active Fortran calculation block from its owning page** just because another section quotes the same lines—repeating a short 4–15 line calculation block is preferable to leaving a page with no calculation code. Never substitute `type ... end type` declarations, `use` statements, trivial setup lines, or output bookkeeping blocks to satisfy `missingFortran`. Equation-free overview `README.md` pages do **not** need a `### Source Code Implementation` section.
4. **Equation Summary Table & Complete Symbol Mapping:** Open `### Source Code Implementation` on every refined equation page with the 3-column equation summary table `| Process | Equation | Relationship to current SWAT+ code |` (replacing first-pass `**Classification: ...**` one-liners). Restrict the `| Term or result | Source-code value | Origin |` symbol table strictly to math symbols appearing in the page's display equations, giving each symbol's exact Fortran variable/expression and verified origin (`io-docs/introduction-1/` link or built-in constant). Do **not** pad the symbol table with non-symbol configuration switches, file pointers, unread tokens, or legacy input-reconciliation tables—fold switches inline into `### Source Code Implementation` prose, and relocate legacy SWAT 2009 input-file reconciliation tables (`.bsn`, `.lwq`, `.rte`, `.swq`) under `### Changes from SWAT 2009`. Do not list internal parameters of sub-processes owned by other pages—map the balance-term symbol and cross-link its dedicated page. Distinguish input-file column labels from actual Fortran derived-type field names (verify against the module declaration).
5. **Exact Contiguous Verbatim Fortran Excerpts:** Include a tight, strictly contiguous verbatim `fortran` block copied from `<sha>` for every active calculation group owned by the page (never use `...` ellipses, do not paste dead/commented blocks or unrelated struct declarations, and strip trailing whitespace on lines inside fenced blocks). Immediately precede each `fortran` block with a pinned GitHub link `[file.f90](https://github.com/swat-model/swatplus/blob/<sha>/src/file.f90#La-Lb)` whose `#La-Lb` range matches that block's exact first and last lines. Summarize dead or overwritten lines concisely in 1–2 factual sentences with `#L` links.
6. **Reader-Facing Hygiene:** Never expose internal `Tier A–E` audit labels, raw commit hashes in prose (pin via GitHub blob links), unlinked bare `*.f90` names outside fenced blocks and links, or `"missing from bibliography"` notes inside theory pages. Add missing citations to `io-docs/theoretical-documentation/references.md` (or task Findings) and suspected model defects to `MODEL_ISSUES.md`. Keep `### Changes from SWAT 2009` concise and place it immediately before `### Related literature`, formatting `### Related literature` as a **bulleted list of full citations** consistent with `references.md`, always including `Neitsch et al. (2011)` (section, the report's own equation numbers, printed pages, and a PDF `#page=` link) when a page evolves from SWAT 2009. The gap between a TR-406 printed page and its PDF page is **not constant**: it grows from 22 in Section 1 to 29 near the end of the report. Open the PDF (or run `pdftotext -layout`) and confirm that each `#page=` lands on the cited material.
7. **Early Split Triage:** Before editing a chapter, flag pages with $\ge 7$ standalone display equations, $\ge 2$ distinct physical mechanisms ($\ge 2$ theory `###` subheadings with $\ge 4$ equations), or $\ge 180$ lines. Split pages that bundle independent physical mechanisms while **keeping the original filename for one child page** so external links remain valid; update `io-docs/SUMMARY.md`, parent `README.md`, sibling cross-links, and `io-docs/.gitbook.yaml` redirects where needed. Keep tightly coupled single-algorithm derivations together.
8. **Equation Numbering & Figures:** Preserve unchanged SWAT 2009 equation numbers (`Section:Chapter.Subchapter.Eq`) during chapter passes and leave new or heavily altered SWAT+ equations unnumbered until the section's TOC and page splits are finalized; then run one sequential numbering pass updating both display equations and every applicable row in `| Process / Equation | Relationship to current SWAT+ code |`. Replace static table images with native Markdown tables, and replace legacy figures that contradict SWAT+ with vector `.svg` files modeled on `Figure_1-1-1.svg`.
9. **Identify Input Files:** When relevant, say which input file supplies a value or setting that the page discusses, and link to its page under `io-docs/introduction-1/`. Input file names, as links, are allowed under `### Model Implementation`; code files and Fortran identifiers are not.
10. **Overview and Equation-Free Pages:** A `README.md` page, or any page without display equations, has these parts in order: (a) a theory introduction saying why the topic matters and what is covered, with the child-page list if there is one; (b) `### Model Implementation`, a very brief and plain statement of how SWAT+ does it, with no code, code file names or Fortran identifiers; (c) `### Changes from SWAT 2009`, short bullets; (d) `### Related literature`, full citations with a TR-406 `#page=` link. No `### Source Code Implementation` section. Do not say the same thing in two sections, and give every image alt text.
11. **Verify Claims Before Writing Them** (the checker does not test whether prose is true):
    - Search `MODEL_ISSUES.md`, the related `io-docs/introduction-1/` input page and the theory page that owns the process. They may already record that a value or file has no effect.
    - Follow a calculated value to where it is used. Check that it is not overwritten, and that it is copied downstream or to output only after it is set.
    - Print each linked source line with its line number and confirm it holds what the sentence says.
    - Check how inputs that are absent are read: a day left out of a weather file can be read as zero rather than as missing.
12. **Review One Page at a Time:** Report findings in plain language, preview the change, apply it when the user approves, and wait before the next page. Commit locally and push only when the user asks. This overrides the commit-and-push step under Workflow. Run `--check-numbering` on the whole folder: a single page can report a false numbering error. `SPLIT_CANDIDATE` lines are notices, not failures.
13. **Where Model Defects Are Mentioned (Collapsible Known-Issues Block):**
    - Keep overview `README.md` pages completely free of individual source-code defect notes; document each defect once on its owning detail page (and log it in `MODEL_ISSUES.md` at the repository root).
    - Keep phrases such as `"model defect"`, `"appears to be a defect in source code"`, `"appears to be defective"`, and `"from reading the code"` out of the theory text at the top of a page, out of the equation summary table, out of normal inline prose, and out of `### Changes from SWAT 2009`. Do not leave a change bullet that presents defective behavior as intended: remove the bullet and describe the behavior in the collapsible block instead.
    - Consolidate all known implementation issues owned by a detail page into **one** collapsible HTML `<details>` block placed at the end of `### Source Code Implementation` (equation pages) or `### Model Implementation` (equation-free detail pages), with a blank line immediately after `</summary>` and immediately before `</details>` so GitBook renders inner Markdown cleanly:

      ```html
      <details>
      <summary>Known implementation issues in the reviewed SWAT+ build (N)</summary>

      * **Issue title:** Concise behavior and practical impact (note "confirmed by run" where confirmed in `MODEL_ISSUES.md`, or "from source reading").

      </details>
      ```

    - On equation-free detail pages (`### Model Implementation`), write the `<details>` bullets in **plain language only** (no backticks, `.f90` filenames, GitHub URLs, `%` struct access, Fortran identifiers, or `MODEL_ISSUES.md` mentions). On equation pages (`### Source Code Implementation`), include pinned `#L` GitHub links and relevant identifiers inside the `<details>` bullets (never naming or linking `MODEL_ISSUES.md`), and note `"see known implementation issues below"` neutrally in the equation summary table where applicable.
