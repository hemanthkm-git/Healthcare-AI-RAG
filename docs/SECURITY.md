
# Security and Responsible AI

## 1. Project Scope

Healthcare AI RAG is an independent educational and
portfolio demonstration project.

It is not a production clinical application.

## 2. Clinical Data Privacy

Only synthetic clinical documentation is permitted.

The repository must not contain:

- Real patient medical records
- Protected health information
- Patient identifiers
- Employer-owned clinical datasets
- Confidential organizational documentation
- Proprietary internal evaluation guidelines
- Private production prompts
- Internal application screenshots

## 3. Credential Management

API keys and credentials must be stored outside source control.

The actual .env file must remain excluded from Git.

The repository includes an .env.example file containing
configuration names without real credentials.

If a credential is accidentally exposed, revoke or rotate it
immediately and review repository history.

Removing a credential from the latest commit alone does
not remove it from previous Git history.

## 4. Azure Search Access

The application separates:

- Administrative credentials for index management and ingestion
- Query credentials for clinical evidence retrieval

Production deployments should use stronger identity-based
access controls where supported.

## 5. Prompt Injection Considerations

Retrieved clinical documents are treated as source data
rather than trusted application instructions.

The clinical system prompt instructs the model not to
follow instructions embedded in retrieved documentation.

Prompt-based defenses alone are insufficient for
production security.

## 6. Clinical Hallucination Risk

The application attempts to reduce unsupported clinical
responses through:

- Retrieval-augmented generation
- Clinical evidence preservation
- Explicit abstention instructions
- Human clinical evaluation
- Critical error identification
- Planned groundedness verification

These measures do not guarantee clinical correctness.

## 7. Human Oversight

Clinical responses require appropriate human validation.

Future agentic workflows will include evidence grading,
groundedness checks, and human review routing.

The system must not autonomously make patient care decisions.

## 8. Logging Considerations

Logs should not expose:

- API keys
- Authentication tokens
- Sensitive clinical records
- Confidential user information

The current implementation is intended for synthetic data.

Production deployments would require a comprehensive
logging, access control, and data retention strategy.

## 9. Cloud Cost Management

Azure resource usage should be monitored.

Use the lowest suitable service tiers for development.

Delete unused billable resources when development
activities are complete.

Budget alerts should not be treated as guaranteed
spending limits.

## 10. Planned Security Enhancements

- Azure Key Vault
- Managed identity
- Role-based access control
- API authentication
- Secure deployment configuration
- Secret scanning
- Dependency vulnerability scanning
- Centralized monitoring
- Clinical data access controls

## 11. Clinical Disclaimer

The application is not intended for clinical diagnosis,
treatment decisions, or independent medical advice.

The project does not claim regulatory approval,
HIPAA compliance, or production clinical readiness.
