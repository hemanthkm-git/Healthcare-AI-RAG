
# Contributing to Healthcare-AI-RAG

## 1. Project Scope

Healthcare-AI-RAG is an educational and research-oriented clinical RAG prototype.

Contributions should preserve its synthetic-data and evidence-based design principles.

## 2. Development Setup

Follow docs/SETUP_GUIDE.md.

Create a virtual environment and install the documented dependencies.

## 3. Contribution Workflow

1. Create a feature or fix branch.
2. Implement a focused change.
3. Add or update relevant tests.
4. Run deterministic tests.
5. Update documentation.
6. Review security implications.
7. Commit the change.
8. Submit a pull request where applicable.

## 4. Coding Guidelines

- Use descriptive function and variable names.
- Separate retrieval, generation and validation.
- Avoid hardcoded credentials.
- Preserve existing provider interfaces.
- Use explicit workflow state updates.
- Handle exceptions safely.
- Avoid uncontrolled retries.
- Document important design decisions.

## 5. Clinical Data Guidelines

Only synthetic or appropriately authorized nonconfidential data may be used.

Do not contribute real patient records or proprietary employer datasets.

## 6. Evaluation Guidelines

Changes affecting model behavior should include relevant evaluation cases.

Record:

- Expected behavior
- Actual behavior
- Supporting evidence
- Error category
- Clinical significance

## 7. Testing Requirements

Use deterministic mocked providers for routine tests.

Do not introduce unnecessary paid cloud calls.

Run the relevant regression suite before committing.

## 8. Documentation Requirements

Update:

- README.md
- Relevant technical documentation
- CHANGELOG.md
- PROJECT_ROADMAP.md

Documentation must distinguish completed functionality from planned enhancements.

## 9. Security Requirements

- Never commit secrets.
- Review Git history when exposure occurs.
- Avoid logging sensitive information.
- Do not bypass secret scanning.
- Report security issues privately.

## 10. Commit Message Convention

Examples:

```text
feat: add clinical query rewriting
fix: resolve retrieval counter inconsistency
test: add unsupported answer regression case
docs: update evaluation methodology
refactor: separate provider adapters
security: improve secret handling
```

## 11. Responsible Development

Clinical AI reliability requires more than successful code execution.

Contributions must not overstate clinical safety, model accuracy or production readiness.

## 12. Licensing

A contribution guide does not itself grant an open-source license.

Refer to the repository LICENSE file if one is provided.