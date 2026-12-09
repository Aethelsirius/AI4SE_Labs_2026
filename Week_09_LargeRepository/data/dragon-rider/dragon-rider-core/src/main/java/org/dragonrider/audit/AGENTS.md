# AGENTS.md — dragon-rider-core/src/main/java/org/dragonrider/audit

## Purpose
Production code for the `org.dragonrider.audit` package. This package covers audit/event tracking model and repositories. Notable contents: constant holders.

## Key files and folders
- `Event.java` — Java source (`org.dragonrider.audit.Event`)
- `EventBuilder.java` — Java source (`org.dragonrider.audit.EventBuilder`)
- `EventConstants.java` — Java source (`org.dragonrider.audit.EventConstants`)
- `EventPublisher.java` — Java source (`org.dragonrider.audit.EventPublisher`)
- `EventQueryDefinition.java` — Java source (`org.dragonrider.audit.EventQueryDefinition`)
- `EventRejectedExecutionHandler.java` — Java source (`org.dragonrider.audit.EventRejectedExecutionHandler`)
- `EventSeries.java` — Java source (`org.dragonrider.audit.EventSeries`)
- `EventWorker.java` — Java source (`org.dragonrider.audit.EventWorker`)
- `MutableHitCount.java` — Java source (`org.dragonrider.audit.MutableHitCount`)
- `PublisherThreadFactory.java` — Java source (`org.dragonrider.audit.PublisherThreadFactory`)
- `package-info.java` — Java source (`org.dragonrider.audit.package-info`)
- `chart/` — subdirectory (7 files); see [`chart`](chart/AGENTS.md)
- `proxy/` — subdirectory (4 files); see [`proxy`](proxy/AGENTS.md)
- `repository/` — subdirectory (6 files); see [`repository`](repository/AGENTS.md)

## Navigation hints
- Parent: [`dragonrider`](../AGENTS.md)
- Module root: [`dragon-rider-core`](../../../../../../AGENTS.md) (`pom.xml` lives here).
- Child directories: [`chart`](chart/AGENTS.md), [`proxy`](proxy/AGENTS.md), [`repository`](repository/AGENTS.md)
- These packages mirror the production Java namespaces; matching tests are under `src/test/java` of the same module.
