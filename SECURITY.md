# Security policy

ParcelPilot is a demo application. Please report vulnerabilities privately via
**Security → Report a vulnerability** (GitHub private vulnerability reporting) rather than
opening a public issue.

Security controls on this repository:

- **CodeQL** code scanning (default setup) with **Copilot Autofix** on pull requests
- **Secret scanning** with **push protection**
- **Dependabot** alerts, security updates and grouped version updates (`uv`, GitHub Actions)
- **Dependency review** on every pull request (fails on high-severity vulnerabilities)
- **Rulesets** on `main`: pull requests required, CI and code scanning must pass
- Actions pinned to full commit SHAs, least-privilege `GITHUB_TOKEN` permissions
