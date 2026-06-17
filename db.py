import config
import mysql.connector

class Database:

    def __init__(self):

        self.conn = mysql.connector.connect(
            host=config.DB_HOST,
            user=config.DB_USER,
            password=config.DB_PASSWORD,
            database=config.DB_NAME
        )

        self.cursor = self.conn.cursor(dictionary=True)

    def select(self, table, where=None):

        query = f"SELECT * FROM {table}"
        values = []

        if where:

            conditions = []

            for column, value in where.items():

                conditions.append(f"{column}=%s")
                values.append(value)

            query += " WHERE " + " AND ".join(conditions)

        self.cursor.execute(query, values)

        return self.cursor.fetchall()

    def row(self, table, where=None):

        query = f"SELECT * FROM {table}"
        values = []

        if where:

            conditions = []

            for column, value in where.items():

                conditions.append(f"{column}=%s")
                values.append(value)

            query += " WHERE " + " AND ".join(conditions)

        query += " LIMIT 1"

        self.cursor.execute(query, values)

        return self.cursor.fetchone()