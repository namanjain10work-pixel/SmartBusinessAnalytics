CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100),
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20) UNIQUE,
    city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE categories(
	category_id SERIAL PRIMARY KEY,
	category_name VARCHAR (100)  UNIQUE NOT NULL
);

CREATE TABLE suppliers(
	supplier_id SERIAL PRIMARY KEY,
	supplier_name VARCHAR(100) NOT NULL,
	contact_email VARCHAR(255) UNIQUE NOT NULL,
	city VARCHAR(100),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE products(
	product_id SERIAL PRIMARY KEY,
	product_name VARCHAR(100) NOT NULL,
	category_id INT NOT NULL,
	FOREIGN KEY (category_id)REFERENCES categories(category_id),
	supplier_id INT NOT NULL,
	FOREIGN KEY (supplier_id)REFERENCES suppliers(supplier_id),
	price DECIMAL(10,2) NOT NULL ,
	stock_quantity INT DEFAULT 0 CHECK(stock_quantity >= 0),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP	
);

CREATE TABLE employees (
    employee_id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    department VARCHAR(50),
    salary DECIMAL(10, 2)
		CHECK (salary >= 0),
    hire_date DATE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE orders(
	order_id SERIAL PRIMARY KEY,
	customer_id INT NOT NULL ,
	FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
	employee_id INT  ,
	FOREIGN KEY (employee_id) REFERENCES employees (employee_id),
	order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	status Varchar(20) NOT NULL,
	CONSTRAINT chk_order_status
		CHECK (status IN ('Pending', 'Shipped', 'Delivered','Cancelled')),
	total_amount DECIMAL(10,2) NOT NULL
		 CHECK (total_amount >= 0),
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE order_items(
    order_item_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL
        CHECK(quantity > 0),
    unit_price DECIMAL(10,2) NOT NULL
        CHECK(unit_price >= 0),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    FOREIGN KEY (product_id)
        REFERENCES products(product_id),
    UNIQUE(order_id, product_id)
);


CREATE TABLE payments (
    payment_id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
	FOREIGN KEY (order_id) REFERENCES orders(order_id),
    payment_method VARCHAR(50) NOT NULL
        CHECK (
            payment_method IN (
                'Credit Card',
                'Debit Card',
                'UPI',
                'Net Banking',
                'Cash'
            )
        ),
    payment_status VARCHAR(20) NOT NULL
        CHECK (
            payment_status IN (
                'Pending',
                'Completed',
                'Failed',
                'Refunded'
            )
        ),
    amount DECIMAL(10,2) NOT NULL
        CHECK (amount >= 0),
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP  
);
