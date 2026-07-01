CREATE TABLE order_items (

    order_item_id VARCHAR(10) PRIMARY KEY,

    order_id VARCHAR(10),

    product_id VARCHAR(10),

    quantity INT,

    discount_percentage DECIMAL(5,2),

    FOREIGN KEY (order_id)
    REFERENCES orders(order_id),

    FOREIGN KEY (product_id)
    REFERENCES products(product_id)

);
SELECT COUNT(*) AS Total_Customers
FROM customers;

SELECT TOP 5 *
FROM customers;


SELECT COUNT(*) AS Total_Products
FROM products;

SELECT COUNT(*) AS Total_Orders
FROM orders;

SELECT COUNT(*) AS Total_Order_Items
FROM order_items;

SELECT
    state,
    COUNT(*) AS Total_Customers
FROM customers
GROUP BY state
ORDER BY Total_Customers DESC;



SELECT TOP 10
    c.customer_name,
    c.state,
    COUNT(o.order_id) AS Total_Orders
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id
GROUP BY c.customer_name, c.state
ORDER BY Total_Orders DESC;


SELECT
    p.category,
    SUM(oi.quantity * p.selling_price) AS Total_Revenue
FROM order_items oi
INNER JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY Total_Revenue DESC;


SELECT
    p.category,
    SUM(
        oi.quantity * (p.selling_price - p.cost_price)
    ) AS Total_Profit
FROM order_items oi
INNER JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY Total_Profit DESC;


SELECT TOP 10
    c.customer_name,
    c.state,
    SUM(oi.quantity * p.selling_price) AS Customer_Lifetime_Value
FROM customers c
INNER JOIN orders o
ON c.customer_id = o.customer_id

INNER JOIN order_items oi
ON o.order_id = oi.order_id

INNER JOIN products p
ON oi.product_id = p.product_id

GROUP BY c.customer_name, c.state

ORDER BY Customer_Lifetime_Value DESC;






SELECT
    YEAR(o.order_date) AS Order_Year,
    MONTH(o.order_date) AS Order_Month,
    SUM(oi.quantity * p.selling_price) AS Monthly_Revenue
FROM orders o
INNER JOIN order_items oi
ON o.order_id = oi.order_id

INNER JOIN products p
ON oi.product_id = p.product_id

GROUP BY
    YEAR(o.order_date),
    MONTH(o.order_date)

ORDER BY
    Order_Year,
    Order_Month;