#!/usr/bin/env python3
"""
Cross-Platform Biometric Device Integration Desktop Tool
Main Application Entry Point

Author: Development Team
Created: September 02, 2025
Version: 1.0.0
"""

import sys
import os
import asyncio
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent))

from core.app import BiometricIntegrationApp
from core.config import ConfigManager
from utils.logger import setup_logging


def main():
    """Main application entry point"""
    try:
        # Setup logging
        setup_logging()
        
        # Load configuration
        config_manager = ConfigManager()
        
        # Create and run application
        app = BiometricIntegrationApp(config_manager)
        
        # Run the application
        app.run()
        
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()