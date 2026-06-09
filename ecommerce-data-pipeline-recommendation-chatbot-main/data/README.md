# Dataset Information

This project uses the **Olist E-commerce Dataset**, which contains real-world transactional data including customers, orders, products, payments, reviews, and sellers.

Due to its large size, the full dataset is not included in this repository and is processed directly in Databricks.

## 📂 Dataset Source
🔗 https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## 🗂️ Tables Used
- customers  
- orders  
- order_items  
- order_payments  
- order_reviews  
- products  
- sellers  
- product_category_name_translation  
- geolocation  

## ⚙️ Data Processing

- Data is ingested into the **Bronze layer** in raw format  
- Cleaned and transformed in the **Silver layer** using PySpark  
- Multiple tables are joined to create a **denormalized analytical dataset**

## 📊 Final Dataset (Silver Layer)

The final transformed dataset includes combined information from multiple tables such as:

- Customer details  
- Order and delivery timestamps  
- Product and category information  
- Payment and pricing data  
- Seller and location details  
- Review scores  

This dataset serves as the foundation for:
- Recommendation System (Market Basket Analysis)  
- Churn Prediction Model (Random Forest)  
- Business Intelligence Dashboards (Power BI)  

## 📝 Note
The dataset is processed and stored in **Databricks using Delta Lake**, and only references are provided in this repository for reproducibility.