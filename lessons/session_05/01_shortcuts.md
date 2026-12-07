# Lesson 1: Shortcuts, ownership and reference versus copy

**Outcome:** Choose a data-access pattern and explain its access, freshness
and lifecycle dependencies. **Allocation:** 35 minutes including Lab 1.

## Explain the choice

| Pattern | What it does | Responsibility that remains |
| --- | --- | --- |
| Shortcut | Adds a reference to an existing storage location | Source lifecycle, supported format, connection/access and consumer usability |
| Database mirroring | Continuously replicates supported database changes into analytical storage | Source eligibility, replication state, lag and reconciliation |
| Scheduled copy | Produces a separate destination at an explicit cadence | Pipeline ownership, retries, transformation, freshness and retention |

A shortcut is not a point-in-time backup or an independent historical copy.
Moving or deleting its target can break it. Removing the shortcut object does
not remove its target; do not test lifecycle behavior against a shared source.
Caching and downstream metadata/model behavior can affect observed freshness.
"No ingestion pipeline" does not mean "no operational dependencies."

Some catalog/metadata mirroring experiences also use references rather than
database replication. Identify the selected experience instead of assuming
every product labeled Mirroring copies data.

## Draw the boundary

Draw `source target path -> shortcut path in training Lakehouse -> reader`.
Record the source owner, storage format, connection owner, caller and intended
consumer. Do not assume a user's workspace role establishes every underlying
source permission; access depends on the selected source and connection route.

A shortcut under Files provides file access, not automatic table discovery.
Table-oriented consumers need a supported table representation. A CSV file
does not become a Direct Lake-ready Delta table by placing a shortcut over it.
Verify the actual Tables/Files behavior in the rehearsed tenant experience.

## Work the business example

The [order scenario](artifacts/scenario.md) starts at six rows totaling 700.
The source owner corrects O102 from 200 to 220: six rows now total 720.
A reference avoids maintaining another ingestion copy, but the consumer
remains dependent on source availability and access.

Choose copy instead when independent retention, required transformation or
isolation demands a managed destination. Document the reason; do not
prescribe a shortcut solely because its creation is convenient.

Before and after the change, inspect O102's value as well as row count.
Record the source commit time and downstream observation time. An unchanged
visual could reflect source visibility, metadata or a semantic-model/report
boundary; it does not automatically establish a broken shortcut.

## Check understanding

Use [Lab 1](labs/01_shortcuts_lab.md). Ask: Who owns the data? What happens
if the target moves? What evidence proves intended-user read access? When is
an independently retained copy required?

Reference: [Microsoft Learn: OneLake shortcuts](https://learn.microsoft.com/en-us/fabric/onelake/onelake-shortcuts).
General documentation is not proof of GCC High availability; record actual
source/identity checks in the [capability matrix](artifacts/capability_matrix.md).
