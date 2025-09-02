"""
Main Application Class

Central application coordinator that manages all system components
following TRD specifications for application architecture.
"""

import logging
import asyncio
import signal
import sys
from typing import Optional

from .config import ConfigManager
from .exceptions import BiometricToolException, ConfigurationError
from ..ui.main_window import MainWindow
from ..database.connection import DatabaseConnectionManager
from ..services.device_service import DeviceService
from ..services.data_service import DataService
from ..services.sync_service import SyncService


class BiometricIntegrationApp:
    """
    Main Application Class for Biometric Integration Tool
    
    Coordinates all system components and manages application lifecycle
    following the layered architecture defined in TRD.
    """
    
    def __init__(self, config_manager: ConfigManager):
        """
        Initialize the main application
        
        Args:
            config_manager: Configuration manager instance
        """
        self.config_manager = config_manager
        self.logger = logging.getLogger(__name__)
        
        # Core components (initialized later)
        self.db_manager: Optional[DatabaseConnectionManager] = None
        self.device_service: Optional[DeviceService] = None
        self.data_service: Optional[DataService] = None
        self.sync_service: Optional[SyncService] = None
        self.main_window: Optional[MainWindow] = None
        
        # Application state
        self.is_running = False
        self.shutdown_event = asyncio.Event()
        
        # Setup signal handlers
        self._setup_signal_handlers()
    
    def _setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        try:
            # Setup signal handlers for Unix systems
            signal.signal(signal.SIGINT, self._signal_handler)
            signal.signal(signal.SIGTERM, self._signal_handler)
        except AttributeError:
            # Windows doesn't have SIGTERM
            signal.signal(signal.SIGINT, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        self.logger.info(f"Received signal {signum}, initiating shutdown")
        self.shutdown()
    
    def initialize(self):
        """
        Initialize all application components
        
        This method sets up all services and components in the correct order
        according to dependency requirements.
        """
        try:
            self.logger.info("Initializing Biometric Integration Tool")
            
            # Validate configuration
            self.config_manager.validate_config()
            
            # Initialize database connection
            self._initialize_database()
            
            # Initialize services
            self._initialize_services()
            
            # Initialize UI (last to ensure all backend services are ready)
            self._initialize_ui()
            
            self.logger.info("Application initialization completed successfully")
            
        except Exception as e:
            self.logger.error(f"Application initialization failed: {e}")
            raise BiometricToolException(f"Failed to initialize application: {e}")
    
    def _initialize_database(self):
        """Initialize database connection manager"""
        try:
            db_config = self.config_manager.get_database_config()
            self.db_manager = DatabaseConnectionManager(
                config=db_config,
                pool_size=db_config.get('pool_size', 10)
            )
            self.logger.info("Database connection manager initialized")
            
        except Exception as e:
            raise ConfigurationError(f"Database initialization failed: {e}")
    
    def _initialize_services(self):
        """Initialize all business services"""
        try:
            # Initialize data service first (others depend on it)
            self.data_service = DataService(self.db_manager)
            
            # Initialize device service
            self.device_service = DeviceService(self.db_manager, self.data_service)
            
            # Initialize sync service
            self.sync_service = SyncService(self.db_manager, self.data_service)
            
            self.logger.info("All services initialized successfully")
            
        except Exception as e:
            raise BiometricToolException(f"Service initialization failed: {e}")
    
    def _initialize_ui(self):
        """Initialize user interface"""
        try:
            # Create main window with service dependencies
            self.main_window = MainWindow(
                config_manager=self.config_manager,
                device_service=self.device_service,
                data_service=self.data_service,
                sync_service=self.sync_service
            )
            
            self.logger.info("User interface initialized")
            
        except Exception as e:
            raise BiometricToolException(f"UI initialization failed: {e}")
    
    def run(self):
        """
        Run the main application
        
        This method starts the application and handles the main event loop.
        """
        try:
            # Initialize all components
            self.initialize()
            
            # Set running flag
            self.is_running = True
            
            self.logger.info("Starting Biometric Integration Tool")
            
            # Start the main UI event loop
            self.main_window.run()
            
        except KeyboardInterrupt:
            self.logger.info("Application interrupted by user")
        except Exception as e:
            self.logger.error(f"Application error: {e}")
            raise
        finally:
            self.shutdown()
    
    def shutdown(self):
        """
        Graceful shutdown of the application
        
        Ensures all resources are properly cleaned up.
        """
        if not self.is_running:
            return
        
        self.logger.info("Shutting down Biometric Integration Tool")
        self.is_running = False
        self.shutdown_event.set()
        
        try:
            # Shutdown services in reverse order
            if self.sync_service:
                self.sync_service.shutdown()
            
            if self.device_service:
                self.device_service.shutdown()
            
            if self.data_service:
                self.data_service.shutdown()
            
            # Close database connections
            if self.db_manager:
                self.db_manager.close_all_connections()
            
            # Destroy UI
            if self.main_window:
                self.main_window.destroy()
            
            self.logger.info("Application shutdown completed")
            
        except Exception as e:
            self.logger.error(f"Error during shutdown: {e}")
    
    def get_status(self) -> dict:
        """
        Get current application status
        
        Returns:
            Dictionary with status information for all components
        """
        status = {
            "application": {
                "running": self.is_running,
                "version": self.config_manager.get("application", "version"),
            },
            "database": {
                "connected": bool(self.db_manager and self.db_manager.get_pool_status()),
            },
            "services": {
                "device_service": bool(self.device_service),
                "data_service": bool(self.data_service),
                "sync_service": bool(self.sync_service),
            }
        }
        
        return status