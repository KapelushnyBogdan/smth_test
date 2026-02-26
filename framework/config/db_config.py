"""
Database Configuration
Developer: Fill in connection strings and test connection

Usage:
    from config.db_config import get_db_config

    db = get_db_config()
    db.execute_query("SELECT * FROM table")
    # Connection is already initialized
"""
from typing import Optional, Any, List, Tuple
import psycopg2
from config.environment import get_env_config


class DBConfig:
    """
    Database configuration and connection manager
    Singleton pattern with lazy connection initialization
    """
    _instance: Optional['DBConfig'] = None
    _connection = None
    _cursor = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Get environment config
        self.env = get_env_config()

        # Connection parameters
        self.config = {
            'host': self.env.db_host,
            'port': self.env.db_port,
            'database': self.env.db_name,
            'user': self.env.db_user,
            'password': self.env.db_password
        }

    def connect(self):
        """
        Initialize database connection
        Called automatically on first query if not already connected
        """
        if self._connection is None or self._connection.closed:
            self._connection = psycopg2.connect(**self.config)
            self._cursor = self._connection.cursor()
        return self._connection

    def disconnect(self):
        """Close database connection"""
        if self._cursor:
            self._cursor.close()
            self._cursor = None
        if self._connection and not self._connection.closed:
            self._connection.close()
            self._connection = None

    def _ensure_connection(self):
        """Ensure connection is established before query"""
        if self._connection is None or self._connection.closed:
            self.connect()

    def execute_query(self, query: str, params: Optional[Tuple] = None) -> Any:
        """
        Execute SQL query
        Args:
            query: SQL query string
            params: Query parameters (optional)
        Returns:
            Query results for SELECT, row count for INSERT/UPDATE/DELETE
        """
        self._ensure_connection()

        self._cursor.execute(query, params)

        if query.strip().upper().startswith('SELECT'):
            return self._cursor.fetchall()
        else:
            self._connection.commit()
            return self._cursor.rowcount

    def check_table_exists(self, table_name: str) -> bool:
        """
        Check if table exists
        Args:
            table_name: Name of the table
        Returns:
            True if exists, False otherwise
        """
        query = """
            SELECT EXISTS (
                SELECT FROM information_schema.tables
                WHERE table_name = %s
            );
        """
        result = self.execute_query(query, (table_name,))
        return result[0][0] if result else False

    def check_record_exists(self, table_name: str, condition_column: str, condition_value: Any) -> bool:
        """
        Check if record exists in table
        Args:
            table_name: Name of the table
            condition_column: Column to check
            condition_value: Value to match
        Returns:
            True if exists, False otherwise
        """
        query = f"SELECT EXISTS(SELECT 1 FROM {table_name} WHERE {condition_column} = %s);"
        result = self.execute_query(query, (condition_value,))
        return result[0][0] if result else False

    def test_connection(self) -> bool:
        """
        Test database connection
        Returns:
            True if connection successful, False otherwise
        """
        try:
            self.connect()
            # Test with simple query
            self.execute_query("SELECT 1")
            return True
        except Exception as e:
            print(f"Database connection failed: {e}")
            return False
        finally:
            self.disconnect()

    def get_config(self) -> dict:
        """Returns database configuration"""
        return self.config

    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()


# Global instance
_db_config = DBConfig()


# Convenience functions
def get_db_config() -> DBConfig:
    """Returns global database config instance"""
    return _db_config


def test_connection() -> bool:
    """Test database connection"""
    return _db_config.test_connection()

# ---
# Update log:
# - 2026-02-26 22:18
