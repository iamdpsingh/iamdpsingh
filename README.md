<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3200&pause=1000&color=F97316&center=true&vCenter=true&width=820&lines=Data+%26+AI+Systems+Engineer;GCP+%C2%B7+BigQuery+%C2%B7+PySpark+%C2%B7+dbt+%C2%B7+Terraform;Open+Source+Contributor+%E2%80%94+Great+Expectations%2C+Dask+%26+GraphQL-core" alt="Data & AI Systems Engineer — GCP, BigQuery, PySpark, dbt, Terraform — Open Source Contributor" />
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/dhruvpratapsingh30/"><img src="https://img.shields.io/badge/LinkedIn-0D1117?style=flat-square&logo=linkedin&logoColor=0A66C2" alt="LinkedIn" /></a>
  <a href="https://iamdpsingh.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-0D1117?style=flat-square&logo=vercel&logoColor=FFFFFF" alt="Portfolio" /></a>
  <a href="mailto:dhruvpratapsingh30.official2.o@gmail.com"><img src="https://img.shields.io/badge/Email-0D1117?style=flat-square&logo=gmail&logoColor=EA4335" alt="Email" /></a>
  <img src="https://img.shields.io/badge/Remote-IST%20%C2%B7%20EU%2FUS--East%20Overlap-F97316?style=flat-square" alt="Remote — IST with EU and US-East Overlap" />
</p>

---

**Dhruv Pratap Singh** — **Data & AI Systems Engineer** specializing in GCP data platforms, reliable ETL/ELT pipelines, lakehouses, and deterministic AI workflows.
Built for async remote teams across US/EU time zones — Infrastructure as Code, CI/CD, Architecture Decision Records, and automated tests by default.

## Merged Open Source Contributions

- **[GraphQL-core PR #330 (Merged)](https://github.com/graphql-python/graphql-core/pull/330)** — Split cached execution benchmarks into cold and warm cases (`test_execute_basic_sync_cold` / `test_execute_basic_async_cold`) preserving CodSpeed history and isolating fresh schema setup.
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

## Core Tech Stack

**Languages & Databases**<br/>
![Python](https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=3776AB)
![SQL](https://img.shields.io/badge/SQL-0D1117?style=flat-square&logo=postgresql&logoColor=94A3B8)
![TypeScript](https://img.shields.io/badge/TypeScript-0D1117?style=flat-square&logo=typescript&logoColor=3178C6)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-0D1117?style=flat-square&logo=postgresql&logoColor=4169E1)
![BigQuery](https://img.shields.io/badge/BigQuery-0D1117?style=flat-square&logo=googlebigquery&logoColor=669DF6)
![Redis](https://img.shields.io/badge/Redis-0D1117?style=flat-square&logo=redis&logoColor=DC382D)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-0D1117?style=flat-square&logo=sqlalchemy&logoColor=D71F00)
![Alembic](https://img.shields.io/badge/Alembic-0D1117?style=flat-square&logo=python&logoColor=94A3B8)

**Cloud, Lakehouse & Streaming**<br/>
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-0D1117?style=flat-square&logo=googlecloud&logoColor=4285F4)
![GCS](https://img.shields.io/badge/Cloud%20Storage-0D1117?style=flat-square&logo=googlecloudstorage&logoColor=4285F4)
![Pub/Sub](https://img.shields.io/badge/Pub%2FSub-0D1117?style=flat-square&logo=googlecloud&logoColor=4285F4)
![Cloud Run](https://img.shields.io/badge/Cloud%20Run-0D1117?style=flat-square&logo=googlecloud&logoColor=4285F4)
![Dataflow](https://img.shields.io/badge/Dataflow-0D1117?style=flat-square&logo=googlecloud&logoColor=669DF6)
![Apache Beam](https://img.shields.io/badge/Apache%20Beam-0D1117?style=flat-square&logo=apache&logoColor=E25A1C)
![Databricks](https://img.shields.io/badge/Databricks-0D1117?style=flat-square&logo=databricks&logoColor=FF3621)
![PySpark](https://img.shields.io/badge/PySpark-0D1117?style=flat-square&logo=apachespark&logoColor=E25A1C)
![Delta Lake](https://img.shields.io/badge/Delta%20Lake-0D1117?style=flat-square&logo=databricks&logoColor=00ADD4)
![Unity Catalog](https://img.shields.io/badge/Unity%20Catalog-0D1117?style=flat-square&logo=databricks&logoColor=F97316)

**Orchestration, APIs & DevOps**<br/>
![Apache Airflow](https://img.shields.io/badge/Airflow-0D1117?style=flat-square&logo=apacheairflow&logoColor=017CEE)
![dbt](https://img.shields.io/badge/dbt-0D1117?style=flat-square&logo=dbt&logoColor=FF694B)
![FastAPI](https://img.shields.io/badge/FastAPI-0D1117?style=flat-square&logo=fastapi&logoColor=009688)
![Next.js](https://img.shields.io/badge/Next.js-0D1117?style=flat-square&logo=nextdotjs&logoColor=FFFFFF)
![Terraform](https://img.shields.io/badge/Terraform-0D1117?style=flat-square&logo=terraform&logoColor=844FBA)
![Docker](https://img.shields.io/badge/Docker-0D1117?style=flat-square&logo=docker&logoColor=2496ED)
![Git](https://img.shields.io/badge/Git-0D1117?style=flat-square&logo=git&logoColor=F05032)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-0D1117?style=flat-square&logo=githubactions&logoColor=2088FF)
![pytest](https://img.shields.io/badge/pytest-0D1117?style=flat-square&logo=pytest&logoColor=0A9EDC)
![mypy](https://img.shields.io/badge/mypy-0D1117?style=flat-square&logo=python&logoColor=F97316)

**Data Quality, ML & AI Systems**<br/>
![Pandas](https://img.shields.io/badge/Pandas-0D1117?style=flat-square&logo=pandas&logoColor=150458)
![Dask](https://img.shields.io/badge/Dask-0D1117?style=flat-square&logo=dask&logoColor=FDA061)
![Great Expectations](https://img.shields.io/badge/Great%20Expectations-0D1117?style=flat-square&logo=python&logoColor=FF6310)
![GraphQL](https://img.shields.io/badge/GraphQL-0D1117?style=flat-square&logo=graphql&logoColor=E10098)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-0D1117?style=flat-square&logo=scikitlearn&logoColor=F7931E)
![RAG](https://img.shields.io/badge/RAG%20%26%20LLMs-0D1117?style=flat-square&color=1E293B)
![Agentic AI](https://img.shields.io/badge/Agentic%20AI-0D1117?style=flat-square&color=1E293B)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-0D1117?style=flat-square&logo=opentelemetry&logoColor=F5A800)

---

<p align="center">
  <img src="https://github-readme-stats-eight-theta.vercel.app/api?username=iamdpsingh&show_icons=true&theme=tokyonight&hide_border=true&count_private=true&bg_color=0D1117&title_color=F97316&icon_color=EF4444&text_color=E6EDF3" height="165" alt="GitHub statistics" />
  <img src="https://github-readme-stats-eight-theta.vercel.app/api/top-langs/?username=iamdpsingh&layout=compact&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=F97316&text_color=E6EDF3&langs_count=6&hide=jupyter%20notebook,html,css" height="165" alt="Top languages" />
</p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamdpsingh/iamdpsingh/output/github-contribution-grid-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/iamdpsingh/iamdpsingh/output/github-contribution-grid-snake.svg" />
    <img src="https://raw.githubusercontent.com/iamdpsingh/iamdpsingh/output/github-contribution-grid-snake.svg" alt="GitHub contribution snake animation" width="100%" />
  </picture>
</div>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:F97316,50:EF4444,100:050505&height=80&section=footer" width="100%" alt="" />
</p>
