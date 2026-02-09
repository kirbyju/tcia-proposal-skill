# TCIA Proposal Assistant Claude Skill

This repository contains a Claude Skill designed to help researchers submit proposals for New Collections or Analysis Results to The Cancer Imaging Archive (TCIA).

## Structure
- `TCIA-Proposal-Skill/`: The main skill directory.
  - `Skill.md`: The skill definition and instructions for Claude.
  - `generate_outputs.py`: Python script for generating the final TSV and customized DSA PDF.
  - `resources/`: Data resources used for validation and the DSA template.

## How to use
1. Zip the `TCIA-Proposal-Skill` folder.
2. Upload the zip file to Claude as a custom Skill.
3. Once enabled, you can start a chat with Claude to begin the proposal process.

## Features
- **Guided Workflows:** Separate paths for New Collections and Analysis Results.
- **Consultative Advice:** Claude provides suggestions based on TCIA Advisory Group criteria to improve the quality of your proposal.
- **Validation:** Automatically checks nicknames, disease sites, histology terms, and existing TCIA collection names.
- **Professional Output:** Generates a ready-to-sign Data Submission Agreement (DSA) PDF and a summary TSV.

## Requirements
The Skill requires the following Python libraries (handled by Claude Skill environment):
- `pypdf`
- `fpdf2`
- `requests`
