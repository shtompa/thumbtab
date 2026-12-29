# Security Policy

## Supported Versions

Security fixes are applied to the latest release on `main`:

| Version | Supported |
| ------- | --------- |
| `1.0.x` | Yes |
| `< 1.0` | No |

## Reporting a Vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities.

Instead, report vulnerabilities privately using **GitHub Private Vulnerability Reporting**:

1. Open the repository **Security** tab on GitHub.
2. Click **Report a vulnerability**.
3. Include a clear description, affected file(s) or skill(s), reproduction steps, and potential impact.

## What to Expect

- **Acknowledgement:** within 3 business days
- **Initial assessment:** within 7 business days
- **Fix & disclosure:** coordinated privately, then credited in the release notes unless you prefer to remain anonymous

## Security Standards for This Repository

- Helper scripts must use the Python 3 standard library only — no third-party runtime dependencies or hidden network calls.
- GitHub Actions are pinned to full commit SHAs with least-privilege permissions and `persist-credentials: false`.
- Secret scanning, push protection, Dependabot updates, CodeQL code scanning, and branch rulesets protect `main`.
