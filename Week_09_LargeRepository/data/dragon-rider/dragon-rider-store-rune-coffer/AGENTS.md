# AGENTS.md — dragon-rider-store-rune-coffer

## Purpose
Storage backend module: implements the core PropertyStore, RelicVault (FeatureStore) and EventRepository interfaces using JSR-107 JCache abstraction (Ehcache / Hazelcast implementations). Production code is under `src/main/java`; contract tests reuse the shared `dragon-rider-test` module.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `.gitignore` — file
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (29 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: [`dragon-rider-core`](../dragon-rider-core/AGENTS.md), [`dragon-rider-test`](../dragon-rider-test/AGENTS.md).
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), [`src/test/java`](src/test/java/AGENTS.md).
