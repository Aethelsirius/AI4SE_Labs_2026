# AGENTS.md — dragon-rider-security-spring

## Purpose
Spring Security bridge: maps DragonRider authorisation roles onto Spring Security so REST/admin operations can be guarded by the framework's security context.

Glossary: DragonRider = the FF4J feature-toggling engine; RelicVault = FeatureStore (feature definitions); PropertyStore = property storage; EventRepository = audit event storage; ToggleDoctrine = toggle strategy; Doctrine = strategy; CitadelWatch = JMX exposure; HeraldHall = command-line console; RuneWard = Spring AOP / annotations; OracleBrew = Drools rules strategy; GryphonCodex = Jersey JAX-RS REST application.

## Key files and folders
- `pom.xml` — Maven project descriptor (module coordinates, dependencies, plugins)
- `src/` — subdirectory (20 files); see [`src`](src/AGENTS.md)

## Navigation hints
- Parent: [`.`](../AGENTS.md)
- Child directories: [`src`](src/AGENTS.md)
- Related modules: [`dragon-rider-core`](../dragon-rider-core/AGENTS.md), [`dragon-rider-test`](../dragon-rider-test/AGENTS.md).
- Jump to sources: [`src/main/java`](src/main/java/AGENTS.md), [`src/test/java`](src/test/java/AGENTS.md).
