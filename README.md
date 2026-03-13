\# Migration research analysis



Small research-oriented data analysis project based on official Eurostat asylum application data.



\## Overview

This project focuses on cleaning, structuring, and analyzing monthly asylum application data in Europe. The goal is to produce a simple and readable analytical workflow: raw data ingestion, cleaning, exploratory analysis, and visual outputs.



\## Data source

Eurostat public data on asylum applications.



\## Project structure

\- `data\_raw/` — original downloaded dataset

\- `data\_processed/` — cleaned dataset used for analysis

\- `docs/figures/` — exported charts

\- `clean\_data.py` — cleaning and transformation script

\- `run\_analysis.py` — script used to generate the charts

\- `notebooks/` — notebook placeholder for further analysis



\## Outputs

The analysis currently includes:

\- total monthly asylum applications in Europe

\- top countries by total applications

\- comparison of selected countries over time



\## Technical focus

\- data cleaning with pandas

\- transformation of official tabular data

\- time-series aggregation

\- basic analytical visualization with matplotlib



\## Notes

This project uses public official data and is intended as a portfolio/research analysis example.

