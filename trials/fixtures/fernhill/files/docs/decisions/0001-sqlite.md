# 1. SQLite for storage

Date: 2024-02-11

## Context

Fernhill runs on one small server for one coworking space, with at most a few hundred bookings a week.

## Decision

Use SQLite through SQLAlchemy. Keep the database file next to the app and back it up nightly with the server snapshot.

## Consequences

One writer at a time. Moving to PostgreSQL later means changing the connection string and testing the migrations.
