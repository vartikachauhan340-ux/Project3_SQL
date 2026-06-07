# SQL Data Analysis Project

## Project Overview
This project demonstrates SQL-based data analysis using a dataset stored in a SQLite database. The dataset was imported from Excel and analyzed using various SQL queries to generate useful business insights.

---

## Dataset Information

- Dataset File: Dataset for Data Analytics (2).xlsx
- Database File: project3.db
- Table Name: orders

---

## Technologies Used

- Python
- SQLite
- Pandas
- VS Code

---

## Project Structure

Project3_SQL/

├── Dataset for Data Analytics (2).xlsx

├── project3.db

├── project3.py

├── README.md

└── Screenshots/

    ├── raw_data.png
    
    ├── query1.png
    
    ├── query2.png
    
    ├── query3.png
    
    ├── query4.png
    
    ├── query5.png
    
    └── output.png

---

## SQL Queries Performed

### Query 1: Display First 10 Records

```sql
SELECT * FROM orders LIMIT 10;
```

### Query 2: Count Total Orders

```sql
SELECT COUNT(*) AS Total_Orders
FROM orders;
```

### Query 3: Calculate Total Sales

```sql
SELECT SUM(Quantity * UnitPrice) AS Total_Sales
FROM orders;
```

### Query 4: Top 5 Products by Quantity Sold

```sql
SELECT Product,
       SUM(Quantity) AS Total_Quantity
FROM orders
GROUP BY Product
ORDER BY Total_Quantity DESC
LIMIT 5;
```

### Query 5: Average Product Price

```sql
SELECT AVG(UnitPrice) AS Average_Price
FROM orders;
```

---

## Screenshots

### Raw Dataset
![Raw Data](Screenshots/raw_data.png)

### Query 1 Result
![Query 1](Screenshots/query1.png)

### Query 2 Result
![Query 2](Screenshots/query2.png)

### Query 3 Result
![Query 3](Screenshots/query3.png)

### Query 4 Result
![Query 4](Screenshots/query4.png)

### Query 5 Result
![Query 5](Screenshots/query5.png)

### Final Output
![Output](Screenshots/output.png)

---

## Key Insights

- Calculated total number of orders.
- Measured overall sales revenue.
- Identified top-selling products.
- Analyzed average product pricing.
- Retrieved and explored dataset records using SQL.

---

## Submitted by 

Vartika Chauhan

---

## Internship Program

Decode Labs Internship

---

## Project

Task 3- SQL Data Analysis Project
