# Python Competitive Programming Mastery

This repository is built upon the `python_cp_mastery_plan.md` framework. It serves as a comprehensive, structured workspace for training in Competitive Programming using Python (CPython/PyPy), aiming for Codeforces Expert (1900+).

## Repository Structure

- `training_phase_1/`: Topic-by-topic implementation and practice for Phase 1.
- `cf/`, `atcoder/`, `vnoi/`: Problem-specific code organized by platform.
- `templates/`: Optimized Python templates for different CP scenarios (Fast I/O, Deep Recursion).
- `notes/`: Theory, explanations, and the AI Mentor Persona prompt.
- `scripts/`: Utility scripts to track progress via APIs.
- `submissions/` & `reviews/`: Code submitted for review and the corresponding feedback documents.
- `progress_tracker.csv`: Tracking tool for AC rates, time taken, and anti-patterns.

## AI Mentor Workflow

This workspace is designed to be used alongside an AI Mentor. Load the `notes/mentor_persona_prompt.md` into your AI assistant to start a structured learning session. 

### Daily Routine
1. **Analyze**: The AI runs `scripts/cf_analyzer.py <your_handle>` to analyze your recent performance and Codeforces stats.
2. **Plan**: The AI recommends a topic from `python_cp_mastery_plan.md` based on your weaknesses and current phase.
3. **Practice**: You solve problems. If stuck, provide the AI with the problem URL. The AI will read the problem (using web access/API) and provide algorithmic hints via the **Socratic Method** (NO CODE GENERATION).
4. **Review**: Upon AC (Accepted), the AI reviews your time/space complexity, points out Python-specific optimizations, and logs anti-patterns into your tracker.
