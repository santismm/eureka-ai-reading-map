# Security Policy

## Scope

This repository is a **curated knowledge resource**: structured YAML data plus
a small Python generator that renders Markdown and SVG. It ships no credentials
and makes **no network calls** — the generator only reads local files and writes
local output.

## Reporting a vulnerability

If you find a security issue (for example in the generator, a parsing path, or a
dependency), please **do not open a public issue**.

Use GitHub's [private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)
(the **Security → Report a vulnerability** tab on this repo). I aim to acknowledge
reports within 5 business days.

## Notes for adopters

- YAML is parsed with `yaml.safe_load` only — never `yaml.load`.
- The data files contain only public titles and URLs; no confidential client or
  employer information is present.
- Never commit a real `.env`; use `.env.example` as the template (this project
  reads no environment variables).
