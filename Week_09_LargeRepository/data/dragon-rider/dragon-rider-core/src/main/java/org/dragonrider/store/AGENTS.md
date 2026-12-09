# AGENTS.md — dragon-rider-core/src/main/java/org/dragonrider/store

## Purpose
Production code for the `org.dragonrider.store` package. This package covers storage implementations of the core store interfaces. Notable contents: entity mappers, store implementations, constant holders.

## Key files and folders
- `AbstractRelicVault.java` — Java source (`org.dragonrider.store.AbstractRelicVault`)
- `InMemoryRelicVault.java` — Java source (`org.dragonrider.store.InMemoryRelicVault`)
- `JdbcEventMapper.java` — Java source (`org.dragonrider.store.JdbcEventMapper`)
- `JdbcFeatureMapper.java` — Java source (`org.dragonrider.store.JdbcFeatureMapper`)
- `JdbcQueryBuilder.java` — Java source (`org.dragonrider.store.JdbcQueryBuilder`)
- `JdbcStoreConstants.java` — Java source (`org.dragonrider.store.JdbcStoreConstants`)
- `RelicLedger.java` — Java source (`org.dragonrider.store.RelicLedger`)
- `package-info.java` — Java source (`org.dragonrider.store.package-info`)
- `kv/` — subdirectory (5 files); see [`kv`](kv/AGENTS.md)

## Navigation hints
- Parent: [`dragonrider`](../AGENTS.md)
- Module root: [`dragon-rider-core`](../../../../../../AGENTS.md) (`pom.xml` lives here).
- Child directories: [`kv`](kv/AGENTS.md)
- These packages mirror the production Java namespaces; matching tests are under `src/test/java` of the same module.
