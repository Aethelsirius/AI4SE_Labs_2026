# AGENTS.md — dragon-rider-core

## Purpose
The heart of DragonRider (FF4J): the feature/property domain model, the feature manager, toggle strategies, audit/event model, cache SPI, configuration bootstrap, security abstractions and the storage interfaces (PropertyStore, RelicVault/FeatureStore, EventRepository) that every backend module implements. Nearly all other modules depend on it.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `.gitignore` — file
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (292 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: `AGENTS.md`, [`dragon-rider-test`](../dragon-rider-test/AGENTS.md).
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), [`src/test/java`](src/test/java/AGENTS.md).
