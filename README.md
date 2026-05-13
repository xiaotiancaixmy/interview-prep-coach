# interview-prep-coach

A reusable Codex skill for structured product-manager interview preparation.

This skill is designed for PM interview scenarios where the user needs more than a flat question bank. It first diagnoses what a JD is truly hiring for, translates that into concrete day-to-day work, maps the role to the candidate's project evidence, and then generates targeted prep outputs such as:

- role diagnosis
- 1-minute self-introduction
- project evidence mapping
- high-probability question chains
- mock Q&A in realistic interviewer order
- reverse questions
- revision guidance from prior interview retrospectives

## Best fit

This first version is optimized for:

- AI product roles
- growth roles
- commercialization roles
- platform / tool / workflow product roles
- SaaS / productivity product roles
- international / overseas PM roles

## Repository structure

```text
interview-prep-coach/
├── SKILL.md
└── references/
    ├── jd-diagnosis.md
    ├── project-evidence-mapping.md
    ├── mock-question-design.md
    ├── star-and-answer-structure.md
    ├── reverse-questions.md
    ├── failure-patterns.md
    └── output-templates.md
```

## What the skill does

Default workflow:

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

## Example prompts

- `帮我准备这个岗位面试`
- `根据 JD 出一版 mock`
- `把这份 JD 映射到我的项目经历`
- `结合我之前复盘帮我准备`
- `帮我做一版 1 分钟介绍 + 高概率追问`

## Notes

- This repository contains the public skill only.
- Candidate-specific resumes, interview notes, and private retrospectives should stay outside the public repo.
- The skill is Chinese-first, but works well with English PM / growth terminology.
