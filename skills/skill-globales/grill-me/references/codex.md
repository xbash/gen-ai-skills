# Client adaptations

## Codex

When running in Codex, apply these adaptations to the procedure below.
They take precedence where tool names, limits, or scratchpad handling differ.

- Use the session scratchpad directory named by the active system prompt for
  `plan.md`. If none is named, keep the plan in the conversation instead of
  creating a repository file.
- Use `request_user_input` for every decision round. It is the Codex equivalent
  of Claude's `AskUserQuestion`: choices belong in that interactive UI, never in
  a prose list or a normal chat question.
- After recon, every grillable task must have at least one interactive decision
  round before work starts. Do not declare the frontier empty merely because
  the recommended assumptions look reasonable. The only exceptions are when
  the user already settled every load-bearing decision in the conversation, or
  used the stop phrases described by the canonical skill.
- If `request_user_input` is unavailable in the current collaboration mode, do
  not emulate it with plain text and do not start the work. Pause and state that
  interactive grilling requires Plan mode, where `request_user_input` is
  available. Resume the recon/round workflow there.
- Treat the canonical `AskUserQuestion` limit as the limit exposed by the
  current Codex UI; never invent an unavailable tool.
- Announce activation in commentary, including whether it caused recon, a
  question round, or a pause.

## Structured question tools

When the client's question tool exposes these fields, apply them:

- At most four questions per call; a wider frontier takes back-to-back calls
  in the same round.
- A `header` of 12 characters or fewer, and option labels of 1–5 words.
- Free-form answers arrive through the tool's automatic "Other"; never add an
  "Other" option manually.
- Use `preview` when the options are things to look at: layouts, message
  formats, competing snippets, directory shapes.
- Draft `plan.md` in the session scratchpad directory named in the system
  prompt, when there is one.
