# Dhruv Pratap Singh

**Data & AI Systems Engineer** specializing in GCP data platforms, reliable ETL/ELT pipelines, lakehouses, and deterministic AI workflows.
Built for async remote teams across US/EU time zones — Infrastructure as Code, CI/CD, Architecture Decision Records, and automated tests by default.

## Merged Open Source Contributions

- **[Great Expectations PR #12258 (Merged)](https://github.com/fivetran/great_expectations/pull/12258)** — SQL row-condition parsing fix restoring single-quoted conditions while preserving newline validation and regression tests.
- **[Great Expectations PR #12259 (Merged)](https://github.com/fivetran/great_expectations/pull/12259)** — Static typing / `mypy` fixes across core datasource test modules.
- **[Dask PR #12608 (Merged)](https://github.com/dask/dask/pull/12608)** — Security documentation warning against unsafe pickle deserialization in `to_npy_stack` / `from_npy_stack`.

## Featured Production Systems

| System | Engineering Focus | Core Stack | Links (Repo · System Design · Demo) |
| :--- | :--- | :--- | :--- |
| **Data Pipeline Immune System** | Self-healing data reliability & schema-drift incident responder with 6 decoupled policy-gated agents, heuristic diagnosis, and dead-letter quarantine | GCP (BigQuery, Pub/Sub, Cloud Run), PySpark, Airflow, Terraform | [Repo](https://github.com/iamdpsingh/Data-Pipeline-Immune-System) · [System Design](https://github.com/iamdpsingh/Data-Pipeline-Immune-System/blob/main/docs/SYSTEM_DESIGN.md) |
| **V-Index (RoleWisp)** | Source-backed job-indexing & ETL platform aggregating 71/78 verified ATS/job boards with Redis rate-limiting, encrypted recovery drills, and 1,200+ CI checks | Python, FastAPI, PostgreSQL, Redis, Next.js, GitHub Actions | [Repo](https://github.com/iamdpsingh/V-Index) · [System Design](https://github.com/iamdpsingh/V-Index/blob/main/docs/SYSTEM_DESIGN.md) · [Demo](https://rolewisp.vercel.app/) |
| **Enterprise Databricks Lakehouse** | Cloud-native Medallion lakehouse on GCP with PySpark Auto Loader (`cloudFiles`), Delta Lake ACID, Unity Catalog Volumes, late-event watermarks, and DLQ quarantine | Databricks, PySpark, Delta Lake, Unity Catalog, GCP, Terraform | [Repo](https://github.com/iamdpsingh/Enterprise-Databricks-Lakehouse-Real-Time-Data-Intelligence-Platform) · [System Design](https://github.com/iamdpsingh/Enterprise-Databricks-Lakehouse-Real-Time-Data-Intelligence-Platform/blob/main/docs/SYSTEM_DESIGN.md) |
| **Enterprise Supply Chain & Fleet Analytics** | End-to-end GCP Medallion platform streaming real-time fleet telemetry into BigQuery and a Next.js control tower | GCP (Pub/Sub, Dataflow, BigQuery, Cloud Run), Airflow, dbt, Next.js, Terraform | [Repo](https://github.com/iamdpsingh/Enterprise-Supply-Chain-Logistics-Data-Platform-with-Real-Time-Fleet-Analytics-on-GCP) · [System Design](https://github.com/iamdpsingh/Enterprise-Supply-Chain-Logistics-Data-Platform-with-Real-Time-Fleet-Analytics-on-GCP/blob/main/architecture/04_architecture_design.md) |
| **Financial Risk & Fraud Detection Platform** | Hybrid batch & streaming fraud scoring platform with multi-rule evaluation, data-quality checks, and warehouse modeling | GCP (GCS, Pub/Sub, Dataflow, BigQuery), Apache Beam, Airflow, dbt, Terraform | [Repo](https://github.com/iamdpsingh/Financial-Risk-Fraud-Detection-Data-Platform) · [System Design](https://github.com/iamdpsingh/Financial-Risk-Fraud-Detection-Data-Platform/blob/main/docs/architecture.md) |
| **Advanced RAG System** | Production RAG pipeline featuring hybrid retrieval, reranking, grounded citations, and automated evaluation workflows | Python, LLMs, Hybrid Retrieval, Reranking, Vector Indexing, pytest | [Repo](https://github.com/iamdpsingh/advanced-rag-system) · [System Design](https://github.com/iamdpsingh/advanced-rag-system/blob/main/docs/SPECIFICATION.md) |

## Remote Engineering Standards

- **Infrastructure as Code (Terraform):** Reproducible GCP and Databricks environments with modular Terraform definitions and least-privilege IAM.
- **Automated Testing & CI/CD (`pytest`, `mypy`, GitHub Actions):** Schema validation, safety-invariant tests, static type checking, and linting enforced on every push and PR.
- **Written System Design & ADRs:** Concise `docs/SYSTEM_DESIGN.md` specifications and Architecture Decision Records documenting failure modes, trade-offs, and recovery paths for async review.
- **Async Video Walkthroughs:** Short architecture and code walkthroughs paired with 2-command local quickstarts so distributed reviewers can verify systems without synchronous hand-holding.

## Core Tech Stack & Contact

- **Languages & Databases:** Python · SQL (Query Tuning, Window Functions, Indexing) · PostgreSQL · Google BigQuery · Redis
- **Lakehouse & Streaming:** PySpark · Databricks · Delta Lake · Unity Catalog · Apache Beam · GCP (GCS, Pub/Sub, Cloud Run)
- **Orchestration & DevOps:** Apache Airflow · dbt · FastAPI · Docker · Terraform · Git · GitHub Actions (CI/CD) · pytest · mypy
- **Data Engineering & AI:** ETL/ELT Pipelines · Star Schema Modeling · Agentic AI Policy Workflows · Schema & DLQ Checks

[LinkedIn](https://www.linkedin.com/in/dhruvpratapsingh30/) · [Portfolio](https://iamdpsingh.vercel.app/) · [Email](mailto:dhruvpratapsingh30.official2.o@gmail.com)
