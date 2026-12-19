
# Security and Privacy

## 1. Project Scope

Healthcare-AI-RAG is a synthetic-data educational prototype.

It is not a certified medical system and does not claim compliance with healthcare privacy or medical device regulations.

## 2. Data Restrictions

Do not commit or process:

- Real patient records
- Protected health information
- Confidential employer data
- Proprietary clinical guidelines
- Internal evaluation datasets
- Production credentials

## 3. Secret Management

Store credentials in a private local `.env` file or an appropriate secret manager.

Publish only sanitized configuration templates.

Never include real API keys in:

- Python source files
- Markdown documentation
- JSON examples
- Screenshots
- Notebook outputs
- Logs
- Git commits

## 4. Git Secret Protection

Adding `.env` to `.gitignore` does not remove previously committed credentials.

If a credential is exposed:

1. Revoke or rotate the credential.
2. Identify affected commits.
3. Remove the secret from tracked files.
4. Remove it from affected Git history.
5. Verify the cleaned repository.
6. Coordinate history changes with collaborators.
7. Retry publication only after remediation.

Do not bypass GitHub push protection to publish a real credential.

## 5. Prompt Injection

Retrieved clinical documents must be treated as untrusted data.

The application should:

- Separate system instructions from evidence.
- Restrict model tool permissions.
- Validate output structure.
- Verify clinical values against evidence.
- Reject unsupported source identifiers.
- Avoid executing instructions embedded in documents.

Prompt engineering alone cannot guarantee injection resistance.

## 6. Patient Isolation

Production-oriented patient isolation requires:

- Authentication
- Authorization
- Patient-scoped retrieval
- Validated metadata
- Tenant-aware caching
- Access-controlled indexes or equivalent safeguards

The current synthetic-data prototype is not a production access-control boundary.

## 7. Logging

Logs should contain only necessary operational information.

Avoid logging:

- Credentials
- Authentication tokens
- Full clinical records
- Confidential prompts
- Unnecessary user identifiers

## 8. Human Review Security

Review interfaces should enforce:

- Reviewer authentication
- Role-based authorization
- Decision audit trails
- Controlled state transitions
- Protection against duplicate submissions

## 9. Dependency Security

Maintain a documented dependency list.

Review dependency updates and security findings.

Test changes before upgrading critical libraries.

## 10. Deployment Security

Production deployment would require:

- HTTPS
- Secure identity management
- Network restrictions
- Secret management
- Request rate limits
- Audit logging
- Backup and recovery
- Security monitoring
- Independent validation

## 11. Responsible Disclosure

Do not publish exploitable credentials or sensitive records in public GitHub issues.

Report suspected security issues privately to the repository owner.

## 12. Clinical Safety

The application must not be used for diagnosis, treatment recommendations or real patient care decisions.

Human review and groundedness checks reduce selected risks but do not establish clinical safety.