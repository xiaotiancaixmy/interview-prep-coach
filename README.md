# pm-interview-prep-coach

[![English](https://img.shields.io/badge/Language-English-blue)](./README.md)
[![Chinese](https://img.shields.io/badge/Language-Chinese-red)](./README.zh-CN.md)

A reusable Codex skill for structured product-manager interview preparation.

This skill is built for PM interview scenarios where a flat question bank is not enough. It first diagnoses what a JD is truly hiring for, translates that into concrete day-to-day work, maps the role to the candidate's project evidence, and then generates targeted interview-prep outputs.

## Where it fits in the hiring funnel

This skill is designed primarily for the stage **after the candidate has already passed resume screening**.

Its strongest use case is:

1. the candidate has passed the resume screen
2. a first-round PM interview is scheduled
3. the candidate needs targeted preparation based on the JD and resume
4. the candidate completes the first-round interview
5. the candidate writes a retrospective
6. the next prep round is improved using that retrospective

In short, this skill is built for the workflow:

`resume-screen passed -> first-round prep -> first-round interview -> retrospective -> next-round improvement`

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
- a resume PDF that must be converted into readable interview input first

## Installation

### Option 1: install as a local Codex skill

Copy this repository into your local Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R pm-interview-prep-coach ~/.codex/skills/
```

The final path should look like:

```text
~/.codex/skills/pm-interview-prep-coach/
```

### Option 2: clone directly into the skills directory

```bash
mkdir -p ~/.codex/skills
cd ~/.codex/skills
git clone https://github.com/xiaotiancaixmy/pm-interview-prep-coach.git
```

## How to use

Typical usage flow:

1. provide the JD
2. provide the resume, experience summary, or resume PDF
3. optionally provide a prior interview retrospective
4. ask for one of the structured outputs:
   - `Resume Judgment`
   - `Role Diagnosis`
   - `Interview Cheat Sheet`
   - `Mock Q&A`
   - `Retrospective Revision`

Recommended usage sequence:

1. run `Resume Judgment`
2. run `Role Diagnosis`
3. generate `Interview Cheat Sheet`
4. generate `Mock Q&A`
5. after the interview, generate `Retrospective Revision`

## Trigger scenarios

This skill should trigger when the user is already in a real interview-prep workflow and asks things like:

- `help me prepare for this PM interview`
- `build a mock interview from this JD`
- `map this JD to my project experience`
- `judge whether this resume version helps`
- `use my prior interview retrospective`
- `I have passed resume screening and need first-round prep`
- `I finished the interview, help me review and improve`

It is most appropriate when:

- the user has already passed resume screening
- a first-round interview is scheduled or just completed
- the role is a PM role
- the user needs structured, evidence-based preparation instead of generic interview tips

## Core workflow

Default sequence:

1. Understand the candidate background first
2. Judge what the JD is truly hiring for
3. Translate the JD into concrete work
4. Break down core capability requirements
5. Judge whether the resume is helping or hurting
6. Map those requirements to candidate project evidence
7. Mark strengths, risks, and gaps
8. Generate a 1-minute self-introduction
9. Generate the highest-probability question chain
10. Generate reference answers
11. Generate reverse questions
12. Output interview-risk reminders

## Output modes

The skill supports these default output modes:

- `Resume Judgment`
- `Role Diagnosis`
- `Interview Cheat Sheet`
- `Mock Q&A`
- `Retrospective Revision`

## Example prompts

- `help me prepare for this PM interview`
- `build a mock interview from this JD`
- `map this JD to my project experience`
- `use my prior interview retrospective`
- `write a 1-minute PM intro with likely follow-ups`

## Repository structure

```text
pm-interview-prep-coach/
├── SKILL.md
├── README.md
├── README.zh-CN.md
├── .gitignore
├── references/
│   ├── candidate-background-intake.md
│   ├── jd-diagnosis.md
│   ├── project-evidence-mapping.md
│   ├── mock-question-design.md
│   ├── resume-judgment.md
│   ├── star-and-answer-structure.md
│   ├── reverse-questions.md
│   ├── failure-patterns.md
│   └── output-templates.md
└── scripts/
    └── extract_resume_pdf.py
```

## PDF resume support

If the user provides a resume PDF, parse it first:

```bash
python scripts/extract_resume_pdf.py /path/to/resume.pdf
python scripts/extract_resume_pdf.py /path/to/resume.pdf --json
```

## Design principles

- Diagnose before generating answers
- Prefer project evidence over abstract traits
- Translate JD language into concrete work
- Distinguish `strong evidence` from `transferable evidence`
- Prefer realistic, defensible framing over perfect-sounding framing

## Non-goals

This repository does **not** try to cover:

- cold application strategy before resume screening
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
