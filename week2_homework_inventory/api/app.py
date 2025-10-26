import os
import time
from flask import Flask, request, jsonify
import mysql.connector

DB_CFG = {
    "host": os.getenv("DB_HOST", "mysql-server"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "appuser"),
    "password": os.getenv("DB_PASSWORD", "apppass"),
    "database": os.getenv("DB_NAME", "inventory"),
}

app = Flask(__name__)

def get_conn():
    # simple retry to wait for DB readiness
    for _ in range(30):
        try:
            return mysql.connector.connect(**DB_CFG)
        except mysql.connector.Error:
            time.sleep(1)
    raise RuntimeError("DB not reachable")

@app.post("/products")
def add_product():
    data = request.get_json(force=True)
    name = data.get("name")
    qty = data.get("quantity")
    if not isinstance(name, str) or name.strip() == "" or not isinstance(qty, int):
        return jsonify({"error": "Invalid payload"}), 400
    conn = get_conn()
    try:
        cur = conn.cursor()
        # 查找是否已有同名产品并累加数量
        cur.execute("SELECT id, quantity FROM products WHERE name = %s", (name,))
        row = cur.fetchone()
        if row:
            prod_id, existing_qty = row
            new_qty = existing_qty + qty
            cur.execute("UPDATE products SET quantity = %s WHERE id = %s", (new_qty, prod_id))
            conn.commit()
            return jsonify({"message": "updated"}), 200
        else:
            cur.execute("INSERT INTO products (name, quantity) VALUES (%s, %s)", (name, qty))
            conn.commit()
            return jsonify({"message": "created"}), 201
    finally:
        conn.close()

@app.get("/products")
def list_products():
    conn = get_conn()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT id, name, quantity FROM products ORDER BY id ASC")
        rows = cur.fetchall()
        return jsonify(rows), 200
    finally:
        conn.close()

@app.get("/")
def health():
    return jsonify(status="ok"), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)