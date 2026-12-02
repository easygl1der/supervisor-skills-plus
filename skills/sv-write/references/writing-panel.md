# Writing panel

Language order for one draft. De-AI rules stay in `humanize/`. Critique stays in `sv-write-critique`. What transfers stays in `sv-study-bridge`. This file only says how the three reviews combine.

## Order

When the user asks to finish the language of an article:

1. If the source is Chinese and the article must be English, run `sv-write-translate` once. Otherwise keep the source language.
2. Run the panel below on that text.
3. Run `sv-write-humanize-audit` on the merged draft.

When the user asks only for the panel, stop after the merge.

Do not also run an external humanizer, unslop, or avoid-ai-writing. Those lists already sit in `humanize/`.

If there is no draft yet and the user asked to write, load `sv-write-section` or `sv-write-intro` once, then run the panel on its draft. A skeleton, a style mine, a critique alone, or an audit alone is not this panel.

## Three reviewers

Start three subagents in one step. Each receives the draft, the protected-content list (numbers, citations, math, theorem statements, terms, quotations), and only its own skill. Do not put the other assignments in its prompt. They do not see each other's results until the merge.

Language. Chinese text loads `sv-write-humanize-zh`. English text loads `sv-write-humanize-paper`. Edit under that skill's `section` or `full` mode. Return revised prose and a short change log. Do not add research ideas.

For a paper, a research plan, a proposal, or a letter, also read the mined style profile if one exists, and the hard rules next to `sv-write-style-mine`. The profile binds rhythm, term choice, where a hedge sits, and how a result sentence opens. It is an input to this edit, not a second rewrite afterwards. Study notes, Q&A, and maps do not load that profile unless the user asked.

Critic. Load `sv-write-critique`. Findings only. No rewrite.

Possibilities. Load `sv-study-bridge`. Return open moves the sources support: what would transfer, what the draft treats as proved but the source does not, and what is still a question. Mark inferences. Do not rewrite the draft. Do not add a move the sources do not support.

## Merge

Start from the language agent's prose.

Drop an edit the critic flags as a stronger claim, a new fact, a dropped caveat, a changed number, citation, term, or equation, or a possibility written into the sentence.

Where they differ only in wording and the claim is unchanged, keep the language agent's wording.

Do not paste the possibilities list into the prose. Return it after the draft, for the author.

The merged draft is one text. It is not three rewrites stacked. It need not be shorter. A condition that still changes the claim stays.

## Stop

Report which three skills ran, what the critic removed, and the possibilities list. Then stop, or load the audit when the order above says so.
