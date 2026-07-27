![Saransh Rana — Head of Security at Composio, founder of Burrow](banner.svg)

`SR-004` · Head of Security at **[Composio](https://composio.dev)** · Founder, **[Burrow](https://burrow.run)** · Bengaluru

I find the things in production that nobody wanted found, then build the controls that stop them happening twice.

Right now that means AI agents which write, commit and deploy their own code with no human in the loop. They do not read the security policy, and asking them nicely does not scale. So I built the thing that decides what an agent is allowed to do before it does it.

Before this: five years making a payments company safe under PCI DSS and RBI, then multi-cloud security at streaming scale. The job has not really changed — only the thing doing the deploying has.

---

### `SIDE A` — OPEN SOURCE

| | | |
|:--|:--|:--|
| **01** | **[aws-security-mcp](https://github.com/groovyBugify/aws-security-mcp)** `84★` | An MCP server that wires an AI assistant straight into GuardDuty, IAM, Access Analyzer and Inspector — so you audit an account by asking a question rather than remembering which of a hundred API calls answers it. |
| **02** | **[aws-inspector-mcp](https://github.com/groovyBugify/aws-inspector-mcp)** | Inspector findings and vulnerability management, same idea, narrower blast radius. |
| **03** | **[egress-data-mapping](https://github.com/groovyBugify/egress-data-mapping)** | Maps everything leaving your AWS NAT gateways via VPC Flow Logs. The research below started here. |
| **04** | **[DIAL](https://github.com/CRED-CLUB/DIAL)** `95★` | Misconfiguration detection built entirely on AWS managed services. Written at CRED, presented at Ekoparty. |
| **05** | **[aws-federated-login](https://github.com/groovyBugify/aws-federated-login)** | Turns STS credentials into a console login link. Small, and I use it constantly. |

---

### `SIDE B` — RESEARCH

The same recurring discovery, over and over: the important thing was never actually being watched.

- **Bypassing GuardDuty runtime detection** — the thing watching your containers is only watching some of your containers. *Nobody was thrilled to hear it, least of all me.*
- **Exfiltrating ECS task metadata credentials** — your production credentials are about one small bash script away from being somebody else's production credentials. *Took an afternoon. Should not have.*
- **Bypassing CloudTrail detection via AppStream** — your audit log is the record of what happened, right up until the part where it quietly is not.
- **Persistence via shared sessions on GCP Cloud Workstations** — you logged out. The session did not.
- **Tracking outbound traffic from NAT gateways** — everything leaves through one door, and for years nobody had checked who was walking out of it. *Turns out: a lot of things.*
- **Horizontal privilege escalation via AWS CLI aliases** — a config file you have never opened can run commands as you. *Sleep well.*

All responsibly disclosed. Full write-ups at **[saranshrana.com](https://saranshrana.com)**.

---

### `NEW MATERIAL` — AI & AGENT SECURITY

**[Burrow](https://burrow.run)** — a runtime security platform for AI agents. CrowdStrike, but the endpoint is an agent. It sits between an agent and the action it is about to take, decides whether that action is allowed, and blocks it in-line if it is not. Policy engine, ML threat detection, SDKs across ~20 agent frameworks, hooks into 10 AI coding tools. *Everything else in this space finds out afterwards.*

**The agent security baseline** — most code where I work is now written in AI coding sessions, and an instruction file cannot stop an agent doing something, it can only ask. So enforcement lives in `PreToolUse` hooks that intercept commit, push and PR creation inside every agent session, run the scanners, and refuse the command until it passes. Shipped fleet-wide by MDM so it reinstalls itself if removed. *Instruction files ask nicely. Hooks do not.*

**Autonomous remediation routines** — agent routines that close findings instead of filing them. One patches dependency and image CVEs and opens the PR. Another pulls HIGH cloud misconfigurations, verifies each against the live account, works out the blast radius of fixing it, and raises an IaC pull request. *Nothing mutates without a rollback snapshot and one human approval.*

---

### `TOUR`

| | |
|:--|:--|
| 2025 | **DEF CON 33** — Cloud Village |
| 2023 | **Black Hat USA** — Briefings, and Arsenal |
| 2022 | **Ekoparty** — Buenos Aires |
| 2021 | **NoNameCon** — Kyiv |
| — | AWS Summit India · GotRoot KPMG |

Recordings on [saranshrana.com](https://saranshrana.com). All of them are me explaining something I broke first.

---

### `CREDITS`

**Acknowledged by** Apple · AT&T · Palo Alto Networks · Trustpilot · OYO — and one CVE in libssh, which is the closest thing this industry has to a framed certificate.

**Published in** AWS Security Digest · TL;DR Sec &nbsp;&nbsp;·&nbsp;&nbsp; **Certified** AWS Community Builder · CKA

**Working on** security architecture · AI & agent security · cloud security posture · DevSecOps and supply chain · detection engineering and IR · PCI DSS v4.0, ISO 27001, SOC 2

---

**[saranshrana.com](https://saranshrana.com)** &nbsp;·&nbsp; **[LinkedIn](https://linkedin.com/in/saranshrana)** &nbsp;·&nbsp; **[Résumé](https://saranshrana.com/resume.pdf)** &nbsp;·&nbsp; **[Burrow](https://burrow.run)**

<sub>Nothing here is a live vulnerability, an unpatched issue, or my current employer's problem — that would be a very different kind of profile, and a much shorter career.</sub>
