# AGENTS.md — <repository root>

## Purpose
Multi-module Maven aggregator and parent POM for **DRAGONRIDER**, a feature-flipping / feature-toggle framework for Java. The root `pom.xml` declares all modules and shared dependency management; `.java-version` pins the JDK. This is the starting point for understanding the repository layout, then descend into the module that owns the area you need.

## Key files and folders
- `.java-version` — Pinned JDK version for the build
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `dragon-rider-citadel-watch/` — subdirectory (32 files); see [`dragon-rider-citadel-watch`](dragon-rider-citadel-watch/AGENTS.md)
- `dragon-rider-core/` — subdirectory (295 files); see [`dragon-rider-core`](dragon-rider-core/AGENTS.md)
- `dragon-rider-herald-hall/` — subdirectory (42 files); see [`dragon-rider-herald-hall`](dragon-rider-herald-hall/AGENTS.md)
- `dragon-rider-rune-ward/` — subdirectory (111 files); see [`dragon-rider-rune-ward`](dragon-rider-rune-ward/AGENTS.md)
- `dragon-rider-security-spring/` — subdirectory (22 files); see [`dragon-rider-security-spring`](dragon-rider-security-spring/AGENTS.md)
- `dragon-rider-store-council-seal/` — subdirectory (28 files); see [`dragon-rider-store-council-seal`](dragon-rider-store-council-seal/AGENTS.md)
- `dragon-rider-store-dragon-hoard/` — subdirectory (32 files); see [`dragon-rider-store-dragon-hoard`](dragon-rider-store-dragon-hoard/AGENTS.md)
- `dragon-rider-store-ember-forge/` — subdirectory (26 files); see [`dragon-rider-store-ember-forge`](dragon-rider-store-ember-forge/AGENTS.md)
- `dragon-rider-store-ember-ledger/` — subdirectory (22 files); see [`dragon-rider-store-ember-ledger`](dragon-rider-store-ember-ledger/AGENTS.md)
- `dragon-rider-store-goblin-vault/` — subdirectory (30 files); see [`dragon-rider-store-goblin-vault`](dragon-rider-store-goblin-vault/AGENTS.md)
- `dragon-rider-store-guild-charter/` — subdirectory (22 files); see [`dragon-rider-store-guild-charter`](dragon-rider-store-guild-charter/AGENTS.md)
- `dragon-rider-store-knot-weaver/` — subdirectory (33 files); see [`dragon-rider-store-knot-weaver`](dragon-rider-store-knot-weaver/AGENTS.md)
- `dragon-rider-store-phoenix-nest/` — subdirectory (36 files); see [`dragon-rider-store-phoenix-nest`](dragon-rider-store-phoenix-nest/AGENTS.md)
- `dragon-rider-store-raven-roost/` — subdirectory (41 files); see [`dragon-rider-store-raven-roost`](dragon-rider-store-raven-roost/AGENTS.md)
- `dragon-rider-store-rune-coffer/` — subdirectory (32 files); see [`dragon-rider-store-rune-coffer`](dragon-rider-store-rune-coffer/AGENTS.md)
- `dragon-rider-store-shaman-scroll-v3/` — subdirectory (33 files); see [`dragon-rider-store-shaman-scroll-v3`](dragon-rider-store-shaman-scroll-v3/AGENTS.md)
- `dragon-rider-store-sorceress-chronicle/` — subdirectory (31 files); see [`dragon-rider-store-sorceress-chronicle`](dragon-rider-store-sorceress-chronicle/AGENTS.md)
- `dragon-rider-store-spring-sky-charter/` — subdirectory (22 files); see [`dragon-rider-store-spring-sky-charter`](dragon-rider-store-spring-sky-charter/AGENTS.md)
- `dragon-rider-store-storm-forge/` — subdirectory (25 files); see [`dragon-rider-store-storm-forge`](dragon-rider-store-storm-forge/AGENTS.md)
- `dragon-rider-store-titan-hold-griffin-seal/` — subdirectory (20 files); see [`dragon-rider-store-titan-hold-griffin-seal`](dragon-rider-store-titan-hold-griffin-seal/AGENTS.md)
- `dragon-rider-store-titan-hold-phoenix-vault/` — subdirectory (39 files); see [`dragon-rider-store-titan-hold-phoenix-vault`](dragon-rider-store-titan-hold-phoenix-vault/AGENTS.md)
- `dragon-rider-store-titan-vault/` — subdirectory (28 files); see [`dragon-rider-store-titan-vault`](dragon-rider-store-titan-vault/AGENTS.md)
- `dragon-rider-store-willow-ledger/` — subdirectory (44 files); see [`dragon-rider-store-willow-ledger`](dragon-rider-store-willow-ledger/AGENTS.md)
- `dragon-rider-store-wyvern-spring/` — subdirectory (34 files); see [`dragon-rider-store-wyvern-spring`](dragon-rider-store-wyvern-spring/AGENTS.md)
- `dragon-rider-strategy-oracle-brew/` — subdirectory (27 files); see [`dragon-rider-strategy-oracle-brew`](dragon-rider-strategy-oracle-brew/AGENTS.md)
- `dragon-rider-test/` — subdirectory (46 files); see [`dragon-rider-test`](dragon-rider-test/AGENTS.md)
- `dragon-rider-utils-json/` — subdirectory (30 files); see [`dragon-rider-utils-json`](dragon-rider-utils-json/AGENTS.md)
- `dragon-rider-web/` — subdirectory (201 files); see [`dragon-rider-web`](dragon-rider-web/AGENTS.md)
- `dragon-rider-webapi/` — subdirectory (45 files); see [`dragon-rider-webapi`](dragon-rider-webapi/AGENTS.md)
- `dragon-rider-webapi-gryphon-codex/` — subdirectory (69 files); see [`dragon-rider-webapi-gryphon-codex`](dragon-rider-webapi-gryphon-codex/AGENTS.md)
- `src/` — subdirectory (6 files); see [`src`](src/AGENTS.md)

## Navigation hints
- This is the repository root (the module aggregator).
- Child directories: [`dragon-rider-citadel-watch`](dragon-rider-citadel-watch/AGENTS.md), [`dragon-rider-core`](dragon-rider-core/AGENTS.md), [`dragon-rider-herald-hall`](dragon-rider-herald-hall/AGENTS.md), [`dragon-rider-rune-ward`](dragon-rider-rune-ward/AGENTS.md), [`dragon-rider-security-spring`](dragon-rider-security-spring/AGENTS.md), [`dragon-rider-store-council-seal`](dragon-rider-store-council-seal/AGENTS.md), [`dragon-rider-store-dragon-hoard`](dragon-rider-store-dragon-hoard/AGENTS.md), [`dragon-rider-store-ember-forge`](dragon-rider-store-ember-forge/AGENTS.md), and 23 more
- Modules (30): dragon-rider-citadel-watch, dragon-rider-core, dragon-rider-herald-hall, dragon-rider-rune-ward, dragon-rider-security-spring, dragon-rider-store-council-seal, dragon-rider-store-dragon-hoard, dragon-rider-store-ember-forge, dragon-rider-store-ember-ledger, dragon-rider-store-goblin-vault, dragon-rider-store-guild-charter, dragon-rider-store-knot-weaver, dragon-rider-store-phoenix-nest, dragon-rider-store-raven-roost, dragon-rider-store-rune-coffer, dragon-rider-store-shaman-scroll-v3, dragon-rider-store-sorceress-chronicle, dragon-rider-store-spring-sky-charter, dragon-rider-store-storm-forge, dragon-rider-store-titan-hold-griffin-seal, dragon-rider-store-titan-hold-phoenix-vault, dragon-rider-store-titan-vault, dragon-rider-store-willow-ledger, dragon-rider-store-wyvern-spring, dragon-rider-strategy-oracle-brew, dragon-rider-test, dragon-rider-utils-json, dragon-rider-web, dragon-rider-webapi, dragon-rider-webapi-gryphon-codex.
- Start with `dragon-rider-core` for the domain model and store interfaces, `dragon-rider-test` for shared test bases, and a `dragon-rider-store-*` module for a concrete backend.
