# DFIR Toolkit — Roadmap

A modular, read-only Python command-line and terminal dashboard toolkit for
digital forensics triage, evidence handling, and reporting. Built with strict
PEP 8 compliance (79-char limit), immutable result structures, defensive error
handling, and test-driven development (`pytest`).

## Design Principles
- **Evidence Integrity First:** Strictly read-only inspection; formal case
  imports use hash-verified working copies.
- **Separation of Concerns:** `analysis/` (pure forensic logic) is completely
  decoupled from `interface/` (Rich UI), `core/` (cases/audit), and
  `reporting/`.
- **Dual-Mode Execution:** Every analysis module works as an importable
  library, a standalone CLI script (`python -m analysis.<module>`), and via
  `main.py` (both direct CLI subcommands and the interactive dashboard).
- **Code & Data Separation:** All case data, standalone saves, and exports live
  outside the Git repository under `~/dfir-workspace/` (`cases/`, `standalone/`,
  `exports/`).
- **Forensic Honesty:** ISO 8601 UTC timestamps for all app-generated events,
  symlink-safe inspection, and explicit documentation of heuristic limitations.

---

## Completed

### Phase 1 — Foundation, Theme & Hashing (`interface/theme.py`, `analysis/hashing.py`)
- [x] Project setup, `config.py`, Rich truecolor theme, and responsive banner
- [x] Streaming cryptographic hashing (`SHA-256`, `SHA-512`)
- [x] Hash verification returning immutable `HashVerificationResult`
- [x] Defensive edge-case handling (empty files, binary data, missing files,
  directories, unsupported algorithms)

### Phase 2 — File Signatures & Spoofing Detection (`analysis/signatures.py`)
- [x] Bounded binary header reader (`read_header`)
- [x] Pure-logic magic-byte identification (`identify_type`) for 10 formats
  (JPEG, PNG, PDF, ZIP/Office, SQLite, GIF, ELF, GZIP, PE)
- [x] Extension mismatch detection (`analyze_signature`) returning frozen
  `SignatureResult`

---

## v1.0 — Core Standalone Tools & CLI (Runnable Showcase)

### Phase 3 — Metadata & EXIF Analyzer (`analysis/metadata.py`)
- [ ] `format_utc_timestamp`: Pure-logic Unix epoch to ISO 8601 UTC converter
- [ ] `extract_metadata`: Symlink-safe (`lstat`) filesystem metadata into a
  frozen `FileMetadata` dataclass
- [ ] Image EXIF extraction (using Pillow: camera make/model, dimensions,
  capture timestamps, GPS) with safe handling of missing/malformed tags

### Phase 4 — Directory Scanner, Duplicate Detector & File Comparison
- [ ] Recursive directory scanner (`analysis/scanner.py`) with safe symlink
  and permission-error handling
- [ ] Duplicate Detector (`analysis/duplicates.py`): group files by identical
  digest without modifying or deleting files
- [ ] File Comparison (`analysis/comparison.py`): compare two files by size,
  hash, signature, and metadata

### Phase 5 — Reporting & Direct CLI (`reporting/`, `main.py`)
- [ ] Structured JSON and CSV report exporters (including UTC timestamp,
  tool version, parameters, full digests, observations, and errors)
- [ ] Direct CLI subcommands in `main.py` (`hash`, `verify`, `signature`,
  `metadata`, `scan`, `duplicates`, `compare`)
- [ ] Standalone `if __name__ == "__main__":` entry points on `analysis/`
  modules
- [ ] Synthetic demo dataset + complete `README.md`

---

## v1.1 — Case Management & Audit Trail (`core/`)

### Phase 6 — Workspace & SQLite Case Database
- [ ] External workspace manager (`~/dfir-workspace/` with `cases/`,
  `standalone/`, `exports/`) with safety check preventing workspace inside
  the Git repo
- [ ] Per-case SQLite database (`case.db`) storing Case, Evidence, Analysis,
  IntegrityCheck, and AuditEvent records
- [ ] Evidence import workflow: record provenance/hash, create working copy
  under `evidence/working_copies/`, verify hash match before accepting
- [ ] Forensic `logs/audit.log` (UTC) tracking imports, verifications,
  analyses, transfers, and exports

---

## v1.2 — Interactive Dashboard & Standalone Sessions (`interface/`)

### Phase 7 — Main Dashboard (Approved Concept — Planned)
![Main Dashboard Concept Mockup](mockups/dashboard_mockup.png)
*Concept mockup (illustrative data only). Planned two-panel layout with Case Management, Standalone Tools, and System Information bar.*

- [ ] Two-panel Rich dashboard: **Case Management** (Create, Open, Manage,
  Recent Cases) and **Standalone Tools** (Hash Calculator, Metadata Analyzer,
  File Signature Analyzer, Duplicate Detector, File Comparison, Timeline
  Analyzer, Session Results, Saved Analyses)
- [ ] Live **System Information** bar (OS, Python, SQLite, free disk space,
  workspace path, active case)
- [ ] Keyboard navigation (`↑↓` Move, `←→`/`Tab` Switch panel, `Enter` Select,
  `Esc` Back, `S` Settings, `A` About, `Q` Quit)

### Phase 8 — Standalone Session Results & Case Transfer (Approved Concept — Planned)
![Standalone Session Concept Mockup](mockups/standalone_session_mockup.png)
*Concept mockup (illustrative data only). Planned in-memory session workflow with multi-select and case transfer actions.*

- [ ] In-memory session store (`In memory only • No files saved`) tracking
  analyses across one or more files with UTC timestamps
- [ ] Multi-select (`Space` toggle) with Actions panel: **Add to Existing
  Case**, **Create New Case**, **Save Analysis**, **Export Results**,
  **Discard Results**
- [ ] Source-file hash verification before transferring standalone findings
  into a formal case, preserving original analysis timestamps

---

## v2.0 — Timeline, Deep Artifacts & Hardening

### Phase 9 — Timeline Analyzer (`analysis/timeline.py`)
- [ ] Normalize filesystem, EXIF, and log timestamps into a chronological
  UTC event stream with time-window and source filtering

### Phase 10 — Deep Artifacts & CI
- [ ] SQLite database / WAL / freelist inspection and browser history parsers
- [ ] Log parsing and heuristic anomaly detection
- [ ] HTML/PDF reporting, `pyproject.toml` packaging, and GitHub Actions CI
