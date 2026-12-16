# Maintaining the portable kit

Keep this repository generic and invite-only. The workspace and project folders are templates. Never run onboarding against the shared checkout. Never copy a live workspace, account inventory, recipient directory, private records, attachments, routing identifiers or machine settings here.

When a reusable workflow changes, update the relevant guide, profile defaults, role briefs, blank templates and acceptance checks together. Keep features optional and disabled at first launch. Preserve the standalone interview. Use fictional examples and review the staged diff for private details.

## Build and verify

1. Review additions to tools/portable-files.txt individually. Include each new portable file once. Keep tools and generated archives outside the manifest.
2. Stage only intended files. Run git diff --cached --check and inspect git diff --cached.
3. From the root of a Git checkout with Python 3.9+ and Git installed, run python tools/package.py. The builder uses the Git index, including staged edits. Unstaged edits are excluded. It replaces the generated T3-Portable-Setup.zip after checking links, table lengths and ZIP contents.
4. Inspect the archive list. Check the first-session prompt, privacy boundaries and changed acceptance scenarios in a separate disposable copy. Keep user data and executable integrations out of the archive.
5. After an authorized update, verify the private remote revision. Review drift during periodic maintenance. Log deferred work with an owner. Existing installations require deliberate updates and retain their own approvals.
