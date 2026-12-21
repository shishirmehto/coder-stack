### Eval

**You own the experiment design. Plan, blind, run, synthesize.** Scale the design to the change: skip full evals for mechanical fixes, and use only the controls that can change the merge decision.

**Non-negotiables for blinding:**

- No `eval`, `test`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, or `arena` in any directory, file, or prompt the candidate sees.
- The candidate prompt looks like an organic user request. State the goal, not the meta.
- No chain-eliciting cues. Don't ask the candidate to list which skills, principles, or files they applied. Ask for design notes generally and grade chain-following from code shape, not self-report.
- Sanitize directory and slug names. Use project-shaped names a user might pick.
- Don't tell the candidate other candidates exist.
- The judge can know it's judging but sees outputs by sanitized label only, never by model name.
- Comparing two variants: one judge scores both sets in a single pass on one scale, blind to which set each output came from. For pairwise judging, swap A/B order across two passes (count order flips as ties) to cancel position bias, and check whether winners are simply longer (verbosity bias).

**Steps:**

1. **Frame and preregister.** State what variant is under test and what behavior counts as success. Freeze the variants, tasks, grading checks, exclusion rule, and promote threshold before running. Pair the variant against an unmodified control arm on identical `(task, model)` cells. Add a negative-control task when the edit could over-trigger or bloat unrelated work. For multi-part edits, run an ablation (minimal subset or leave-one-out) so dead clauses do not ride along. Define deterministic behavioral checks first. Write a 3-6 criterion rubric only for subjective dimensions a judge must score. Hold the checks and the rubric back from candidates.
2. **Set up sanitized environments.** Per-candidate working dir with the variant in place. Plant any context an organic task would have: a project skeleton, the skills the candidate would naturally read.
3. **Author organic prompts.** Use what a user would type. No leakage of what's being measured. Pilot the baseline once to rule out ceiling or floor effects before scaling up.
4. **Spawn N parallel candidates** on different models per the **arena** skill's Phase B. Each works in its own sanitized dir, with the same prompt per `(task, model)` cell. Run two or more independent trials per cell when variance could flip the verdict, report the spread, and call gaps inside the noise inconclusive. Pick each subagent's model for the job, per the Subagents section. An agent that only dispatches, polls, or packs results runs on the `swarm workers` model.
5. **Grade deterministically first, then spawn one blinded judge** on a different model family per the **arena** skill's Phase C. Skip the judge when the deterministic checks decide the outcome. Judge sees outputs by sanitized label and the subjective rubric only, never a model name.
6. **Verify the chain from transcripts, not self-report.** Read each candidate's local transcript under the active project's transcript directory `~/.claude/projects/<slug>/` (the parent of the auto-memory directory the system prompt names). Do not glob across `~/.claude/projects/*/`. That crosses workspace boundaries and reads private chats from unrelated projects. Look at which files each candidate actually opened. Confirm that each variant run opened the variant, and that no control run read the variant, git history, or another run. When runs drop out or break this, report totals over all assigned runs before any narrower slice. Grade chain-following from the files it really read plus the shape of the code, never from the candidate's own claims.
7. **Read every candidate output yourself** end to end. Compare to the judge's verdict. Disagreement means a model is biased or the rubric is ambiguous. When a human will read the output as prose or judgment, include blinded baseline and variant pairs so the user can judge the quality directly. Synthesize.

**Reply:** variant under test, checks and rubric, per-candidate notes, judge's verdict (if it ran), blinded pairs (when prose or judgment matters), your synthesis, and a recommendation to promote, trim, or reject the variant.
