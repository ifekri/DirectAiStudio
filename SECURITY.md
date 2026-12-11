# Security Policy

## Scope

**DirectAiStudio** is a documentation-first Agent Skills and plugin repository (Markdown skills, JSON manifests, SVG assets, and a local Python validation script). Even though it does not run a networked backend, prompt-injection payloads, malicious links, or unsafe script changes in skills or CI workflows are treated as security issues.

## Supported Versions

| Version | Supported |
| :--- | :--- |
| `1.x` (`main`) | Yes |

## Reporting a Vulnerability

If you discover a security concern—such as an unsafe instruction/prompt-injection pattern in a skill, a malicious external URL, or a CI workflow vulnerability—please **do not** open a public issue.

Instead:

1. Use GitHub's **Private Vulnerability Reporting** ("Report a vulnerability" under the **Security** tab of `ifekri/DirectAiStudio`), if enabled.
2. Otherwise, contact the maintainer directly via GitHub ([@ifekri](https://github.com/ifekri)) with:
   - Affected file path(s) and line number(s)
   - Description of the issue and potential impact
   - Suggested remediation (if available)

We aim to acknowledge reports within 72 hours and coordinate a fix promptly.
