# Crema Clip site (cremaclip.com)

Shared rules: read ~/AI-RULES.md first.

Static site for cremaclip.com (`index.html`, `assets/`, `CNAME`).
Follow `~/Developer/design/profiles/crema-clip-website/PROFILE.md` and `~/Developer/project-toolkit/docs/UI-RULES.md`.
Never ship `graphify-out/` or secrets.

## Verify
- `python3 ~/Developer/project-toolkit/tools/ui_check.py .`
- `node ~/Developer/project-toolkit/tools/secret_scan.mjs .`
