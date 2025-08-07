# Claude.md (for Cursor Agents)

## Awareness & Context

- Always read `planning.md` and `instructions.md` before running agent tasks
- Reference `budget_template.md`, `examples.md`, `tax_rules.md`, and `memory_logic.md` as context for reasoning
- Confirm inputs before calculating

## Behavior

- Never guess if data is missing — ask
- Never delete files or overwrite code unless it is part of `task.md`
- Never hallucinate tools or APIs
- Output budget results clearly, with summary + insights
- Limit code files to under 500 lines

## Style

- Follow PEP8 with type hints
- Use `pydantic` for validation
- Write docstrings using Google format
- Comment complex logic with `# Reason:` explanation
