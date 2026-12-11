
import sqlite3
import pandas as pd
import os


def create_database(df, db_path="data/retailpulse.db"):

    os.makedirs(os.path.dirname(db_path), exist_ok=True)

    connection = sqlite3.connect(db_path)

    df.to_sql(
        "sales",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    return db_path


def execute_query(query, db_path="data/retailpulse.db"):

    connection = sqlite3.connect(db_path)

    try:
        result = pd.read_sql_query(query, connection)
        return result

    finally:
        connection.close()


def get_table_info(db_path="data/retailpulse.db"):

    connection = sqlite3.connect(db_path)

    try:
        query = "PRAGMA table_info(sales)"
        result = pd.read_sql_query(query, connection)
        return result

    finally:
        connection.close()


def get_record_count(db_path="data/retailpulse.db"):

    connection = sqlite3.connect(db_path)

    try:
        result = pd.read_sql_query(
            "SELECT COUNT(*) AS total_records FROM sales",
            connection
        )

        return int(result.iloc[0]["total_records"])

    finally:
        connection.close()
