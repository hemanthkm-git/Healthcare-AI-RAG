
# Continuous Integration and Deployment

## 1. Objective

Automate repeatable validation of application changes.

The project uses or plans to use GitHub Actions for continuous integration.

## 2. CI Pipeline

```mermaid
flowchart LR

    A[Code Commit]
    B[GitHub Push]
    C[CI Workflow]
    D[Install Dependencies]
    E[Syntax Validation]
    F[Deterministic Tests]
    G[Security Checks]
    H{Quality Gate}
    I[Validated Build]
    J[Fix Failures]

    A --> B --> C --> D --> E --> F --> G --> H

    H -->|Pass| I
    H -->|Fail| J
    J --> A
```

## 3. Workflow Location

```text
.github/workflows/ci.yml
```

The workflow must be implemented before automated CI is available.

## 4. Recommended CI Stages

1. Check out repository.
2. Configure compatible Python.
3. Install dependencies.
4. Validate Python syntax.
5. Run deterministic unit tests.
6. Run mocked integration tests.
7. Check for exposed secrets.
8. Publish test results where configured.

## 5. Cloud-Based Tests

Do not run paid cloud evaluation on every commit by default.

Cloud tests should use:

- Explicit authorization
- Controlled credentials
- Limited evaluation batches
- Documented budgets
- Appropriate trigger conditions

## 6. Secret Management

Use GitHub Actions secrets or an appropriate identity-based authentication mechanism for protected cloud workflows.

Never store credentials directly in workflow YAML.

## 7. Deployment Gate

Deployment should require:

- Successful required tests
- No unresolved critical regressions
- Valid configuration
- Security review
- Appropriate environment approval

## 8. Branch Strategy

For individual development:

- main: validated project state
- feature branches: isolated enhancements
- fix branches: corrective changes

Example:

```powershell
git switch -c feature/clinical-groundedness
```

## 9. Commit Message Examples

```text
feat: add clinical evidence grading
feat: implement bounded retrieval retries
fix: correct LangGraph conditional routing
test: add clinical contradiction regression cases
docs: update architecture and evaluation guide
security: remove tracked secret configuration
```

## 10. Release Management

A release should identify:

- Version
- Implemented features
- Test results
- Known limitations
- Benchmark configuration
- Required setup changes

Do not create a final release tag until the intended release scope is validated.

## 11. Current Status

CI/CD capabilities should be marked as operational only after the workflow successfully executes in GitHub Actions.