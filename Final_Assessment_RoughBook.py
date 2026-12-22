#Q1.B

transactions = ["1200", "2500", "invalid", "1800.50",
"-300"]

#B
total = 0
for value in transactions:
    try:
        total = total + float(value)
    except ValueError:
        continue
print(total)

#Q2.D
customer_ids = [101, 102, 103, 101, 104, 102, 105, 103]

duplicates = []
for id in customer_ids:
    if customer_ids.count(id) > 1 and id not in duplicates:
        duplicates.append(id)
print(customer_ids)
print(duplicates)

#Q3.A
sales = {
"Laptop": 45000,
"Mobile": 30000,
"Tablet": 18000,
"Monitor": 25000
}

average = sum(sales.values()) / len(sales)
result = {
product: amount
for product, amount in sales.items()
if amount > average
}
print(average)
print(result)

#Q4.C

def bonus(salary, rating):
    if rating == 5:
        return salary * 0.20
    elif rating == 4:
        return salary * 0.15
    elif rating == 3:
        return salary * 0.10
    else:
        return 0

#Q5.A

#A
#result = df.groupby("Category")["Sales"].sum()
#result = result[result > 50000]
#result = result.sort_values(ascending=False)

#Q6.D

#D.SELECT c.customer_id, c.customer_name,
#COALESCE(SUM(o.amount), 0) AS total_amount
#FROM Customers c
#LEFT JOIN Orders o
#ON c.customer_id = o.customer_id
#GROUP BY c.customer_id, c.customer_name;

#Q7.B

#B.SELECT department, COUNT(*), AVG(salary)
#FROM Employees
#WHERE COUNT(*) >= 5 AND AVG(salary) > 35000
#GROUP BY department;


#Q8.C

#C.SELECT p.product_name
#FROM Products p
#LEFT JOIN OrderDetails o
#ON p.product_id = o.product_id
#WHERE o.product_id IS NULL;



#9.B

#B.SELECT employee_name, salary
# FROM Employees
#WHERE salary > (
#SELECT AVG(salary)
#FROM Employees);

#Q10.D
"""
df = df.sort_values("Date")
df = df.drop_duplicates(
subset="Transaction_ID",
keep="last"
)

#Q11.B

df.groupby("Sales").agg(
Total_Sales=("Department", "sum"),
Average_Sales=("Department", "mean")
)
"""
#Q12.C

#C. There is a strong positive linear relationship between advertising expenditure
#and sales.

#Q13.A

#A. Pie chart

#Q14.B

#B. One-to-one

#Q15.B

#B. SUM()


#Q16.C

#C. Multiple Linear Regression

#Q17.A

#A. To reduce prediction variance by combining multiple models.


#Q18.D

#D. Recall


#Q19.D


#D. Decision Tree Classification

#Q20.D

#D. Classification

#Q21.A
scores = [45, 72, 55, 80, 65]

result = [score + 5 for score in scores if score >= 60]

print(result)

#Q22.D

#SELECT d.department_id, d.department_name,
#COUNT(e.employee_id) AS employee_count
#FROM Departments d
#JOIN Employees e
#ON d.department_id = e.department_id
#GROUP BY d.department_id, d.department_name
#HAVING COUNT(e.employee_id) > 1;




#Q23.B
Q1 = 20
Q3 = 40


IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR


print(lower)
print(upper)
print(lower+upper)

#Q24.C
#C. Apply feature scaling so that both features are on comparable scales and
#neither feature dominates distance calculations

#Q25.B

#B. It combines predictions from multiple decision trees, which can reduce
#variance and improve generalization.

