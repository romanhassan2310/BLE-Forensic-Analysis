from app.database.database import Database

def main():
    db = Database()
    conn = db.connect()

    print("✅ Database Connected Successfully")

    conn.close()

if __name__ == "__main__":
    main()