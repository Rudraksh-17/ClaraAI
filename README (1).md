
# Clara AI Onboarding Automation Pipeline

## Overview

This project simulates an automation pipeline for onboarding Clara AI voice agents used by service companies such as fire protection, sprinkler, HVAC, and electrical contractors.

The system converts information from client calls into a structured agent configuration that can be used to deploy an AI receptionist.

The workflow separates:
- Exploratory demo call information
- Confirmed operational onboarding rules

This ensures that incomplete demo data does not incorrectly influence the final production configuration.

The pipeline also includes:
- SQLite database storage for account configurations
- A Streamlit interface for uploading transcripts or audio
- An automated pipeline runner

---

## System Architecture

Transcript / Audio Input
        ↓
Streamlit Upload Interface
        ↓
(Optional) Whisper Audio Transcription
        ↓
Agent v1 Generation (Demo Data)
        ↓
SQLite Database Storage
        ↓
Agent v2 Update (Onboarding Data)
        ↓
Changelog Generation
        ↓
Prompt Generator
        ↓
Production Voice Agent Prompt

---

## Pipeline Workflow

Demo Call Data
        ↓
Generate Agent v1 (preliminary configuration)
        ↓
Store account information in SQLite
        ↓
Apply Onboarding Data
        ↓
Generate Agent v2 (confirmed configuration)
        ↓
Create Change Log
        ↓
Generate Production Agent Prompt

---

## Folder Structure

ClaraAI/

agent_v1.py  
agent_v2.py  
prompt_generator.py  
run_pipeline.py  
streamlit_app.py  

database/  
    db_setup.py  

input/  
    demo_data.json  
    onboarding_data.json  

output/  
    agent_v1.json  
    agent_v2.json  
    changelog.json  
    agent_prompt.txt  

clara_accounts.db  
README.md

---

## Core Components

### agent_v1.py
Reads demo call data and generates the initial agent configuration (v1).

Characteristics:
- Derived from demo conversation
- Unknown values are stored as "unknown"
- Stores extracted account data in SQLite database

Generated file:
output/agent_v1.json

---

### agent_v2.py
Updates the agent configuration using confirmed onboarding information.

Functions:
- Applies onboarding updates
- Generates agent_v2.json
- Creates a changelog showing the differences between versions
- Updates the SQLite database record

Generated files:
output/agent_v2.json  
output/changelog.json

---

### prompt_generator.py
Creates the final voice agent system prompt used to configure Clara AI.

The prompt defines:
- Business hours call flow
- After-hours call handling
- Emergency routing logic
- Caller information collection

Generated file:
output/agent_prompt.txt

---

## SQLite Database

The pipeline stores account configuration data in a local SQLite database.

Database file:
clara_accounts.db

Example stored fields:
- account_id
- company_name
- business_hours
- services_supported
- emergency_definition

This simulates persistent configuration storage used by production systems.

---

## Streamlit Interface

A lightweight Streamlit web interface allows users to upload:

- Audio recordings (.wav, .mp3)
- Transcript files (.txt)

Features:
- Audio is transcribed locally using Whisper
- Transcripts are displayed in the interface
- Users can run the onboarding pipeline directly from the UI
- Generated outputs are displayed after processing

Run the interface:

streamlit run streamlit_app.py

Then open:

http://localhost:8501

---

## Running the Pipeline

The pipeline can be executed using the automated runner:

python run_pipeline.py

The runner executes:
- agent_v1.py
- agent_v2.py
- prompt_generator.py

After execution, the following files are generated:

output/
    agent_v1.json
    agent_v2.json
    changelog.json
    agent_prompt.txt

---

## Versioning Strategy

Two versions of the agent configuration are maintained.

### Agent v1
- Generated from demo call information
- May contain missing values
- Represents the exploratory stage

### Agent v2
- Updated using onboarding data
- Represents the confirmed operational configuration

Changes between versions are recorded in:
output/changelog.json

---

## Handling Missing Data

Demo calls often contain incomplete information.

To prevent incorrect assumptions:
- Missing values are stored as "unknown"
- These fields are updated during onboarding

This approach ensures that the system never fabricates operational rules.

---

## Design Considerations

The system was designed to simulate a small internal onboarding automation tool.

Key principles:
- Separation of exploratory vs confirmed data
- Version-controlled configurations
- Persistent storage using SQLite
- Reproducible automation pipeline
- Simple user interface for call ingestion

This architecture allows the system to reliably convert real-world conversations into deployable AI agent configurations.

---

## Technologies Used

- Python
- SQLite
- Streamlit
- Whisper (for audio transcription)

---

## Future Improvements

Potential improvements include:
- Automated transcript parsing
- Multi-account batch processing
- Diff viewer for configuration changes
- Integration with Retell AI APIs
- Cloud database storage
