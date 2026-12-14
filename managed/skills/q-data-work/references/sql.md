# SQL scope and evidence

Use the configured connector to inspect accessible facts yourself. Identify the database, schema, relevant keys, time grain and actual permission boundary. Start with metadata and narrow aggregate checks. Avoid exposing raw personal records when counts suffice.

- Read-only intent does not establish database enforcement. Check connector capabilities, role and transaction behavior when material. Consider data-changing expressions, invoked functions, exports, side effects and locks even in a read-shaped query. Prefer an enforced read-only connection where supported. Never claim it exists from the prompt alone.
- For PostgreSQL check the schema used and transaction scope. For SQLite identify the actual file and attached databases. Avoid opening a missing database in a mode that creates it. A read-only URI only helps when the driver honors it.
- Scale inspection to the system. Check a plain plan or partition bounds for consequential scans. An executing plan can run the query. A row limit need not limit scan cost. Avoid warehouse-specific billing assumptions for local files.
- For authorized changes, compare candidate keys and counts before writing. Protect against concurrent updates and unbounded predicates. Use a transaction or reversible staging where supported. Reconcile affected rows and unchanged controls before finalizing, then read back committed state. If commit status is unclear, check state before retrying.

Keep approval for repairs separate from permission to inspect. Do not emit executable queries in discussion mode.
