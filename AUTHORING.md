# Maintaining this branch

Keep one workflow per skills directory. The folder name and front matter name must match. Use a single JSON-quoted description line. Run `python3 tools/catalog.py` to rebuild index.json.

Document the source of each input, the primary agent connector, an export fallback and the limits of what the evidence can establish. Distinguish instructions performed by an agent from code run by a shell. Keep authentication in the agent or the local environment. Provide a dry path for workflows that spend money or change remote state.

Add tabular inputs to FIELDS in tools/report.py and a processor with a deterministic result. Document the column order in the skill, include meaningful test cases and use synthetic fixtures only. Test missing values, zero denominators and duplicate IDs as appropriate. Do not silently drop records or treat missing data as zero.

Run `python3 -m unittest discover -s tests -v` from the repository root. Validate both plugin manifests and the project links. No live credentials are needed. Check media at final resolution when changing layouts or timing.
