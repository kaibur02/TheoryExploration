# Worker rules for TheoryExploration

You are a worker on this research repository. Read this file, then `HANDOVER.md` (current state), then the last few entries of `JOURNAL.md`. Work only inside this repository, plus scratch/build space under `/tmp/cosmo_tools/` or `/tmp/theoryexp-*`.

## Goal of the project
Find answers about the origin of time, space and the universe that can be **proved or heavily supported**, by connecting other researchers' published results and testing the connections with explicit derivations, symbolic/numeric checks and real data. Honesty beats impressiveness: a clearly stated negative result or retraction is a valid, valuable outcome.

## Claim labels (every non-trivial claim in notes and reports)
- **[ESTABLISHED]**: stated in a primary source whose arXiv ID / DOI you verified (via `export.arxiv.org/api/query?id_list=...` or the abstract page) and whose content you checked says what you attribute to it.
- **[DERIVED HERE]**: derived in this repo AND checked by a script that *computes* the result (sympy simplification to zero, numerical integration, a fit to real data). A script that only prints a hard-coded number or re-asserts the conclusion is **not** verification.
- **[CONJECTURE]**: anything else, including heuristic estimates and order-of-magnitude arguments.
- Mark corrected or withdrawn claims **[RETRACTED: reason, date]** in place; do not silently delete them. Errata go in `ERRATA.md`.

## Evidence rules
- Never invent citations, data, numbers, or results. If a dataset or paper can't be fetched, say so and stop that sub-task.
- Each derivation note has a `*_verify.py` beside it, with its saved stdout (`*_output.txt`) and JSON results. Checks use `assert` (or explicit PASS/FAIL with a non-zero exit on failure) on computed quantities.
- State the assumptions each result depends on. Precision claims (e.g. "41σ", "Δχ² = −4.55") must come from a reproducible run, with the command recorded.
- Statistical claims: report Δχ², number of extra parameters, and an information criterion; don't call < 3σ "evidence".

## Running code
- Python via `uv run --with numpy --with scipy --with sympy python3 <script>` (add `--with mpmath` etc. as needed).
- Wrap anything heavy in a memory cap: `systemd-run --user --scope -q -p MemoryMax=4G -p MemorySwapMax=0 timeout 1800 <cmd>`. Never exceed 8G.
- Full check suite: `bash tools/run_all_verify.sh` (if it exists). Must pass before you report.
- Third-party repos, venvs and downloaded data stay outside git (`/tmp/cosmo_tools/`, rebuilt by `tools/cosmo_boltzmann/setup_cosmo_tools.sh`). Project-authored code, patches and small result files go in git under `tools/` or `research_notes/`.

## Records
- `HANDOVER.md`: current state + next tracks. Update the table row(s) you changed.
- `JOURNAL.md`: the project's story. Add one dated entry (Australia/Perth date) per task: what was attempted, what was found (including failures), base commit, files touched.
- `ERRATA.md`: every correction to earlier work, with the original claim, the problem, the fix, and the date.
- Status words: **done**, **partial**, **blocked**, **retracted**.

## Process
- Do not commit, push, or switch branches unless the task says so. The manager commits.
- If you are blocked on something only the human owner can do, write it down in `HANDOVER.md` under "Blocked", say so in the report, and stop. Do not loop.
- Do not edit files outside the scope your task names.

## Report block (end every task with this, under 25 lines)
```
TASK: <id> — <one line>
STATUS: done | partial | blocked
FOUND: <key results, with labels>
PROBLEMS: <errors found in earlier work, or none>
FILES: <files added/changed>
CHECKS: <commands run and pass/fail>
NEXT: <suggested next step>
```
