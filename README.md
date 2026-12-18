![Forward Deployed Engineering · Zero to Production](banner.svg)

[![Course checks](https://github.com/decodified-tech/forward-deployed-engineering/actions/workflows/check.yml/badge.svg)](https://github.com/decodified-tech/forward-deployed-engineering/actions/workflows/check.yml)
[![Code MIT](https://img.shields.io/badge/code-MIT-116456)](LICENSE)
[![Lessons CC BY 4.0](https://img.shields.io/badge/lessons-CC_BY_4.0-214455)](LICENSE-CONTENT.md)

# Forward Deployed Engineering · Zero to Production

**Learn to turn a customer's problem into working software.** Start with a library that lists two closing times. Finish by deciding whether a support team can safely use an AI assistant.

[Find your starting point](START-HERE.md) · [Ten projects](projects.md) · [Real deployments and outages](cases.md) · [YouTube lessons](videos.md) · [Glossary](glossary.md)

A forward deployed engineer works with customers to understand a task, build a solution in their environment and measure the results. This course focuses on AI deployments. No programming experience is required to begin. The coding labs use Python 3.10+ and run locally without API keys.

[100-day challenge](challenge.md) · [Runnable AI labs](ai.md) · [Interactive course website](https://decodified-tech.github.io/forward-deployed-engineering/) · [Offline download](https://github.com/decodified-tech/forward-deployed-engineering/raw/refs/heads/main/docs/index.html)

Use the website, or open the downloaded HTML in your browser, to search lessons and track progress on your device. [Hosting instructions](PUBLISH.md).

## Course map

```mermaid
flowchart LR
    A[00–04 · Build a program] --> B[05–09 · Evaluate AI]
    B --> C[10–13 · Integrate and monitor]
    C --> D[14–16 · Design a pilot]
    D --> E[17–18 · Demonstrate and defend]
```

The five stages build on each other: write and run programs, evaluate AI, connect systems, design a pilot, then demonstrate and defend a deployment decision.

Copy this checklist to your notes. Mark a lesson complete when you can do its exercise and explain the answer to someone else.

### Build your first program

- [ ] [00 · Files, folders and commands](00.md)
- [ ] [01 · Python, tests and Git](01.md)
- [ ] [02 · Tables, SQL and JSON](02.md)
- [ ] [03 · Web requests and APIs](03.md)
- [ ] [04 · From laptop to deployment](04.md)

### Understand and evaluate AI

- [ ] [05 · Math for making decisions](05.md)
- [ ] [06 · Learning from examples](06.md)
- [ ] [07 · How language models generate text](07.md)
- [ ] [08 · Model selection and output contracts](08.md)
- [ ] [09 · Retrieval and grounded answers](09.md)

### Connect and operate systems

- [ ] [10 · Tools, workflows and MCP](10.md)
- [ ] [11 · Enterprise integrations](11.md)
- [ ] [12 · Security and governance](12.md)
- [ ] [13 · Reliability and releases](13.md)

### Work with customers

- [ ] [14 · Customer discovery](14.md)
- [ ] [15 · Costs and adoption](15.md)
- [ ] [16 · Voice and multimodal systems](16.md)
- [ ] [17 · Capstone deployment](17.md)
- [ ] [18 · Portfolio and interviews](18.md)

## Start with the deployment challenge

Already comfortable with Python and SQL? Open the [four-week field guide](field-guide.md) and use the [pilot templates](templates.md). Run these commands from the extracted folder.

```sh
python3 workshop.py
python3 lab.py
python3 -m unittest -v
```

The retrieval experiment answers twice as many questions after a small change. Find the new error before reading the [walkthrough](lab.md).

## How to read the examples

The exercises use fictional data. [Case studies](cases.md) separate reported events from our interpretation. [References](references.md) and [contribution guidelines](CONTRIBUTING.md) explain how to check and improve the material.
