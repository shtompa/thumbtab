---
name: db-migration-guard
description: Use when writing, reviewing, or running SQL, Prisma, Drizzle, Alembic, or ORM database migrations. Triggers on "migration", "schema change", "alter table", "add index", or "drop column".
---

# DB Migration Guard

Treat schema changes as irreversible in production until proven otherwise.

## Checklist

1. **Destructive ops:** Flag `DROP TABLE`, `DROP COLUMN`, narrowing column types, or truncates. Prefer expand-and-contract (add new → backfill → switch reads → drop later).
2. **Table locks & downtime:** Flag non-concurrent index builds or `ALTER TABLE ... NOT NULL` with defaults on large tables (check DB-version behavior).
3. **Missing indexes:** Verify foreign keys and new `WHERE`/`JOIN`/`ORDER BY` columns have matching indexes.
4. **Nullability & defaults:** Ensure existing rows remain valid during rolling deploys where old and new app code run simultaneously.
5. **Rollback path:** Confirm a working `down` migration (or document the exact forward-fix strategy if irreversible).

## Output Format

Report: **Risk Level** (`LOW`/`MEDIUM`/`HIGH`), **Findings** (with line refs), and **Safer Rollout Steps**.
