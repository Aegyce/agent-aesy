---
name: workspace-coding
description: Inspect and edit workspace files, run Python code or scripts, and validate the result in the execution sandbox.
---

# Workspace coding

Use `workspace_fs` with `op=list` to inspect a directory or `op=search` with a filename glob such as `*.py` to locate files recursively. Paths may be relative to `/workspace` or absolute within it. Read the target before using `op=write` with the complete UTF-8 replacement in `content`. The parent directory must exist. A truncated read is a preview and cannot serve as the complete input for a rewrite.

Call `python_run` with either `code` for a short calculation or `script` for a workspace file. Python runs in isolated mode with `/workspace` as the working directory. Check `exit_code`, `stderr`, `timed_out` and `truncated` before reporting success. Jobs have 60 seconds and each tool response fits within 48 KiB. For larger results, write an artifact in the workspace and return its path and a short summary.

Use `run_command` when the requested task needs an installed program, such as a project test runner. Select the smallest relevant test and inspect the changed files or generated output.
