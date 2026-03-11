def load_to_db(clean_data, conn):
    cursor = conn.cursor()

    create_table = """
        CREATE TABLE IF NOT EXISTS store_products (
        id SERIAL PRIMARY KEY,
        title TEXT,
        price REAL,
        description TEXT,
        category TEXT,
        rating_rate REAL,
        rating_count INTEGER
    );
    TRUNCATE TABLE store_products RESTART IDENTITY;
    """
    cursor.execute(create_table)

    insert_query = """
    INSERT INTO store_products
    (id, title, price, description, category, rating_rate, rating_count)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    for row in clean_data:
        cursor.execute(insert_query, (
            row["id"],
            row["title"],
            row["price"],
            row["description"],
            row['category'],
            row['rating_rate'],
            row['rating_count']
        ))

    conn.commit()
    cursor.close()