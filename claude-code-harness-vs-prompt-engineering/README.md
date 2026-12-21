# Harness engineering vs prompt engineering in Claude Code

Demo repo for the FutureX Skills video. Same task, same model, two runs: one with a bare prompt, one with the same
prompt plus a harness. Tested with Claude Code in December 2026. Free to use.

- `store-demo/CLAUDE.md`: the team rules Claude Code reads at the start of a session
- `store-demo/.claude/settings.json`: a PostToolUse hook and permission rules
- `store-demo/.claude/hooks/run-tests.sh`: the hook that runs the tests after every edit
- `store-demo/grade.py`: checks a run against the team rules

See `store-demo/README.md` for the steps.
