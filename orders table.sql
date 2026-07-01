CREATE TABLE orders (

    order_id VARCHAR(10) PRIMARY KEY,

    customer_id VARCHAR(10),

    order_date DATE,

    payment_method VARCHAR(50),

    coupon_used VARCHAR(10),

    delivery_days INT,

    order_status VARCHAR(20),

    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id)

);
