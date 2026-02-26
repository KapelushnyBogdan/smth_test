"""
Database Connector
Utility wrapper for database operations

Note: This is a convenience wrapper around DBConfig.
For direct access, use: from config.db_config import get_db_config
"""
from config.db_config import get_db_config


class DBConnector:
    """
    Database connector wrapper
    Delegates all operations to DBConfig singleton
    """
    def __init__(self):
        # Get the global DBConfig instance
        self._db = get_db_config()

    def connect(self):
        """Establish database connection"""
        return self._db.connect()

    def disconnect(self):
        """Close database connection"""
        self._db.disconnect()

    def execute_query(self, query, params=None):
        """
        Execute a query
        Args:
            query: SQL query string
            params: Query parameters (optional)
        Returns:
            Query results
        """
        return self._db.execute_query(query, params)

    def check_table_exists(self, table_name):
        """Check if table exists"""
        return self._db.check_table_exists(table_name)

    def check_record_exists(self, table_name, condition_column, condition_value):
        """
        Check if record exists in table
        Args:
            table_name: Name of the table
            condition_column: Column to check
            condition_value: Value to match
        Returns:
            True if record exists, False otherwise
        """
        return self._db.check_record_exists(table_name, condition_column, condition_value)

    @property
    def connection(self):
        """Access underlying connection"""
        return self._db._connection

    @property
    def cursor(self):
        """Access underlying cursor"""
        return self._db._cursor

# ---
# Update log:
# - 2026-02-26 22:18
