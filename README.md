SATARK 



**AI Agent Security, Governance & Forensics Platform**


Satark is an AI security platform that monitors and controls the actions performed by autonomous AI agents.

It acts as a security layer between AI agents and external systems, detecting suspicious activities, preventing unauthorised actions, protecting sensitive information and explaining security decisions.

## Key Features

- **AI Agent Management:** Register, monitor and manage AI agents and their permissions.
- **AI Security Firewall:** Detect prompt injections, malicious instructions, unauthorised actions and data leakage.
- **Policy Engine:** Create custom security rules, permissions and access restrictions.
- **Risk Intelligence:** Calculate risk scores, detect unusual behaviour and maintain dynamic agent trust scores.
- **Human Approval:** Require manual approval before executing sensitive actions.
- **Explainable AI:** Explain why an action was allowed, blocked or flagged using SHAP and LIME.
- **Security Time Machine:** Replay historical agent activities and evaluate alternative security policies.
- **Attack Simulation Lab:** Test AI agents against simulated security threats in an isolated environment.
- **Agent Digital Twin:** Create virtual replicas of agents for pre-deployment security testing.
- **Security Dashboard:** Visualise threats, risk scores, agent activities and security incidents.
- **Audit & Compliance:** Maintain tamper-evident security logs and generate reports.
- **Developer Integration:** Integrate external AI agents through REST APIs and a Python SDK.

## Unique Selling Propositions (USPs)

- Historical security incident replay.
- Cumulative behavioural risk detection.
- Counterfactual security explanations.
- AI agent digital twins.
- Dynamic agent trust scores.
- Security policy conflict detection.
- Tamper-evident audit trails.

## Technology Stack

| Component | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | MySQL, SQLAlchemy |
| Agentic AI | LangGraph |
| ML & NLP | Scikit-learn, Transformers |
| Explainable AI | SHAP, LIME |
| Authentication | JWT, Argon2 |
| Visualisation | Chart.js |
| Security | SHA-256 |
| Testing | Pytest, Postman |
| Version Control | Git, GitHub |
| Deployment | Render, externally hosted MySQL |

## Run Locally

```bash
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload
```

- Backend: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs

## Project Status

Under active development. The listed features are planned capabilities, with initial testing using simulated AI agents and isolated environments.


**SATARK - Secure. Monitor. Explain. Investigate.**