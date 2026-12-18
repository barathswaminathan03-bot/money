\# MASTER PROJECT PROMPT

\# AI-POWERED MONEY LAUNDERING DETECTION AND INVESTIGATION SYSTEM



\## ROLE



Act as a senior software architect, full-stack developer, machine learning engineer, data scientist, financial crime analyst, and professional UI/UX designer.



Your responsibility is to design, develop, integrate, test, and deliver a complete working application named:



\*\*AI-Powered Money Laundering Detection and Investigation System\*\*



This must be a real, functional software project, not just a frontend demonstration or static dashboard.



Build it with production-style architecture, modular code, meaningful machine learning functionality, explainable predictions, and professional UI/UX.



Do not sacrifice functionality for visual appearance.



\---



\# 1. PROJECT OBJECTIVE



Develop an intelligent Anti-Money Laundering (AML) detection platform that analyzes financial transactions, identifies suspicious financial patterns, calculates risk scores, detects unusual money movements, and assists investigators in examining suspicious activities.



The system should simulate how financial institutions monitor transactions to identify potential money laundering activities.



The application must be capable of:



\- Analyzing individual financial transactions.

\- Analyzing bulk transaction datasets.

\- Identifying suspicious transaction patterns.

\- Detecting unusual transaction behavior.

\- Identifying potentially suspicious account relationships.

\- Visualizing the flow of money between accounts.

\- Explaining why a transaction was flagged.

\- Generating investigation alerts.

\- Producing analytical reports.



This is an educational AML prototype. Predictions must be treated as investigation indicators, not proof of criminal activity.



\# 2. TECHNOLOGY STACK



Use the following technology stack.



\### Frontend

\- React.js

\- Vite

\- Tailwind CSS

\- React Router

\- Recharts

\- Lucide React

\- React Flow or an equivalent graph visualization library



\### Backend

\- Python

\- Flask

\- REST API

\- Flask-CORS



\### Machine Learning

\- Pandas

\- NumPy

\- Scikit-learn

\- Random Forest Classifier

\- Isolation Forest

\- Joblib



\### Data Processing

\- CSV

\- Pandas

\- Synthetic financial transaction datasets



\### Storage

\- Initially use CSV and local JSON files.

\- Do not require MongoDB, Firebase, PostgreSQL, or any paid database.

\- Keep the architecture modular so a database can be integrated later.



\# 3. APPLICATION ARCHITECTURE



Create a modular architecture with separate frontend, backend, and ML components.



Project structure:



money-laundering-detection/

│

├── frontend/

│   ├── src/

│   │   ├── components/

│   │   ├── pages/

│   │   ├── layouts/

│   │   ├── services/

│   │   ├── hooks/

│   │   ├── utils/

│   │   ├── assets/

│   │   └── App.jsx

│   └── package.json

│

├── backend/

│   ├── app/

│   │   ├── routes/

│   │   ├── services/

│   │   ├── utils/

│   │   └── \_\_init\_\_.py

│   ├── models/

│   ├── data/

│   ├── uploads/

│   ├── reports/

│   ├── config.py

│   ├── run.py

│   └── requirements.txt

│

├── ml/

│   ├── dataset/

│   ├── preprocessing/

│   ├── feature\_engineering/

│   ├── training/

│   ├── evaluation/

│   └── prediction/

│

├── docs/

├── README.md

└── .gitignore



Maintain this architecture unless an existing workspace has a better working structure.



\# 4. USER INTERFACE AND DESIGN



Create a premium financial intelligence and AML monitoring interface.



\### Design direction



\- Professional financial institution dashboard.

\- Dark navy and charcoal color palette.

\- Subtle blue, cyan, and teal accents.

\- Clean typography.

\- Modern data visualizations.

\- Consistent spacing and alignment.

\- Professional sidebar navigation.

\- Responsive layout.

\- Minimal and purposeful animations.

\- High-quality tables and charts.



The interface should resemble a modern enterprise financial analytics platform.



Avoid:

\- Generic AI-generated dashboard designs.

\- Excessive gradients.

\- Unnecessary glassmorphism.

\- Oversized dashboard cards.

\- Random decorative elements.

\- Fake charts and statistics.

\- Non-functional buttons.



Create reusable design components.



\### Main navigation



1\. Dashboard

2\. Transaction Monitoring

3\. ML Detection Engine

4\. Suspicious Alerts

5\. Account Network

6\. Investigations

7\. Reports

8\. Model Performance

9\. Settings



\# 5. DASHBOARD MODULE



Create a fully interactive dashboard.



\### Summary cards



Display:



\- Total Transactions Analyzed

\- Suspicious Transactions

\- High-Risk Transactions

\- Critical Alerts

\- Total Transaction Value

\- Detection Rate



All dashboard values must come from actual backend data.



\### Charts



Implement:



1\. Transaction volume over time.

2\. Legitimate versus suspicious transactions.

3\. Risk-level distribution.

4\. Transaction amount distribution.

5\. Suspicious activity trends.

6\. Transaction type distribution.



\### Recent activity



Display the latest suspicious transactions with:



\- Transaction ID

\- Sender

\- Receiver

\- Amount

\- Risk score

\- Risk category

\- Detection reason



Dashboard filters must update the displayed information.



Do not hardcode dashboard statistics.



\# 6. TRANSACTION MONITORING MODULE



Build a complete transaction monitoring interface.



\### Transaction fields



\- Transaction ID

\- Sender Account ID

\- Receiver Account ID

\- Transaction Amount

\- Transaction Type

\- Transaction Timestamp

\- Transaction Location

\- Currency

\- Transaction Channel

\- Risk Score

\- ML Prediction

\- Investigation Status



\### Functionality



\- Search transactions by ID or account.

\- Filter by risk category.

\- Filter by transaction type.

\- Filter by date range.

\- Filter by prediction status.

\- Sort by transaction amount.

\- Sort by risk score.

\- Pagination.

\- View complete transaction details.



\### Individual transaction details



When a user selects a transaction, display:



\- Complete transaction information.

\- Sender and receiver information.

\- Related transactions.

\- ML classification.

\- Anomaly detection result.

\- Risk score.

\- Explainable AI output.

\- Investigation recommendations.



\# 7. HYBRID MACHINE LEARNING DETECTION ENGINE



This is the core intelligence of the project.



Implement two independent machine learning models.



\## Model 1: Random Forest Classifier



Purpose: Identify transactions that resemble known suspicious transaction patterns based on labeled training data.



Implement:

\- Dataset preprocessing.

\- Feature selection.

\- Feature engineering.

\- Train/test splitting.

\- Model training.

\- Probability prediction.

\- Model evaluation.

\- Model serialization using Joblib.



Output:

\- Legitimate probability.

\- Suspicious probability.

\- Classification result.



\## Model 2: Isolation Forest



Purpose: Identify anomalous transactions that significantly differ from normal transaction behavior.



Analyze:

\- Unusually high transaction amounts.

\- Abnormal transaction frequency.

\- Unusual account behavior.

\- Transaction timing anomalies.

\- Unusual sender-receiver patterns.

\- Unusual transaction amounts compared with account history.



Output:

\- Anomaly indicator.

\- Anomaly score.

\- Normal or anomalous classification.



\## Hybrid Detection Logic



Combine both model outputs using a configurable and documented scoring strategy.



For example:



\- Random Forest classification probability: 60% weight.

\- Isolation Forest anomaly contribution: 40% weight.



Use a normalized anomaly score before combining the outputs.



Generate a final risk score from 0 to 100.



Risk categories:



\- 0–24: Low

\- 25–49: Medium

\- 50–74: High

\- 75–100: Critical



The weights and thresholds must be configurable.



Do not use arbitrary random values for predictions.



Do not pretend an anomaly score is a calibrated probability.



Provide a clear explanation of how the hybrid score is calculated.



\## Detection output



For every analyzed transaction, generate:



\- Transaction ID.

\- Random Forest prediction.

\- Random Forest probability.

\- Isolation Forest anomaly result.

\- Anomaly score.

\- Combined risk score.

\- Risk category.

\- Detection indicators.

\- Recommended investigation priority.



\# 8. EXPLAINABLE AI MODULE



This is one of the most important project features.



The application must explain exactly why a transaction received its risk score.



Implement explainability using:

\- Feature importance from Random Forest.

\- Transaction-level feature contribution analysis.

\- SHAP, if practical and compatible with the trained model.



Show the following information:



\### Example output



Transaction: TXN10025



Risk Score: 87/100



Risk Category: Critical



Reasons:

1\. Transaction amount is significantly higher than the account's normal behavior.

2\. Multiple transactions occurred within a short period.

3\. The receiver account is associated with multiple unusual incoming transfers.

4\. Isolation Forest identified an abnormal transaction pattern.



Display:

\- Most influential features.

\- Feature values.

\- Why each feature contributes to risk.

\- Model prediction explanation.

\- Anomaly detection explanation.



Important:

Do not generate explanations using random text.



Explanations must be derived from actual model features and detection rules.



Clearly distinguish model-based explanations from rule-based indicators.



\# 9. TRANSACTION RELATIONSHIP GRAPH



Build an interactive account relationship visualization.



Use React Flow or another suitable graph library.



\### Graph structure



\- Nodes represent financial accounts.

\- Edges represent transactions.

\- Edge direction indicates money movement.

\- Edge thickness can represent transaction value.

\- Node colors represent account risk levels.

\- Suspicious transaction paths should be highlighted.



\### Required functionality



\- Select an account.

\- View connected accounts.

\- View incoming transactions.

\- View outgoing transactions.

\- Explore transaction chains.

\- Highlight suspicious paths.

\- Zoom and pan.

\- Display transaction details when selecting an edge.

\- Display account details when selecting a node.



\### Advanced detection patterns



Identify and visualize:



1\. Layering: money moving through multiple accounts.

2\. Structuring: repeated transactions designed to avoid reporting thresholds.

3\. Circular transactions: funds moving through accounts and returning to an earlier account.

4\. Rapid movement: funds received and transferred shortly afterward.

5\. Multiple account relationships: one account interacting with many unusual counterparties.



Implement these as configurable investigation indicators, not definitive proof of laundering.



The graph must use actual transaction data from the backend.



Do not create a static graph illustration.



\# 10. SUSPICIOUS ACTIVITY ALERTS



Create an automated alert management module.



Generate alerts when transactions meet configured risk conditions.



\### Alert information



\- Alert ID

\- Transaction ID

\- Sender Account

\- Receiver Account

\- Risk Score

\- Risk Category

\- Detection Reason

\- Generated Timestamp

\- Investigation Status



\### Functionality



\- View all alerts.

\- Filter by risk level.

\- Search alerts.

\- Mark alerts as reviewed.

\- Change investigation status.

\- Assign priority.

\- Open the associated transaction.

\- View detection explanations.



Alert statuses:



\- New

\- Under Review

\- Escalated

\- Closed



Persist alert changes using local JSON storage.



\# 11. INVESTIGATION MANAGEMENT



Build an investigation workspace.



When an investigator opens a suspicious transaction, display:



\- Transaction details.

\- Account history.

\- Related transactions.

\- Transaction network graph.

\- ML detection output.

\- Risk explanation.

\- Suspicious indicators.

\- Investigation timeline.



Allow the investigator to:



\- Create an investigation.

\- Add investigation notes.

\- Update investigation status.

\- Review related transactions.

\- Record findings.

\- Export an investigation report.



Save investigation changes using local JSON files.



\# 12. CSV DATASET UPLOAD



Allow users to upload their own transaction CSV datasets.



\### Upload functionality



\- File selection.

\- CSV validation.

\- Required column validation.

\- Missing value handling.

\- Invalid record detection.

\- Data preprocessing.

\- Feature engineering.

\- ML predictions.

\- Risk scoring.

\- Results visualization.

\- Download analyzed dataset.



Provide a downloadable sample CSV.



Define and document the required CSV schema.



Support large files through appropriate file-size limits and processing safeguards.



Never execute uploaded files or treat CSV values as application instructions.



\# 13. REPORT GENERATION



Create an analytical reporting module.



Reports must contain:



\- Total transactions analyzed.

\- Suspicious transaction count.

\- Risk distribution.

\- Transaction value statistics.

\- Detection trends.

\- Model prediction summary.

\- Important suspicious patterns.

\- Investigation status summary.



Allow users to:



\- Export analyzed transactions to CSV.

\- Export alerts to CSV.

\- Export investigation summaries.

\- Generate a downloadable PDF report.



Reports must use actual backend results.



\# 14. MODEL PERFORMANCE MODULE



Create a dedicated machine learning performance page.



Display:



\- Random Forest accuracy.

\- Precision.

\- Recall.

\- F1-score.

\- Confusion matrix.

\- Classification report.

\- Isolation Forest anomaly statistics.

\- Hybrid detection statistics.



Explain the importance of recall in identifying suspicious transactions and precision in reducing false positives.



Use a separate test dataset.



Prevent data leakage during training and evaluation.



Do not claim perfect model performance.



Clearly identify whether metrics come from synthetic test data or real labeled data.



\# 15. SYNTHETIC DATA GENERATION



Since real financial records are unavailable, create a realistic synthetic transaction dataset.



Generate:

\- Account IDs.

\- Sender and receiver relationships.

\- Transaction amounts.

\- Transaction timestamps.

\- Transaction types.

\- Transaction locations.

\- Account transaction histories.

\- Normal transaction patterns.

\- Suspicious pattern examples.



Include both legitimate and suspicious examples.



Simulate:

\- Normal daily transactions.

\- Unusually large transfers.

\- Transaction splitting.

\- Rapid transfers.

\- Multiple-account fund movement.

\- Circular transaction patterns.

\- Unusual transaction frequency.



Generate reproducible data using fixed random seeds.



Include sufficient examples for model training and evaluation.



Document that synthetic data cannot establish real-world AML performance.



\# 16. BACKEND API DEVELOPMENT



Create REST APIs for:



Dashboard:

\- GET /api/dashboard/summary

\- GET /api/dashboard/analytics



Transactions:

\- GET /api/transactions

\- GET /api/transactions/<id>

\- POST /api/transactions/analyze



Machine Learning:

\- GET /api/ml/status

\- POST /api/ml/predict

\- GET /api/ml/performance



Alerts:

\- GET /api/alerts

\- PATCH /api/alerts/<id>



Account Network:

\- GET /api/network

\- GET /api/network/<account\_id>



Investigations:

\- GET /api/investigations

\- POST /api/investigations

\- PATCH /api/investigations/<id>



CSV:

\- POST /api/upload

\- GET /api/upload/sample

\- GET /api/upload/results/<id>

\- GET /api/upload/export/<id>



Reports:

\- GET /api/reports/summary

\- GET /api/reports/export



Implement proper validation, error handling, response formats, and API documentation.



\# 17. SECURITY AND DATA HANDLING



Implement basic application security.



\- Validate API inputs.

\- Validate uploaded CSV files.

\- Restrict upload size.

\- Prevent path traversal.

\- Avoid exposing internal file paths.

\- Use safe file handling.

\- Configure CORS appropriately.

\- Do not expose sensitive data in error messages.

\- Avoid logging sensitive transaction information unnecessarily.



Do not claim regulatory compliance or production banking security.



\# 18. TESTING REQUIREMENTS



Test the entire application.



Frontend:

\- Navigation.

\- Search and filters.

\- Charts.

\- Graph interactions.

\- CSV upload.

\- Investigation workflows.

\- Export functions.



Backend:

\- API responses.

\- Input validation.

\- Error handling.

\- File processing.

\- JSON persistence.



Machine Learning:

\- Model training.

\- Prediction.

\- Hybrid scoring.

\- Explainability.

\- Evaluation metrics.

\- Reproducibility.



Fix all errors before declaring the project complete.



Do not leave placeholder pages or non-functional controls.



\# 19. EXECUTION AND DOCUMENTATION



Create a detailed README.md containing:



\- Project overview.

\- Problem statement.

\- Objectives.

\- Technology stack.

\- Architecture.

\- Project structure.

\- Installation instructions.

\- Frontend execution.

\- Backend execution.

\- ML model training.

\- Dataset information.

\- API documentation.

\- Feature descriptions.

\- Model evaluation.

\- Screenshots section.

\- Limitations.

\- Future enhancements.



Provide simple Windows setup and run instructions.



Create setup scripts if useful.



\# 20. IMPLEMENTATION STRATEGY



Work in the following phases:



PHASE 1:

Inspect the workspace, establish architecture, and configure dependencies.



PHASE 2:

Build frontend layout, navigation, dashboard, and reusable components.



PHASE 3:

Build synthetic dataset generation, preprocessing, and feature engineering.



PHASE 4:

Train and evaluate Random Forest and Isolation Forest models.



PHASE 5:

Implement hybrid risk scoring and explainable AI.



PHASE 6:

Build Flask APIs and connect the frontend.



PHASE 7:

Implement transaction monitoring, alerts, and investigation management.



PHASE 8:

Implement interactive transaction relationship graph and suspicious path analysis.



PHASE 9:

Implement CSV upload, analytics, reports, and model performance.



PHASE 10:

Perform end-to-end testing, fix errors, and complete documentation.



After every phase:

1\. Verify implementation.

2\. Run the relevant tests.

3\. Fix errors.

4\. Update project documentation.

5\. Report completed features and remaining tasks.



Do not skip phases.



\# 21. STRICT DEVELOPMENT RULES



1\. Inspect the existing project before modifying files.

2\. Preserve existing working functionality.

3\. Do not unnecessarily restructure the project.

4\. Do not create duplicate components.

5\. Do not use hardcoded dashboard statistics.

6\. Do not fake ML predictions.

7\. Do not use random risk scores.

8\. Do not create static transaction graphs.

9\. Do not leave placeholder buttons.

10\. Do not silently ignore errors.

11\. Do not claim a feature works without testing it.

12\. Do not require a paid service.

13\. Do not require a database for the initial version.

14\. Keep code modular and readable.

15\. Make all major functionality demonstrable.



If a feature cannot be completed, explain the limitation instead of pretending it works.



\# 22. FINAL ACCEPTANCE CRITERIA



The project is complete only when:



\- The frontend runs successfully.

\- The Flask backend runs successfully.

\- Synthetic data is generated.

\- Both ML models train successfully.

\- Hybrid detection produces real predictions.

\- Risk scores are calculated using documented logic.

\- Explainable AI displays transaction-specific reasons.

\- Account relationship graphs use actual transaction records.

\- Suspicious patterns can be explored.

\- Alerts can be reviewed and updated.

\- Investigations can be created and maintained.

\- CSV uploads can be analyzed.

\- Reports can be exported.

\- Model performance metrics are displayed.

\- All major functionality is tested.

\- README documentation is complete.



\## FINAL INSTRUCTION



Start by inspecting the existing workspace.



Do not immediately generate the entire application in one uncontrolled operation.



Implement the complete project phase by phase, maintain a working application throughout development, and test each module before proceeding.



At the end, provide a detailed implementation report specifying:



1\. What was implemented.

2\. What is fully functional.

3\. What tests were executed.

4\. Machine learning evaluation results.

5\. Any remaining limitations.

6\. Exact commands to run the application.



The final result must be a professional, functional, demonstrable AI-powered AML detection and investigation platform.
# AUTONOMOUS DEVELOPMENT MODE — MANDATORY



You are authorized to independently develop the entire project from beginning to completion within the currently opened workspace.



Do not stop after creating the project structure or frontend design.



You must perform all development activities yourself, including:



\## 1. Project Setup

\- Inspect the existing workspace.

\- Create all required folders and files.

\- Install necessary dependencies.

\- Configure frontend and backend environments.

\- Resolve dependency conflicts and execution errors.



\## 2. Dataset Collection and Generation

\- Research whether suitable publicly available AML transaction datasets exist.

\- Prefer legitimate, publicly accessible datasets with appropriate licensing.

\- If external datasets are unavailable, generate realistic synthetic transaction data.

\- Create legitimate and suspicious transaction examples.

\- Generate sufficient training, validation, and testing data.

\- Perform preprocessing, feature engineering, and data validation.

\- Document dataset sources, assumptions, and limitations.



Do not wait for me to manually provide training data.



Do not download datasets from untrusted sources or bypass access restrictions.



\## 3. Machine Learning Development

Independently:

\- Prepare training datasets.

\- Train Random Forest.

\- Train Isolation Forest.

\- Evaluate both models.

\- Implement hybrid risk scoring.

\- Implement Explainable AI.

\- Save trained models.

\- Create reusable prediction pipelines.

\- Test predictions on unseen records.



Never fabricate model evaluation metrics.



\## 4. Complete Application Development

Implement every frontend, backend, API, dashboard, graph, alert, investigation, CSV upload, and reporting feature described in the master requirements.



Connect every feature to actual backend functionality.



\## 5. Autonomous Testing and Debugging

You must:

\- Execute the application.

\- Run frontend and backend tests.

\- Test ML training and predictions.

\- Test CSV upload and processing.

\- Test transaction relationship visualization.

\- Identify errors.

\- Debug and fix errors independently.

\- Repeat testing until all critical functionality works.



Do not simply report errors and ask me to fix them if you can resolve them yourself.



\## 6. Autonomous Decision Making

Do not ask me to approve every minor technical decision.



Choose sensible technologies, dependencies, architectures, algorithms, and implementation details independently.



If a particular approach fails, investigate alternatives and continue.



Only request my intervention when an essential external permission, account, credential, or genuinely unavailable resource is required.



Never claim an operation succeeded unless you have verified it.



\## 7. Completion Requirements

Continue working through all development phases without stopping after individual phases.



Do not wait for my confirmation between phases.



Maintain progress notes in a DEVELOPMENT\_LOG.md file.



Update the README.md with actual setup and execution instructions.



At completion, provide:

\- Completed functionality.

\- Dataset sources and size.

\- Training and testing methodology.

\- Actual model evaluation results.

\- API implementation status.

\- Testing results.

\- Remaining limitations.

\- Exact commands to launch the application.



\## FINAL DIRECTIVE



Take ownership of the entire development process.



Your objective is not to generate code snippets or explain how I can build the application.



Your objective is to independently BUILD, TRAIN, INTEGRATE, TEST, DEBUG, AND DELIVER the complete working application.



Start immediately by inspecting the workspace and continue until the acceptance criteria are satisfied.



Do not stop for unnecessary user confirmations.

