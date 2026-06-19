# BRIEF — Cut Program Fitness Dashboard

**Date:** 2026-06-19
**Owner:** Peeranut (Dugong Inc.)
**Status:** Active

## Goal
Build a personal fitness program HTML dashboard based on 5 Evolt 360 body scan results (May 2025 – Jun 2026).
Goal: Lose body fat (15.5% → 10-11%) while maintaining skeletal muscle mass and bouldering/lifting performance.

## Data Sources
- 5 Evolt 360 BIA body scans (source/)
- Apple Health export (too large to parse; excluded)

## Key Findings
- Total weight +3.9 kg over 13 months; fat +3.5 kg, muscle +0.1 kg (essentially flat)
- Problem is caloric surplus above TEE (~2330 kcal), not training
- Training (weights 2x + bouldering 2x) is maintaining muscle — keep it

## Output
- Single-file HTML: `cut_program.html`
- Served via Python `http.server` on Railway
- Deploy: Railway auto-detect (Nixpacks, python3, Procfile)

## Team Assignments
| Role | Agent | Task |
|------|-------|------|
| Data Analysis | Vera | Body scan trend interpretation |
| Fitness Research | Josh | Fat loss + muscle preservation science |
| UX/UI Design | Kai | Dark athletic dashboard design |
| Build | Dot | Single-file HTML |
| QA | Quinn | Local test before Railway push |
| Coordination | Serena | Synthesis and delivery |
