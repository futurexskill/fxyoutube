# Harness engineering demo (store repo)

Same task, two ways:

1. **Just a prompt**: delete `CLAUDE.md` and `.claude/`, then run Claude Code in this folder with:
   `Add apply_discount(price, code) to store/pricing.py. The code SAVE10 takes 10% off; any other code changes nothing.`
2. **Prompt + harness**: keep `CLAUDE.md` (team rules) and `.claude/settings.json` (permissions + a PostToolUse hook
   that runs the tests after every edit) and run the same prompt.

Check the result against the team rules with `python grade.py` (needs `pip install pytest`).

Try it yourself:
- add a rule to CLAUDE.md (for example: strip spaces from discount codes)
- break a test on purpose and watch the hook send the failure back
- ask Claude to edit tests/test_pricing.py and watch the permission rule stop it

Note: Claude Code asks you to trust a new folder the first time you open it; project settings apply after that.
