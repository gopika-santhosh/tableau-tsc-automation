# Tableau Cloud TSC Practice

This project demonstrates how to connect Python to Tableau Cloud using the Tableau Server Client (TSC) library.

## Workflow

BigQuery → Tableau Desktop → Tableau Cloud → Python TSC

## What the script does

- Authenticates to Tableau Cloud using a Personal Access Token
- Retrieves the workbooks available on the Tableau Cloud site
- Confirms access to the published `Ecommerce_Analytics_Dashboard` workbook

## Technologies

- Python
- Tableau Server Client (TSC)
- Tableau Cloud
- Tableau Desktop
- Google BigQuery
- python-dotenv

## Setup

Install the required packages:

```bash
pip install tableauserverclient python-dotenv