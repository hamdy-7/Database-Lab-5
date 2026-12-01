# Lab 5: Complex Queries in SQL & Library Intelligence Hub
**Student Name:** Hamdy Mabrouk Abdelhamid  
**Student ID:** 2304121  

---

## Project Overview
This project represents Part II of Lab 5, extending the Library Management System database with a 7th table (`REVIEW`), complex SQL subqueries, set operations (`UNION`, `INTERSECT`, `EXCEPT`), `CASE`/`COALESCE` analytics, and a Bonus Optimization using database Views (`book_details`). All queries are integrated into a Flask Web Dashboard.

---

## Step-by-Step Setup & Execution

### 1. Database Setup (MySQL)
Run the DDL and DML scripts using your MySQL client:

```bash
mysql -u root -p < problem2_DDL.sql
mysql -u root -p < problem2_DML.sql