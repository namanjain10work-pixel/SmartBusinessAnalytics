from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
from typing import Optional

app = FastAPI()
def get_connection():
    return psycopg2.connect(
        dbname="insightDB",
        user="postgres",
        password="NAMAN2005",
        host="localhost",
        port="5432"
    )

class Customer(BaseModel):
    first_name: str
    last_name: Optional[str] = None
    email: str

class RevenueResponse(BaseModel):
    total_revenue: float


@app.get("/")
def home():
    return {
        "message": "Smart Business Analytics Platform"
    }


@app.get("/health")
def api_health():
    return {
        "status": "healthy",
        "database": "insightDB",
        "api": "running"
    }


@app.get("/top-customers")
def top_customers():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            c.customer_id,
            c.first_name || ' ' || c.last_name AS customer_name,
            ROUND(SUM(o.total_amount), 2) AS total_spent,
            COUNT(o.order_id) AS total_orders
        FROM customers c
        JOIN orders o
            ON c.customer_id = o.customer_id
        WHERE o.status != 'Cancelled'
        GROUP BY c.customer_id, customer_name
        ORDER BY total_spent DESC
        LIMIT 10;
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {
            "customer_id": row[0],
            "customer_name": row[1],
            "total_spent": float(row[2]),
            "total_orders": row[3]
        }
        for row in rows
    ]


@app.get("/revenue", response_model=RevenueResponse)
def total_revenue():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COALESCE(SUM(total_amount), 0)
        FROM orders
        WHERE status != 'Cancelled';
    """)

    total = cur.fetchone()[0]

    cur.close()
    conn.close()

    return {
        "total_revenue": float(total)
    }


@app.get("/top-products")
def top_products(limit: int = 10):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            p.product_name,
            ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
        FROM order_items oi
        JOIN products p
            ON oi.product_id = p.product_id
        GROUP BY p.product_name
        ORDER BY revenue DESC
        LIMIT %s;
    """, (limit,))

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {
            "product_name": row[0],
            "revenue": float(row[1])
        }
        for row in rows
    ]

@app.get("/revenue-by-category")
def revenue_by_category():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            c.category_name,
            ROUND(SUM(oi.quantity * oi.unit_price), 2) AS revenue
        FROM order_items oi
        JOIN products p
            ON oi.product_id = p.product_id
        JOIN categories c
            ON p.category_id = c.category_id
        GROUP BY c.category_name
        ORDER BY revenue DESC;
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {
            "category": row[0],
            "revenue": float(row[1])
        }
        for row in rows
    ]

@app.get("/employee-performance")
def employee_performance():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT
            e.employee_id,
            e.first_name || ' ' || e.last_name AS employee_name,
            ROUND(SUM(o.total_amount), 2) AS revenue_generated,
            COUNT(o.order_id) AS orders_handled
        FROM employees e
        JOIN orders o
            ON e.employee_id = o.employee_id
        WHERE o.status != 'Cancelled'
        GROUP BY e.employee_id, employee_name
        ORDER BY revenue_generated DESC
        LIMIT 10;
    """)

    rows = cur.fetchall()

    cur.close()
    conn.close()

    return [
        {
            "employee_id": row[0],
            "employee_name": row[1],
            "revenue_generated": float(row[2]),
            "orders_handled": row[3]
        }
        for row in rows
    ]


@app.get("/customers/{customer_id}")
def get_customer(customer_id: int):
    return {
        "customer_id": customer_id
    }

@app.get("/products")
def get_products(limit: int = 10):
    return {
        "limit": limit
    }

@app.post("/customers")
def create_customer(customer: Customer):
    return {
        "message": "Customer created successfully",
        "customer": customer
    }
