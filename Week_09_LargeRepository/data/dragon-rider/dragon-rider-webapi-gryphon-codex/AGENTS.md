# AGENTS.md — dragon-rider-webapi-gryphon-codex

## Purpose
Runnable Jersey-based REST server ('Gryphon Codex') on Grizzly: application bootstrap, API-key and authentication/authorisation filters, HTTP store clients and embedded integration tests.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (67 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: [`dragon-rider-core`](../dragon-rider-core/AGENTS.md), [`dragon-rider-test`](../dragon-rider-test/AGENTS.md), [`dragon-rider-webapi`](../dragon-rider-webapi/AGENTS.md).
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), [`src/test/java`](src/test/java/AGENTS.md).
