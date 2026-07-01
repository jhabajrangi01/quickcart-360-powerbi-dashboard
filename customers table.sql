CREATE DATABASE quickcart360;

USE QuickCart360;

CREATE TABLE customers (

    customer_id VARCHAR(10) PRIMARY KEY,

    customer_name VARCHAR(100),

    gender VARCHAR(10),

    age INT,

    city VARCHAR(50),

    state VARCHAR(50),

    join_date DATE,

    acquisition_channel VARCHAR(50)

);

