# AGENTS.md — dragon-rider-test

## Purpose
Shared test-support library: assertion helpers and reusable abstract JUnit bases for property stores, event repositories and cache managers. Storage modules depend on this to certify their implementations against a common contract.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `.gitignore` — file
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (43 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: [`dragon-rider-core`](../dragon-rider-core/AGENTS.md), `AGENTS.md`.
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), [`src/test/java`](src/test/java/AGENTS.md).
