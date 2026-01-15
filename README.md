# Thingsboard Industrial Starter 📊🏭

A production-ready foundation for building industrial SCADA and IIoT dashboards with Thingsboard Community Edition.

## Features
- **Dockerized**: One-click deployment with PostgreSQL.
- **Rule Chain Patterns**: Pre-configured JSON for unit conversion and data normalization.
- **Provisioning Utility**: Python script to automate device creation.

## Deployment
```bash
docker-compose up -d
```
Access the UI at `http://localhost:8080` (Default: `tenant@thingsboard.org` / `tenant`).

## Repository Structure
- `docker-compose.yml`: Main deployment file.
- `rule-chains/`: JSON exports of useful rule chains.
- `scripts/`: Python utilities for device management.
