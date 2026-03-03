import time
import MySQLdb

print("Waiting for MySQL...")

while True:
    try:
        conn = MySQLdb.connect(
            host="db",
            user="nasa_user",
            password="nasa_password",
            database="nasa_test",
        )
        conn.close()
        print("MySQL is ready!")
        break
    except Exception as e:
        print(f"MySQL not ready: {e}, retrying in 2s...")
        time.sleep(2)
