---
name: db-migration-guard
description: Use when writing, reviewing, or running SQL, Prisma, Drizzle, Alembic, or ORM database migrations. Triggers on "migration", "schema change", "alter table", "add index", or "drop column".
---

# DB Migration Guard

> **Iron Law:** `TREAT EVERY SCHEMA CHANGE AS IRREVERSIBLE IN PRODUCTION UNTIL PROVEN SAFE.`

## Checklist

1. **Destructive ops:** Flag `DROP TABLE`, `DROP COLUMN`, narrowing types, or truncates. Use expand-and-contract (add → backfill → switch reads → drop later).
2. **Locks & downtime:** Flag non-concurrent indexes or `NOT NULL` defaults on large tables (verify DB-version behavior).
3. **Missing indexes:** Confirm foreign keys and new `WHERE`/`JOIN`/`ORDER BY` columns are indexed.
4. **Rolling deploy safety:** Verify old and new app code both work while the migration runs.
5. **Rollback path:** Confirm a working `down` migration or documented forward-fix plan.

## Red Flags — STOP
- Dropping/renaming a column in the same deploy that removes its code reference.
- Adding a blocking index on a high-traffic table without concurrent mode.

## Output Format & Example
**Risk Level** (`LOW`/`MEDIUM`/`HIGH`), **Findings** (line refs), **Safer Rollout Steps**.
- ✅ Add nullable `full_name` → backfill → dual-write → drop legacy column in next release.
- ❌ `ALTER TABLE users RENAME COLUMN name TO full_name;` in a single live deploy.
