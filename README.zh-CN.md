# pm-interview-prep-coach

[![English](https://img.shields.io/badge/Language-English-blue)](./README.md)
[![Chinese](https://img.shields.io/badge/Language-Chinese-red)](./README.zh-CN.md)

一个可复用的 Codex skill，用来做结构化的产品经理面试准备。

这个 skill 不是单纯吐题库，而是先判断 JD 真正在招什么人，再把岗位要求翻译成具体工作内容，最后映射到候选人的项目证据，生成针对性的面试准备材料。

## 它在招聘流程里适合用在哪

这个 skill 主要服务的是 **已经通过简历筛选** 之后的阶段。

它最适合的使用场景是：

1. 候选人已经通过简历筛选
2. 已经约到一面
3. 需要基于 JD 和简历做定向准备
4. 完成一面
5. 写一份面试复盘
6. 再用复盘去修正下一轮准备

也就是说，这个 skill 主要覆盖的是这条链路：

`通过简历筛选 -> 一面准备 -> 一面完成 -> 复盘 -> 下一轮优化`

## 它解决什么问题

- 岗位诊断
- 项目证据映射
- 1 分钟自我介绍
- 更接近真实面试顺序的 mock 问答
- 高概率追问链
- 反问问题准备
- 基于旧复盘的修正版准备

## 适用场景

第一版主要适合这些产品经理岗位：

- AI 产品
- 增长产品
- 商业化产品
- 平台 / 工具 / 工作流产品
- SaaS / 效率产品
- 国际化 / 出海相关产品

尤其适合这些情况：

- 项目很多，但没有清晰的面试主线
- 经历是“相邻经验”，需要翻译成可迁移证据
- 之前面试踩过坑，希望把旧复盘真正用到下一场准备里
- 用户提供的是 PDF 简历，需要先转换成可读文本

## 如何安装

### 方式一：作为本地 Codex skill 安装

把这个仓库复制到本地 Codex skills 目录：

```bash
mkdir -p ~/.codex/skills
cp -R pm-interview-prep-coach ~/.codex/skills/
```

最终目录应类似：

```text
~/.codex/skills/pm-interview-prep-coach/
```

### 方式二：直接 clone 到 skills 目录

```bash
mkdir -p ~/.codex/skills
cd ~/.codex/skills
git clone https://github.com/xiaotiancaixmy/pm-interview-prep-coach.git
```

## 如何使用

典型使用方式：

1. 提供 JD
2. 提供简历、经历摘要，或者 PDF 简历
3. 如有过往面试复盘，也一并提供
4. 指定想要的输出类型，例如：
   - `简历判断版`
   - `岗位诊断版`
   - `面试小抄版`
   - `Mock问答版`
   - `复盘修正版`

推荐顺序：

1. 先做 `简历判断版`
2. 再做 `岗位诊断版`
3. 再生成 `面试小抄版`
4. 再生成 `Mock问答版`
5. 面试结束后生成 `复盘修正版`

## 在什么场景下会触发这个 skill

当用户已经进入真实的面试准备流程，并出现下面这类请求时，这个 skill 就应该触发：

- `帮我准备这个岗位面试`
- `根据 JD 出一版 mock`
- `把这份 JD 映射到我的项目经历`
- `判断这版简历是不是在帮我拿下面试`
- `结合我之前复盘帮我准备`
- `我已经过了简历筛选，需要准备一面`
- `我刚面完，帮我复盘并修正下一轮回答`

它最适合的场景是：

- 已经通过简历筛选
- 已经约到一面，或者一面刚结束
- 岗位是产品经理相关岗位
- 用户需要的是结构化、基于证据的准备，而不是泛泛的面试建议

## 核心工作流

默认顺序：

1. 先判断候选人背景和当前产品经理身份
2. 判断 JD 真正在招什么人
3. 把 JD 翻译成“这份工作具体要做什么”
4. 拆岗位核心能力要求
5. 判断这版简历是在加分还是减分
6. 映射到候选人的项目证据
7. 标出强项、风险点和缺口
8. 生成 1 分钟自我介绍
9. 生成高概率问题链
10. 生成参考回答
11. 生成反问问题
12. 输出面试风险提醒

## 支持的输出模式

- `简历判断版`
- `岗位诊断版`
- `面试小抄版`
- `Mock问答版`
- `复盘修正版`

## 示例提问

- `帮我准备这个岗位面试`
- `根据 JD 出一版 mock`
- `把这份 JD 映射到我的项目经历`
- `结合我之前复盘帮我准备`
- `帮我做一版 1 分钟介绍 + 高概率追问`

## 仓库结构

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

## PDF 简历支持

如果用户给的是 PDF 简历，先解析，再做诊断：

```bash
python scripts/extract_resume_pdf.py /path/to/resume.pdf
python scripts/extract_resume_pdf.py /path/to/resume.pdf --json
```

## 设计原则

- 先诊断，再生成回答
- 优先用项目证据，不靠空泛特质
- 把 JD 语言翻译成具体工作内容
- 区分 `强证据` 和 `可迁移证据`
- 优先真实、能自洽、能防追问的表述

## 不做什么

这个仓库 **不打算** 覆盖：

- 简历筛选前的海投策略
- 非产品经理岗位的完整面试体系
- 算法 / 研发深技术面试
- 没有项目证据时的“凭空包装”
- 没有面试目标的纯简历文案改写

## 公共内容和私有内容的边界

这个仓库只放公开 skill 本体。

这些内容建议继续留在私有工作区，不放进公开仓库：

- 候选人定制简历
- 私人面试笔记
- 公司级敏感复盘
- 不适合公开的个人故事库

## 语言

这个 skill 默认中文输出，但会自然支持英文的 PM、增长、商业化术语。

## License

MIT
