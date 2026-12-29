# DFIR Toolkit

DFIR Toolkit is a Python command-line project for digital forensics and incident response by Stian Thompsen. Its goal is to help an investigator trace a finding back to the file examined, the checks performed and the results recorded.

**Development status · 0.1.0 in progress**  
You can preview the Rich terminal banner and shared theme. The main menu, case management and forensic analysis are still in development. The preview displays the interface and exits without creating a case or examining files.

## Preview the interface

Use Python 3.13. Development currently takes place on macOS. Windows and Linux are planned targets.

From the repository root, create and activate a virtual environment. Skip this step if the project's environment is already active.

### macOS or Linux

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

### Windows PowerShell

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install and run

```bash
python -m pip install -r requirements.txt
python -c "from interface.banner import display_banner; display_banner()"
```

You should see the version in the upper left, a centered DFIR logo and the developer credit in the lower right. Narrow terminals use a compact logo.

For development, install `requirements-dev.txt` in place of `requirements.txt`. It includes the runtime dependencies and pytest.

```bash
python -m pip install -r requirements-dev.txt
python -m pip check
```

## First milestone — verify one file from start to finish

The first planned release will focus on a single question. **Does the working copy still match the file registered in this case?**

1. **Create or reopen a case.** Record a case ID, investigator and creation time in a per-case SQLite database.
2. **Register a file.** Record its source path, size and SHA-256 digest. Assign a unique evidence ID.
3. **Verify a working copy.** Hash the copy independently and compare both digests. If the copy is incomplete, unreadable or mismatched, record the failure and stop before analysis.
4. **Recheck integrity.** Compare the working copy against the stored digest before analysis. Preserve earlier results so changes remain visible.
5. **Export a JSON report.** Include evidence IDs, timestamps, toolkit version, methods, results and any errors.

The planned audit log will record actions and outcomes throughout this workflow. A matching digest supports a content comparison. It cannot establish who created a file or how it was handled before registration.

## Project structure

| Path | Responsibility | Status |
| --- | --- | --- |
| `config.py` | Application metadata, workspace path and shared defaults | Implemented |
| `interface/banner.py` | Build and display the responsive banner | Implemented |
| `interface/theme.py` | Define Rich styles and the shared console | Implemented |
| `main.py`, `interface/menu.py`, `interface/display.py` | Start the application, handle menu choices and present results | Next |
| `core/` | Manage cases, evidence, SQLite storage and audit events | Planned |
| `analysis/` | Examine files independently of the terminal interface | Planned |
| `reporting/` | Export findings from stored case results | Planned |
| `tests/` | Check individual modules and the full case workflow with pytest | Planned |

The interface handles user interaction. Analysis functions will accept inputs and return results without depending on Rich or an open case. This keeps them usable in automated tests and other interfaces.

## Case data and forensic practices

The configured default workspace is `~/dfir-cases/`, separate from the source repository. The planned case layout keeps the database, working copies, results, reports and logs together under each case ID.

- **Source preservation.** Work on verified copies. Keep original evidence and real case data out of the repository.
- **Time handling.** Record toolkit events in UTC. Preserve original timestamp values and flag missing or ambiguous time zones.
- **Reproducibility.** Record the inputs, parameters and software version needed to repeat each check. Separate observations from interpretations.
- **Testing.** Use synthetic fixtures to check known hashes, empty files, interrupted imports and failed reads. Change one byte in a verified copy and confirm that the next check detects the change and preserves the original result.

## Further development

| Area | Planned capability |
| --- | --- |
| File inventory | Scan directories recursively and record files that could not be read |
| Hashing and duplicates | Add SHA-512 and identify files with matching content |
| Metadata | Extract image and EXIF metadata with Pillow |
| File signatures | Compare file headers with filename extensions and flag discrepancies for review |
| Timelines | Organize events chronologically while preserving timestamp sources and uncertainty |
| Reporting | Add HTML and PDF exports alongside JSON |
| Portability | Test installation and behavior on macOS, Windows and Linux |

## Intended use and limitations

This independent project is intended for education and authorized forensic research. Use synthetic files, your own test data or datasets you have permission to examine.

DFIR Toolkit has not been validated for operational investigations. Independently verify findings before drawing conclusions. The planned audit log alone cannot establish a complete chain of custody.
