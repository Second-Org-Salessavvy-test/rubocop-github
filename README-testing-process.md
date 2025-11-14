# Testing Process

A pragmatic testing workflow for this repository.

## Test Levels
- Unit Tests: Fast, isolated function coverage
- Integration Tests: Validate module interactions, I/O boundaries
- CI Checks: Lint + unit tests on each push/PR

## Workflow
1. Branch from `main`
2. Write unit tests alongside code
3. Ensure lint/format pass locally
4. Open PR with clear description
5. CI must be green before merge

## Naming & Commits
- Branch: `feature/<short-description>` or as requested
- Commits: Imperative, concise (e.g., "Add CLI for adding two numbers")

## Bug Reporting
- Include steps to reproduce
- Expected vs actual behavior
- Logs, environment details, versions

## Coverage & Quality
- Aim for meaningful coverage (not 100% for its own sake)
- Prioritize correctness, readability, and maintainability
