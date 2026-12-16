---
name: find-skills
description: Helps users discover and install agent skills when they ask "how do I do X", "find a skill for X", "is there a skill that can...", or want to extend agent capabilities.
---

# Find Skills

## When to use

The user asks for a skill, tool or workflow for a specialized task, or wants to extend the agent's capabilities.

## Flow

1. Identify the domain and the specific task. Build one or two short search keywords (for example `react performance`, `pr review`).
2. Run `npx skills find <keywords>`. Add `--owner <owner>` to limit the search to a GitHub owner.
3. Verify each candidate before recommending it. Check install count (prefer 1K+, be wary under 100), source reputation (official or well-known authors) and repository stars (be wary under 100). Do not recommend from search results alone.
4. Present up to three options. For each give: name and what it does, install count and source, install command, and the link `https://skills.sh/<owner>/<repo>/<skill>`.
5. Install only if the user agrees: `npx skills add <owner/repo@skill> -g -y` (`-g` installs at user level, `-y` skips prompts).

## If no skills are found

1. Say that no existing skill matched.
2. Offer to do the task directly with your own capabilities.
3. Mention that the user can create their own with `npx skills init <name>`.
