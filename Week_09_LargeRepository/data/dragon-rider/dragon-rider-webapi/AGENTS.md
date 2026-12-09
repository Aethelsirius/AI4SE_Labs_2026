# AGENTS.md — dragon-rider-webapi

## Purpose
JAX-RS REST API contract: resource endpoints and API bean/DTOs for features, properties, groups, monitoring and authorisations. Shared by REST server implementations.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (43 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: [`dragon-rider-core`](../dragon-rider-core/AGENTS.md), [`dragon-rider-test`](../dragon-rider-test/AGENTS.md), `AGENTS.md`.
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), `src/test/java`.
