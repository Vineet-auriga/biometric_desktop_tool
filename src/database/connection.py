"""
Database Connection Manager

PostgreSQL connection pooling implementation following TRD specifications.
"""

import psycopg2
from psycopg2 import pool
import threading
from contextlib import contextmanager
from typing import Generator, Dict
import logging

from ..core.exceptions import DatabaseConnectionError


class DatabaseConnectionManager:
    """
    PostgreSQL connection pool manager
    
    Provides thread-safe connection pooling with automatic connection management.
    """
    
    def __init__(self, config: Dict[str, str], pool_size: int = 10):
        """
        Initialize connection pool
        
        Args:
            config: Database configuration dictionary
            pool_size: Maximum number of connections in pool
        """
        self.config = config
        self.pool_size = pool_size
        self._connection_pool = None
        self._lock = threading.Lock()
        self.logger = logging.getLogger(__name__)
        
        # Initialize connection pool
        self._initialize_pool()
    
    def _initialize_pool(self):
        """Initialize PostgreSQL connection pool"""
        try:
            self._connection_pool = psycopg2.pool.ThreadedConnectionPool(
                1, self.pool_size,
                host=self.config['host'],
                port=self.config['port'],
                database=self.config['database'],
                user=self.config['user'],
                password=self.config['password'],
                connect_timeout=30
            )
            self.logger.info("Database connection pool initialized")
        except (Exception, psycopg2.DatabaseError) as error:
            raise DatabaseConnectionError(f"Error while connecting to PostgreSQL: {error}")
    
    @contextmanager
    def get_connection(self) -> Generator[psycopg2.extensions.connection, None, None]:
        """
        Get connection from pool with automatic return
        
        Yields:
            PostgreSQL connection from pool
        """
        conn = None
        try:
            with self._lock:
                conn = self._connection_pool.getconn()
            
            if conn:
                conn.autocommit = False  # Enable transaction control
                yield conn
        except (Exception, psycopg2.DatabaseError) as error:
            if conn:
                conn.rollback()
            raise DatabaseConnectionError(f"Database operation failed: {error}")
        finally:
            if conn:
                with self._lock:
                    self._connection_pool.putconn(conn)
    
    def close_all_connections(self):
        """Close all connections in the pool"""
        if self._connection_pool:
            self._connection_pool.closeall()
            self.logger.info("All database connections closed")
    
    def get_pool_status(self) -> Dict[str, int]:
        """Get connection pool status"""
        if self._connection_pool:
            return {
                'total_connections': self.pool_size,
                'available_connections': len(self._connection_pool._pool),
                'used_connections': self.pool_size - len(self._connection_pool._pool)
            }
        return {'total_connections': 0, 'available_connections': 0, 'used_connections': 0}