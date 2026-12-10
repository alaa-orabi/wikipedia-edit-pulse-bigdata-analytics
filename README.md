# Wikipedia Edit Pulse

A Real-Time Wikipedia Recent Changes Data Pipeline

## Overview

**Wikipedia Edit Pulse** is a real-time data ingestion and processing project designed to collect, process, and stream recent changes made to Wikipedia.

The project uses the Wikipedia Recent Changes API as its primary data source, capturing edit events and preparing them for downstream processing and analysis.

The system is organized into two independent pipeline implementations, exploring different approaches to real-time data ingestion and processing:

- **Kafka to Spark Pipeline:** A distributed streaming pipeline built around Apache Kafka and Apache Spark.
- **Apache NiFi Pipeline:** An alternative data pipeline implementation using Apache NiFi for data ingestion and flow management.

## Project Objectives

- Collect recent edit events from Wikipedia.
- Retrieve and transform structured data from the Wikipedia API.
- Handle duplicate events and maintain data consistency.
- Support real-time data streaming and processing.
- Explore and compare different data pipeline architectures.
- Build a modular and maintainable data engineering solution.

## System Architecture

The project consists of two independent implementations:

### 1. Kafka to Spark Pipeline

This implementation focuses on building a streaming architecture using Apache Kafka and Apache Spark.

It covers the data ingestion process, event transformation, message streaming, and downstream stream processing.

### 2. Apache NiFi Pipeline

This implementation explores an alternative approach using Apache NiFi to design, manage, and execute data flows.

Further implementation details and internal structure are maintained by the NiFi team.

## Repository Structure

```text
Wikipedia-Edit-Pulse/
│
├── README.md
├── .gitignore
│
├── kafka-to-spark/
│   ├── README.md
│   ├── requirements.txt
│   ├── .env.example
│   ├── src/
│   ├── data/
│   ├── state/
│   └── tests/
│
└── nifi-pipeline/
```

## Technologies

The project explores the following technologies:

| Technology | Purpose |
|---|---|
| Python | Data ingestion and transformation |
| Wikipedia Recent Changes API | Data source |
| Apache Kafka | Distributed event streaming |
| Apache Spark | Distributed stream processing |
| Apache NiFi | Data flow automation and management |
| SQLite | Local state and deduplication storage |

*The technologies listed are part of the planned project stack; implementation details may vary between the two pipelines.*

## Data Source

The primary data source is the **Wikipedia Recent Changes API**, which provides information about recent modifications across Wikipedia.

The collected records may include information such as:

- Revision ID (`rcid`)
- Page title
- User or editor
- Timestamp
- Change size
- Edit comment
- Namespace

## Project Organization

Each pipeline is maintained independently within its own directory.

This separation allows both teams to:

- Develop independently.
- Maintain their own dependencies and configurations.
- Organize their implementation and documentation.
- Test their pipelines separately.

## Getting Started

Each pipeline has its own setup instructions and dependencies.

To get started, navigate to the relevant pipeline directory and follow its README documentation.

## Project Scope

Wikipedia Edit Pulse is developed as a collaborative Data Engineering project, focusing on real-time data ingestion, event streaming, and distributed data processing.

The two implementations provide an opportunity to explore different architectural approaches to building scalable data pipelines.
## Team Members

### Kafka to Spark Team
- Alaa Orabi
- Marina Shenouda
- Nada Walied
### Apache NiFi Team
- Mariam Abdelfattah
- Ahmed Khairy
- Ahmed Tarek