# 🛍️ Retail POS Simulation (Fashion)

## Overview
A synthetic fashion‑retail POS simulation built as a living analytics‑engineering project.  
It starts in Google Sheets for enrichment logic and BI practice, then gradually evolves into a SQL + Python pipeline with scalable data structures and dashboarding.

## Why This Project Matters
This project demonstrates how analytics engineering skills translate into real retail scenarios:
- SKU‑level modeling
- Enrichment logic (VLOOKUP / INDEX‑MATCH / ARRAYFORMULA)
- Daily ingestion workflows
- Dimensional modeling (Products, Stores, Calendar, Sales)
- Migration from Sheets → SQL → Python ETL
- Realistic retail behavior (seasonality, store tiers, SKU popularity)

## Data Model (Initial Version)
erDiagram

    PRODUCT_MASTER {
        string SKU
        string Category
        string Subcategory
        string Gender
        float Price
    }

    STORE_MASTER {
        string Store_ID
        string Country
        string City
        string Region
        string Tier
    }

    CALENDAR {
        date Date
        int Year
        int Month
        int Week
        string Weekday
        string Season
    }

    SALES_TRANSACTIONS {
        date Date
        string Store_ID
        string SKU
        int Quantity
        float Price
    }

    ENRICHED_SALES {
        date Date
        string Store_ID
        string SKU
        string Category
        string Region
        int Quantity
        float Revenue
    }

    PRODUCT_MASTER ||--o{ SALES_TRANSACTIONS : "SKU"
    STORE_MASTER ||--o{ SALES_TRANSACTIONS : "Store_ID"
    CALENDAR ||--o{ SALES_TRANSACTIONS : "Date"

    PRODUCT_MASTER ||--o{ ENRICHED_SALES : "SKU"
    STORE_MASTER ||--o{ ENRICHED_SALES : "Store_ID"
    CALENDAR ||--o{ ENRICHED_SALES : "Date"

## 📊 Google Sheets Samples

Here are examples from the initial BI phase of the project (Phase 1):

- Enriched Sales table (ARRAYFORMULA logic)
- Pivot tables for category performance
- Store performance dashboard
- Calendar-based seasonality analysis

> Screenshots will be added as the analysis stabilizes.

## 📈 Analytics & Dashboards

This section highlights the insights generated during the Google Sheets phase:

- Category-level revenue trends
- Store tier performance comparison
- Weekday vs weekend patterns
- Seasonal demand patterns
- SKU popularity distribution (Pareto)

Dash screenshots will be added in Phase 2–3.

## Project Roadmap
### Phase 1 — Google Sheets (Current)
- Two‑quarter POS simulation (Sept 2025 → March 2026)
- Enrichment logic + pivots + dashboards
- Stabilize analysis before scaling

### Phase 2 — SQL + Python Migration
- Expand dataset to multi‑year scale
- Move model to Postgres
- Build ETL scripts in Python
- Introduce incremental ingestion
- Prepare for dashboarding (Dash/Streamlit)

### Phase 3 — Extensions (Exploratory)
- Add online channel
- Add color/size attributes
- Add logistics & warehouse KPIs
- Add inventory snapshots
- Simulate store expansion scenarios

## Status
A simple note that this is a living, evolving portfolio project.

## Repository Structure
Short explanation of /data, /generator, and future folders.

## Future Additions
Online channel, logistics KPIs, inventory snapshots, expansion scenarios.
