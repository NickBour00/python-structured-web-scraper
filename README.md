# Python Structured Web Scraper

A modular Python web scraping system designed for structured data extraction and CSV export.

## Overview

This project demonstrates a clean and maintainable scraping architecture built with:

- Requests for HTTP handling
- BeautifulSoup for HTML parsing
- Structured data normalization
- CSV export functionality
- Logging & basic error handling

## Architecture

The scraper is structured using a class-based design:

- `fetch_page()` – Handles HTTP requests and response validation
- `parse_page()` – Extracts structured data from HTML
- `export_to_csv()` – Exports extracted data into CSV format
- `run()` – Orchestrates the workflow

## Focus

This project emphasizes:

- Clean architecture
- Separation of concerns
- Basic fault tolerance
- Readable and maintainable code structure

## Example Use

```bash
python scraper.py
