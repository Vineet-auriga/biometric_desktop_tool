"""
Configuration Management Module

Handles loading and management of application configuration settings
following TRD specifications for configuration management.
"""

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path
from dotenv import load_dotenv

from .exceptions import ConfigurationError


class ConfigManager:
    """
    Configuration Manager for Biometric Integration Tool
    
    Handles loading configuration from multiple sources:
    - Environment variables
    - Configuration files
    - Default values
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize configuration manager
        
        Args:
            config_file: Optional path to configuration file
        """
        self.config_file = config_file or self._get_default_config_path()
        self.config_data: Dict[str, Any] = {}
        
        # Load configuration
        self._load_environment()
        self._load_config_file()
        self._set_defaults()
    
    def _get_default_config_path(self) -> str:
        """Get default configuration file path"""
        project_root = Path(__file__).parent.parent.parent
        return str(project_root / "config" / "app_config.json")
    
    def _load_environment(self):
        """Load environment variables from .env file"""
        try:
            # Look for .env file in project root
            project_root = Path(__file__).parent.parent.parent
            env_file = project_root / ".env"
            
            if env_file.exists():
                load_dotenv(env_file)
        except Exception as e:
            # Environment loading is optional, don't fail if not available
            pass
    
    def _load_config_file(self):
        """Load configuration from JSON file"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r') as f:
                    self.config_data = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            # Config file is optional, use defaults if not available
            pass
    
    def _set_defaults(self):
        """Set default configuration values"""
        defaults = {
            "database": {
                "host": os.getenv("DB_HOST", "localhost"),
                "port": int(os.getenv("DB_PORT", "5432")),
                "database": os.getenv("DB_NAME", "biometric_integration"),
                "user": os.getenv("DB_USER", "postgres"),
                "password": os.getenv("DB_PASSWORD", ""),
                "pool_size": int(os.getenv("DB_POOL_SIZE", "10")),
                "sslmode": os.getenv("DB_SSLMODE", "prefer")
            },
            "application": {
                "name": "Biometric Integration Tool",
                "version": "1.0.0",
                "debug": os.getenv("DEBUG", "False").lower() == "true",
                "log_level": os.getenv("LOG_LEVEL", "INFO")
            },
            "ui": {
                "window_width": int(os.getenv("WINDOW_WIDTH", "1024")),
                "window_height": int(os.getenv("WINDOW_HEIGHT", "768")),
                "theme": os.getenv("UI_THEME", "default")
            },
            "sync": {
                "auto_sync_enabled": os.getenv("AUTO_SYNC", "True").lower() == "true",
                "sync_interval": int(os.getenv("SYNC_INTERVAL", "300")),  # 5 minutes
                "batch_size": int(os.getenv("SYNC_BATCH_SIZE", "1000")),
                "retry_attempts": int(os.getenv("SYNC_RETRY_ATTEMPTS", "3"))
            }
        }
        
        # Merge defaults with loaded configuration
        for section, section_config in defaults.items():
            if section not in self.config_data:
                self.config_data[section] = {}
            
            for key, default_value in section_config.items():
                if key not in self.config_data[section]:
                    self.config_data[section][key] = default_value
    
    def get(self, section: str, key: str, default: Any = None) -> Any:
        """
        Get configuration value
        
        Args:
            section: Configuration section name
            key: Configuration key
            default: Default value if not found
            
        Returns:
            Configuration value or default
        """
        try:
            return self.config_data[section][key]
        except KeyError:
            return default
    
    def get_section(self, section: str) -> Dict[str, Any]:
        """
        Get entire configuration section
        
        Args:
            section: Section name
            
        Returns:
            Dictionary of section configuration
        """
        return self.config_data.get(section, {})
    
    def get_database_config(self) -> Dict[str, Any]:
        """Get database configuration"""
        return self.get_section("database")
    
    def get_application_config(self) -> Dict[str, Any]:
        """Get application configuration"""
        return self.get_section("application")
    
    def save_config(self) -> None:
        """Save current configuration to file"""
        try:
            # Ensure config directory exists
            os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
            
            with open(self.config_file, 'w') as f:
                json.dump(self.config_data, f, indent=2)
        except Exception as e:
            raise ConfigurationError(f"Failed to save configuration: {e}")
    
    def validate_config(self) -> None:
        """Validate configuration completeness and correctness"""
        required_sections = ["database", "application"]
        
        for section in required_sections:
            if section not in self.config_data:
                raise ConfigurationError(f"Missing required configuration section: {section}")
        
        # Validate database configuration
        db_config = self.get_section("database")
        required_db_keys = ["host", "port", "database", "user"]
        
        for key in required_db_keys:
            if not db_config.get(key):
                raise ConfigurationError(f"Missing required database configuration: {key}")
        
        # Validate port is numeric
        if not isinstance(db_config.get("port"), int):
            raise ConfigurationError("Database port must be numeric")
        
        if not (1 <= db_config.get("port") <= 65535):
            raise ConfigurationError("Database port must be between 1 and 65535")