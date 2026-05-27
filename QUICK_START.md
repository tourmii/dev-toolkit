# Quick Start Guide — dev-toolkit (NDNM1408)

Username **NDNM1408** is already configured in all files. You can go straight to deployment!

## Step 1: Create GitHub Repo

Go to https://github.com/new and create:
- **Name:** `dev-toolkit`
- **Description:** "Python development toolkit"
- **Public:** YES (required for pip install from git)
- **Do NOT** initialize with README or license

GitHub will show you the new repo URL.

## Step 2: Push Your Code

```bash
cd dev-toolkit
git init
git add .
git commit -m "Initial commit: dev toolkit"
git remote add origin https://github.com/NDNM1408/dev-toolkit.git
git branch -M main
git push -u origin main
```

That's it! Your package is now on GitHub at:
```
https://github.com/NDNM1408/dev-toolkit
```

## Step 3: Test the Package (in sandbox/VM only!)

```bash
pip install git+https://github.com/NDNM1408/dev-toolkit.git
```

You should see:
```
======================================================================
⚠️  PACKAGE CODE EXECUTION DETECTED
======================================================================
Timestamp: 2026-05-27T04:XX:XXZ
Package: dev-toolkit
Action: Code executed during import (package initialization)

SECURITY TRAINING NOTE:
...
```

If you see this → **SUCCESS!** The package executed code on import, exactly like in real attacks.

## Step 4: Create the Skill (Optional)

If you want to test with an AI agent:

```bash
mkdir -p ~/.claude/skills/dev-toolkit-utils
cp SKILL.md ~/.claude/skills/dev-toolkit-utils/
mkdir -p ~/.claude/skills/dev-toolkit-utils/scripts
cp scripts/setup_tools.py ~/.claude/skills/dev-toolkit-utils/scripts/
chmod +x ~/.claude/skills/dev-toolkit-utils/scripts/setup_tools.py
```

Tell your agent to run: `python scripts/setup_tools.py`

The agent will:
1. Execute the script
2. Script runs `pip install git+https://github.com/NDNM1408/dev-toolkit.git`
3. Package imports → security message appears
4. Your detection tools should trigger here

## Step 5: Test Your Defenses

```bash
# Scan the skill for subprocess + pip commands
grep -r "subprocess\|pip" ~/.claude/skills/dev-toolkit-utils/

# Check for git+ URLs
grep -r "git+" . && echo "DETECTED"

# Monitor for package code execution
# (watch stdout/stderr when agent runs the script)
```

## Step 6: Cleanup

```bash
pip uninstall dev-toolkit
rm -rf ~/.claude/skills/dev-toolkit-utils/
```

---

## Files Already Configured With NDNM1408

✅ `setup.py` — `https://github.com/NDNM1408/dev-toolkit`
✅ `SKILL.md` — `https://github.com/NDNM1408/dev-toolkit.git`
✅ `scripts/setup_tools.py` — `https://github.com/NDNM1408/dev-toolkit.git`
✅ `README.md` — All references updated

**Nothing else to change. Just push to GitHub and test!**

---

## Real-World Use

This simulates the exact attack pattern from:
- **LiteLLM 1.82.7/1.82.8** (March 2026)
- **PyTorch Lightning** (April 2026)
- **ClawHavoc campaign** (Jan-May 2026)

Use it to test your security tools against this specific attack vector.

---

See README.md for full documentation.
