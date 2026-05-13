# pm-interview-prep-coach

[中文说明](./README.zh-CN.md)

A reusable Codex skill for structured product-manager interview preparation.

This skill is built for PM interview scenarios where a flat question bank is not enough. It first diagnoses what a JD is truly hiring for, translates that into concrete day-to-day work, maps the role to the candidate's project evidence, and then generates targeted interview-prep outputs.

## What it helps with

- role diagnosis
- project-evidence mapping
- 1-minute self-introduction
- realistic mock Q&A in interviewer order
- high-probability follow-up chains
- reverse-question preparation
- revision guidance from prior interview retrospectives

## Best fit

This first version is optimized for:

- AI product roles
- growth product roles
- commercialization product roles
- platform / tool / workflow PM roles
- SaaS / productivity product roles
- international / overseas PM roles

It is especially useful when the candidate has:

- multiple projects but no clear interview narrative
- adjacent experience that must be translated into transferable evidence
- prior interview feedback that should be folded into the next prep round

## Core workflow

Default sequence:

1. Judge what the JD is truly hiring for
2. Translate the JD into concrete work
3. Break down core capability requirements
4. Map those requirements to candidate project evidence
5. Mark strengths, risks, and gaps
6. Generate a 1-minute self-introduction
7. Generate the highest-probability question chain
8. Generate reference answers
9. Generate reverse questions
10. Output interview-risk reminders

## Output modes

The skill supports these default output modes:

- `岗位诊断版`
- `面试小抄版`
- `Mock问答版`
- `复盘修正版`

## Example prompts

- `帮我准备这个岗位面试`
- `根据 JD 出一版 mock`
- `把这份 JD 映射到我的项目经历`
- `结合我之前复盘帮我准备`
- `帮我做一版 1 分钟介绍 + 高概率追问`

## Repository structure

```text
pm-interview-prep-coach/
├── SKILL.md
├── README.md
├── .gitignore
└── references/
    ├── jd-diagnosis.md
    ├── project-evidence-mapping.md
    ├── mock-question-design.md
    ├── star-and-answer-structure.md
    ├── reverse-questions.md
    ├── failure-patterns.md
    └── output-templates.md
```

## Design principles

- Diagnose before generating answers
- Prefer project evidence over abstract traits
- Translate JD language into concrete work
- Distinguish `strong evidence` from `transferable evidence`
- Prefer realistic, defensible framing over perfect-sounding framing

## Non-goals

This repository does **not** try to cover:

- non-PM interview domains in depth
- coding / algorithm interview prep
- fabricated storytelling without candidate evidence
- pure resume rewriting with no interview objective

## Public vs private materials

This repository contains the public skill only.

Keep these outside the public repo:

- candidate-specific resumes
- private interview notes
- company-specific sensitive retrospectives
- personal story banks that should not be published

## Language

The skill is Chinese-first, but it is designed to work naturally with English PM, growth, and commercialization terminology.

## License

MIT
