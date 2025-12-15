import sqlite3
import os

# Database helper module for product queries
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, "database")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "products.db")


def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            qty INTEGER NOT NULL DEFAULT 1
        )
        """
    )
    # customers table for customer details form
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY,
            organization TEXT,
            contact_person TEXT,
            designation TEXT,
            email TEXT,
            mobile TEXT,
            address TEXT,
            industries TEXT,
            prefer_dates TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def add_product(name: str, price: float, qty: int = 1):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO products (name, price, qty) VALUES (?, ?, ?)", (name, price, qty))
    conn.commit()
    last = cur.lastrowid
    conn.close()
    return {"id": last, "name": name, "price": price, "qty": qty}


def list_products():
    conn = get_conn()
    cur = conn.execute("SELECT id, name, price, qty FROM products")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


def add_customer(organization: str = None, contact_person: str = None, designation: str = None,
                 email: str = None, mobile: str = None, address: str = None,
                 industries: str = None, prefer_dates: str = None):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO customers (organization, contact_person, designation, email, mobile, address, industries, prefer_dates) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (organization, contact_person, designation, email, mobile, address, industries, prefer_dates)
    )
    conn.commit()
    last = cur.lastrowid
    conn.close()
    return {
        "id": last,
        "organization": organization,
        "contact_person": contact_person,
        "designation": designation,
        "email": email,
        "mobile": mobile,
        "address": address,
        "industries": industries,
        "prefer_dates": prefer_dates,
    }


def list_customers():
    conn = get_conn()
    cur = conn.execute("SELECT id, organization, contact_person, designation, email, mobile, address, industries, prefer_dates FROM customers")
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()
    return rows


# Initialize DB on import
init_db()
