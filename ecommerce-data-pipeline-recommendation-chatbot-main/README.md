# 🛒 E-commerce Data Pipeline with AI Recommendations and Chatbot using Databricks & n8n

## 📌 Overview
This project presents an end-to-end AI-powered e-commerce data platform that integrates data engineering, machine learning, business intelligence, and conversational analytics. The system is built using Databricks and PySpark with a scalable Medallion Architecture (Bronze, Silver, Gold).

---

## ⚙️ Tech Stack
- **Languages:** Python, SQL  
- **Data Engineering:** PySpark, Databricks, Delta Lake  
- **Machine Learning:** FP-Growth (Market Basket Analysis), Random Forest  
- **Visualization:** Power BI  
- **Frontend/UI:** Streamlit  
- **Automation & AI:** n8n, Chatbot Integration  
- **Other:** REST APIs, Data Pipelines  

---

## 🏗️ Architecture

Raw Data → Bronze Layer → Silver Layer → ML Models → Streamlit UI → Chatbot (n8n) → Power BI



---

## 🔄 Data Pipeline

### 🔹 Bronze Layer
- Raw data ingestion from e-commerce dataset  
- Stored in Databricks in original format  

### 🔹 Silver Layer
- Data cleaning and transformation using PySpark  
- Joined multiple tables (customers, orders, products, payments, etc.)  
- Created a unified **denormalized analytical dataset**

### 🔹 Gold Layer
- Processed outputs for:
  - Recommendation system  
  - Churn prediction  
  - Dashboarding  

---

## 🤖 Machine Learning Models

### 🛒 Recommendation System
- Implemented using **FP-Growth (Market Basket Analysis)**  
- Identifies product associations  
- Enables cross-selling insights  
- Example: *“Customers who bought X also bought Y”*

---

### 👤 Churn Prediction
- Built using **Random Forest Algorithm**  
- Predicts customer churn based on behavior and transaction data  

---

## 🖥️ Streamlit Application

Developed an interactive AI-powered web application using Streamlit to explore and analyze e-commerce data in real time.

Key Features:

- 📊 **Customer Risk Analytics**
  - Identify high-risk customers using churn prediction
  - Dynamic filtering based on risk levels (High, Medium, Low)
  - Interactive table with customer insights (orders, spending, behavior)

- 🛒 **Market Basket Analysis**
  - Displays product associations using FP-Growth
  - Helps identify “frequently bought together” items
  - Supports business cross-selling strategies

- 📈 **Power BI Dashboard Integration**
  - Embedded dashboard for business insights and reporting
  - Visual exploration of sales, customers, and trends

- 🤖 **Talk to Data (AI Chatbot)**
  - Natural language interaction with data
  - Converts user queries into SQL
  - Fetches results directly from Databricks

- 🎯 **User-Friendly UI**
  - Sidebar navigation for easy access to features
  - Clean and intuitive design for real-time insights

---

## 🤖 AI Chatbot (Talk to Data)

- Built using **n8n + OpenAI**
- Allows users to query data using natural language  
- Converts queries → SQL → fetches results from Databricks  

---
## 📊 Power BI Dashboard

- Connected to Databricks (Silver Layer)  
- Visualizes business metrics and insights  
- Provides interactive reporting and analysis  

> Note: Automated scheduled refresh is planned as a future improvement. 

---

## 📸 Project Screenshots

### 🖥️ Streamlit Dashboard
![UI](screenshots/UI_1.png)

---

### 🛒 Recommendation Engine
![Recommendation](screenshots/recommendation_engine.png)

---

### 🤖 Churn Prediction
![Churn](screenshots/Churn_Prediction.png)

---

### 🤖 Chatbot (Talk to Data)
![Chatbot](screenshots/chatbot_ui.png)

---

### 📊 Power BI Dashboard

![Power BI 1](screenshots/PowerBi_Dashboard0.png)  
![Power BI 2](screenshots/powerbi_dashboard1.png)  
![Power BI 3](screenshots/PowerBi_Dashboard2.png)

---

### ⚙️ n8n Workflow
![n8n](screenshots/n8n_workflow.png)

---

## 📂 Dataset

This project uses the Olist E-commerce Dataset:

🔗 https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce  

> Note: Dataset is not included due to size constraints. Processed using Databricks.

---

## 🚀 How to Run

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py


## 🔮 Future Improvements

- Real-time data ingestion using APIs  
- Automated scheduled refresh for Power BI dashboards  
- Advanced machine learning models  
- Cloud deployment  
- Enhanced chatbot intelligence  
