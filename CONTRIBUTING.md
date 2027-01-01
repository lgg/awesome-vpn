# Contributing

[← Back to README](README.md)

Thanks for helping keep Awesome VPN accurate, diverse and useful.

## Scope

Accepted: maintained VPN and proxy implementations, client GUIs, self-hosted management panels, subscription tools, DNS and tunneling infrastructure, DPI circumvention, diagnostics, privacy/security measurements, routing datasets, configuration examples, technical documentation, and specialist forums.

Not accepted: affiliate VPN rankings, referral campaigns, leaked subscriptions/credentials, unverified free node collections, suspicious binaries without an official upstream, crypto or gambling promotions, unrelated generic apps, and copies of other awesome lists without added verification.

## Commercial promotion and project links

Awesome VPN is a curated technical directory, not an advertising channel for VPN providers or other commercial services.

- **Independent utility comes first.** A project must provide meaningful technical value beyond promoting a paid service. A provider's ownership, funding or sponsorship does not by itself disqualify an otherwise useful project.
- **Link to the software, not the sales funnel.** Prefer the official public source repository (GitHub or an equivalent code host). Provider-developed tools submitted to the list must link directly to their public source repository, not to the provider's marketing site, lead-generation page or branded promotional tool.
- **No commercial VPN listings or disguised advertising.** Do not submit VPN subscription sales pages, affiliate comparisons, referral links, sponsored rankings, SEO landing pages or lightweight utilities whose primary purpose is attracting customers to a commercial VPN service.
- **Sponsorship belongs upstream.** Authors may acknowledge sponsors or promote their own commercial products in their project repository; Awesome VPN must not reproduce that advertising. Disclose relevant ownership or commercial affiliations in the pull request.
- **Exceptions for useful technical resources.** Independently useful proprietary clients may be considered case by case, marked `[Closed]`, and linked to their official distribution channel. Official technical documentation, research and specialist communities may be linked directly even when not hosted on GitHub.

## Inclusion checklist

- [ ] Link resolves to the **official source repository, verified distribution, or original documentation** and meets the commercial promotion policy above.
- [ ] Explain what the tool actually does in **one factual sentence**; do not use marketing claims.
- [ ] Pick the right category (a DPI bypass engine is not an anonymous VPN; a dashboard is not a server core).
- [ ] Check upstream activity and latest release; mark abandoned/archived projects `[Legacy]`.
- [ ] Specify `[Closed]` where source is not available; GitHub-hosted binary releases alone are **not** open source.
- [ ] If you claim a protocol, transport, feature or supported OS, link to upstream documentation or a release note.
- [ ] Do not expose credentials, links containing tokens, user/device identifiers, panel URLs tied to private subscriptions, or sensitive logs.
- [ ] Avoid duplicates and broken/redirecting old GitHub repository paths.
- [ ] When changing client compatibility claims, update [COMPATIBILITY.md](COMPATIBILITY.md) with the corresponding caveats.
- [ ] When adding a **VPN/proxy client**, update [CLIENTS.md](CLIENTS.md), identify its official release/store channel and distinguish a binary-only repository from open application source.
- [ ] For a **panel, monitoring tool, billing bot or router add-on**, describe required API privileges and trust boundaries; do not imply a security review or broad protocol compatibility based on a README alone.
- [ ] For **DPI, MTProxy, DNS tunneling and WireGuard obfuscation**, say which application traffic is actually routed, whether both endpoints must be modified and whether the tool supplies an anonymous public exit. Cite current upstream/ISP evidence for censorship claims.
- [ ] For new clients, document primary-source evidence, release/distribution channel, license and caveats in [README.md](README.md), [CLIENTS.md](CLIENTS.md) and [COMPATIBILITY.md](COMPATIBILITY.md) as applicable. Do not create another dated research-log file.
- [ ] For recurring diagnostics, add a short, **safe and reproducible** note to [TROUBLESHOOTING.md](TROUBLESHOOTING.md).


## Keeping the repository lean

**README.md is the canonical curated project directory and home of important research/forum references.** Keep supplementary files only when they serve a specific enduring reader workflow:

- [CLIENTS.md](CLIENTS.md): platform-first app directory and official download channels.
- [COMPATIBILITY.md](COMPATIBILITY.md): protocol/core/platform support and explicit caveats.
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md): actionable, reproducible diagnostics.
- [CONTRIBUTING.md](CONTRIBUTING.md): review rules and maintenance process.

**Do not add `RESEARCH-YYYY.md`, `DPI-RESEARCH-*.md`, progress reports or duplicate meta-documents** for each research pass. Integrate verified, useful project entries into the relevant section of README, platform-specific client facts into CLIENTS/COMPATIBILITY, and practical diagnostics into TROUBLESHOOTING. Summarize notable exclusion decisions only when they help avoid misleading recommendations; routine research history already exists in PRs and git history.

## Maintenance routine

- **Monthly:** scan upstream archived/repository-move status, release maturity, distribution changes, external links and maintainer announcements; correct broken or redirected references.
- **After notable core/client changes:** recheck real transport/platform support in [COMPATIBILITY.md](COMPATIBILITY.md), especially XHTTP, REALITY, iOS Network Extensions, Android VpnService, TUN and DNS detours.
- **When adding router/VPS tooling:** review root access and network configuration changes (dnsmasq, nftables, iptables, sing-box), least-privilege API tokens, backup/restore and rollback plans.
- **When a forum host changes:** check the forum's authentic upstream domain, do not silently replace with unverifiable mirrors.
- **When reviewing a candidate:** distinguish repository activity from a signed release, tested bypass, independent security review or protocol interoperation. Reject ambiguous licensing claims, phishing/malware repacks and leaked/proxy-scraping node dumps.
- **Before merging:** run local catalog validation or check successful GitHub Actions, review README duplicate entries/relative links, and ensure every added resource has a factual explanation.

## Suggested entry style

```markdown
- **[Project](https://github.com/OWNER/REPO)** [OSS] — Brief, specific explanation of its actual functionality.
```

Use the exact upstream name/capitalization. Links should point to source or project homepage rather than an arbitrary third-party mirror. Mark a project `[Self-hosted]` when an operator can deploy it and `[Legacy]` when archived or apparently unmaintained.

## Compatibility changes

Document the precise version and feature tested. In particular, do not mark all Xray, sing-box or mihomo transports as supported just because the client embeds one of those cores. A feature requires evidence from an upstream release, documentation or reproducible test.

## Local checks

Run from the repository root:

```sh
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -p 'test_*.py' -v
uvx --from git+https://github.com/Aws-Abdulsattar/Linkguard.git@186aacc69d4b56a110a4d4bb262f95f561b9e559 linkguard --internal-only --fail-on-empty .
python3 scripts/lint_awesome.py
```

Linkguard validates repository-local Markdown links and heading anchors. The catalog validator checks required documents, primary entries, duplicate projects within a topic, and client and compatibility matrix schemas. Intentional cross-topic listings are reported as warnings.

CI uses the same pinned Linkguard version and runs these checks offline for links within the repository. External destinations still require manual review; high-volume HTTP checks are intentionally excluded from PR and push validation.

## PRs

Small, focused PRs with reliable links are welcome. For a larger contribution, group changes by topic and mention how links and compatibility details were verified. Do not submit auto-generated link dumps without review.

## Awesome-list formatting and external-link audit

Run `python3 scripts/lint_awesome.py` (Node.js 24 and npm are required) to use awesome-lint 2.3.0 on a temporary formatting-compatible copy of the README. Grouped Contents and repeated cross-topic links are intentional. `validate_catalog.py` checks duplicates within a topic and matrix schemas. Auxiliary reference sections do not follow the core entry format. The original README and its links are not rewritten; the catalog validator and Linkguard still inspect the real files. Repository metadata is reviewed separately from offline content checks.

A separate weekly or manually triggered Linkguard audit checks external URLs and permanent redirects. This audit is not a PR or push merge gate: rate limits, geography, access restrictions, and temporary network failures require manual review before changing catalog entries. CI does not automatically rewrite links. Run it from GitHub Actions using this repository's catalog workflow.
