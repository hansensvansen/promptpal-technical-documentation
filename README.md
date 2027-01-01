# PromptPal | Technical Documentation Portfolio
[![DITA source checks](https://github.com/hansensvansen/promptpal-technical-documentation/actions/workflows/documentation-check.yml/badge.svg)](https://github.com/hansensvansen/promptpal-technical-documentation/actions/workflows/documentation-check.yml)

A structured-authoring case study for an AI-assisted prompt-writing learning prototype. This portfolio demonstrates how a working product can be documented, reviewed, versioned and published.

**Application:** [PromptPal](https://prompt-pal-path.lovable.app/)  
**Documentation status:** Revision 1.0 draft — publication and live behavior review pending.

## Start here

- [Published User and Technical Guide (PDF)](Publication/PromptPal%20_%20User%20and%20Technical%20Guide.pdf)
- [DITA publication map](dita/manual.ditamap) — modular single-source publication.
- [System overview](dita/system-overview.dita) — conceptual function model.
- [Sample task](dita/analyze-prompt.dita) — procedure, prerequisites and expected result.
- [Assessment reference](dita/evaluation-criteria.dita) — six observed criteria and categories.
- [Troubleshooting](dita/troubleshooting.dita) — symptom/action matrix.
- [Documentation review and test plan](quality/verification-plan.md).
- [Publication instructions](publication/README.md).
- [Revision history](CHANGELOG.md).

## Original Markdown documentation

- [System overview](docs/system-overview.md)
- [User guide](docs/user-guide.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Maintenance](docs/maintenance.md)

## Documentation engineering

- DITA concept, task and reference topics organized in a publication map.
- Cross-topic references and reusable content (conref).
- Versioned sources and a reproducible conceptual workflow diagram.
- Traceable claims, review criteria and explicit evidence boundaries.
- PDF and HTML publication from the same XML source using Oxygen / DITA Open Toolkit.
- Lightweight XML and link checks with a standard-library Python script.

The checks do not replace formal DITA validation or manual review. Draft review criteria are not completed test results.

## Author and review

Product project: Hanna Jingfors.  
Documentation revision: AI-assisted draft prepared for review and validation by the portfolio owner.  
See the [verification plan](quality/verification-plan.md) before publishing or tagging a release.
