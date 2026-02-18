# Lead Automation System

## Problem
Small businesses and freelancers waste time manually tracking leads and sending follow-ups.

## Solution
This system automatically saves leads, classifies them as **Hot / Warm / Cold**, and generates simple follow-up messages — all stored in a JSON file. No database required, minimal setup, perfect for demos.

## Workflow
1. User enters lead info (name, email, company, notes) in Streamlit form
2. System classifies the lead using simple rules
3. Lead is saved to `data/leads.json`
4. Follow-up message is generated automatically
5. User can view all leads and statuses in the Streamlit interface

## Tech Stack
- Python 3.13  
- Streamlit  
- JSON for data storage  
- Basic rule-based AI logic for lead classification

## Demo
2–3 minute demo: https://www.loom.com/share/b8f4ab1dd8d341ad916c9ab256fefd9c

