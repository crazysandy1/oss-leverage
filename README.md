# OSS Leverage

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-compatible-6C5CE7)](https://skills.sh/)
[![OpenCode](https://img.shields.io/badge/OpenCode-compatible-111111)](https://opencode.ai/docs/skills/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Research before reinventing. Reuse before rebuilding. Integrate selectively.**

`oss-leverage` is a production-minded coding-agent skill that helps agents discover, evaluate, and selectively adopt open-source software to accelerate implementation—without blindly copying entire repositories or importing unnecessary infrastructure.

It acts as a senior software architect, OSS researcher, and security-minded implementation engineer.

## What it does

When assigned a feature or project, the skill guides an agent to:

- Inspect the existing project architecture, stack, dependencies, deployment model, and constraints before searching.
- Decompose requirements into reusable capability-sized units.
- Research credible OSS repositories, packages, SDKs, algorithms, UI components, and implementation patterns.
- Compare **build vs adopt vs adapt vs fork vs defer**.
- Evaluate license compatibility, provenance, maintenance, CVEs, supply-chain exposure, and transitive dependencies.
- Select the smallest useful component instead of copying an entire codebase.
- Keep business logic, authorization, data ownership, and product-specific behavior project-owned.
- Integrate behind sensible boundaries with tests, observability, rollout, and rollback.
- Verify production constraints: reliability, performance, scalability, privacy, deployment, and operational ownership.
- Produce an evidence-based decision and adoption report.

## Installation

### Recommended: Agent Skills CLI

The repository follows the open [Agent Skills](https://agentskills.io/) format and is installable through the Skills CLI.

**Install for OpenCode only:**

```bash
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent opencode
```

**Install for a different supported coding agent:**

```bash
npx skills add crazysandy1/oss-leverage --skill oss-leverage
```

The CLI detects available agents and lets you choose where to install. To target an agent explicitly, use its agent ID:

```bash
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent claude-code
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent codex
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent cursor
```

**Install globally** (available across projects):

```bash
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent opencode --global
```

**Install non-interactively:**

```bash
npx skills add crazysandy1/oss-leverage --skill oss-leverage --agent opencode --yes
```

> The Skills CLI requires a supported Node.js version. Check the [CLI documentation](https://github.com/vercel-labs/skills) for current runtime requirements and supported agent IDs.

### OpenCode: manual installation

Project-level installation:

```bash
mkdir -p .opencode/skills/oss-leverage
curl -fsSL https://raw.githubusercontent.com/crazysandy1/oss-leverage/main/skills/oss-leverage/SKILL.md \
  -o .opencode/skills/oss-leverage/SKILL.md
```

Global installation:

```bash
mkdir -p ~/.config/opencode/skills/oss-leverage
curl -fsSL https://raw.githubusercontent.com/crazysandy1/oss-leverage/main/skills/oss-leverage/SKILL.md \
  -o ~/.config/opencode/skills/oss-leverage/SKILL.md
```

OpenCode also supports project skills under `.agents/skills` and `.claude/skills`. See the [OpenCode skills documentation](https://opencode.ai/docs/skills/).

### Manual installation for other agents

Use the canonical file:

```text
skills/oss-leverage/SKILL.md
```

Copy the `oss-leverage` directory into the agent's supported skills directory. For agents that support the Agent Skills convention, the common project path is:

```text
.agents/skills/oss-leverage/SKILL.md
```

Consult the target agent's documentation for its exact discovery path.

## Usage

Once installed, invoke it in your coding-agent session:

```text
@oss-leverage
```

Example task:

```text
@oss-leverage

Inspect this project and identify OSS leverage opportunities for the
feature I assigned.

Research credible candidates. Compare build vs adopt vs adapt.
Check exact licenses, maintenance, security advisories, provenance,
compatibility, operational burden, and production readiness.

Do not copy entire repositories. Reuse the smallest useful components,
keep business logic and security boundaries project-owned, integrate
incrementally, run relevant tests, and report evidence, risks,
deployment requirements, and rollback strategy.
```

The skill can also be loaded by an agent's native skill picker using the ID `oss-leverage`.

## Operating principles

| Principle | Rule |
|---|---|
| Leverage, not duplication | Reuse focused components, not entire codebases by default. |
| Production first | Evaluate reliability, scalability, observability, deployment, and recovery. |
| Security first | Review provenance, CVEs, dependency trees, permissions, and supply-chain risks. |
| License-aware | Verify the exact version's license and preserve required notices. |
| Project ownership | Keep domain rules, authorization, data policy, and product workflows under project control. |
| Reversible adoption | Use narrow adapters, pinned versions, staged rollout, and rollback paths. |
| Evidence-based | Separate verified facts from maintainer claims, inference, and unknowns. |

## What it explicitly avoids

- Blindly cloning or copying complete applications.
- Adding dependencies for trivial functionality already provided by the project or language.
- Choosing based only on stars, downloads, popularity, or demos.
- Copying code without verifying its license and provenance.
- Ignoring transitive dependencies, install scripts, binaries, or telemetry.
- Trusting third-party code with unnecessary secrets, permissions, or customer data.
- Calling something production-ready because it compiles or passes a local demo.
- Hiding unknowns or claiming checks were run when they were not.
- Silently waiving security, privacy, legal, or compliance blockers.

## Repository layout

```text
.
├── .opencode/
│   └── skills/
│       └── oss-leverage/
│           └── SKILL.md       # OpenCode-native copy
├── skills/
│   └── oss-leverage/
│       └── SKILL.md           # Canonical Agent Skills package
├── .github/
│   └── workflows/
│       └── validate.yml
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

The canonical skill is `skills/oss-leverage/SKILL.md`. The `.opencode` copy exists for direct OpenCode installation and is checked for parity by CI.

## Compatibility and marketplaces

This repository uses the portable `SKILL.md` format and the conventional `skills/<skill-name>/SKILL.md` layout used by the Agent Skills ecosystem.

- **OpenCode:** native `.opencode/skills/oss-leverage/SKILL.md`; also supports the Agent Skills-compatible install locations.
- **Skills CLI / skills.sh:** install from this GitHub repository with `npx skills add`.
- **Other coding agents:** install through the Skills CLI where the agent is supported, or copy the canonical skill into that agent's documented skills directory.

Marketplace indexing and installation are controlled by the relevant marketplace/CLI. A compatible repository is not automatically listed in every marketplace; submit or register it with each marketplace if required.

## Updating

Update with the Skills CLI:

```bash
npx skills update
```

Or rerun the install command to fetch the repository's current version.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Security

If you discover a security issue in this skill or its distribution, follow [SECURITY.md](SECURITY.md). The skill itself does not execute candidate OSS code; it instructs the coding agent to treat external repositories and package contents as untrusted input.

## License

MIT. See [LICENSE](LICENSE).
