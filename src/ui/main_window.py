"""
Main Window Module

Primary GUI window for the biometric integration tool using Tkinter.
"""

import tkinter as tk
from tkinter import ttk
import logging
from typing import Optional

from ..core.config import ConfigManager


class MainWindow:
    """
    Main Application Window
    
    Primary GUI interface following TRD UI specifications.
    """
    
    def __init__(self, config_manager: ConfigManager, device_service, data_service, sync_service):
        """
        Initialize main window
        
        Args:
            config_manager: Configuration manager
            device_service: Device service instance
            data_service: Data service instance
            sync_service: Sync service instance
        """
        self.config_manager = config_manager
        self.device_service = device_service
        self.data_service = data_service
        self.sync_service = sync_service
        self.logger = logging.getLogger(__name__)
        
        # GUI components
        self.root: Optional[tk.Tk] = None
        self.notebook: Optional[ttk.Notebook] = None
        
        self._create_window()
        self._setup_ui()
        
        self.logger.info("Main window initialized")
    
    def _create_window(self):
        """Create the main window"""
        self.root = tk.Tk()
        self.root.title("Biometric Integration Tool v1.0")
        
        # Get window size from config
        ui_config = self.config_manager.get_section("ui")
        width = ui_config.get("window_width", 1024)
        height = ui_config.get("window_height", 768)
        
        self.root.geometry(f"{width}x{height}")
        self.root.minsize(800, 600)
    
    def _setup_ui(self):
        """Setup the user interface"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create tabs
        self._create_device_tab()
        self._create_sync_tab()
        self._create_logs_tab()
        self._create_settings_tab()
    
    def _create_device_tab(self):
        """Create device management tab"""
        device_frame = ttk.Frame(self.notebook)
        self.notebook.add(device_frame, text="Devices")
        
        # Placeholder content
        label = ttk.Label(device_frame, text="Device Management Panel")
        label.pack(pady=20)
    
    def _create_sync_tab(self):
        """Create synchronization tab"""
        sync_frame = ttk.Frame(self.notebook)
        self.notebook.add(sync_frame, text="Sync")
        
        # Placeholder content
        label = ttk.Label(sync_frame, text="HRMS Synchronization Panel")
        label.pack(pady=20)
    
    def _create_logs_tab(self):
        """Create logs tab"""
        logs_frame = ttk.Frame(self.notebook)
        self.notebook.add(logs_frame, text="Logs")
        
        # Placeholder content
        label = ttk.Label(logs_frame, text="System Logs Panel")
        label.pack(pady=20)
    
    def _create_settings_tab(self):
        """Create settings tab"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Settings")
        
        # Placeholder content
        label = ttk.Label(settings_frame, text="Application Settings Panel")
        label.pack(pady=20)
    
    def run(self):
        """Start the GUI main loop"""
        if self.root:
            self.logger.info("Starting GUI main loop")
            self.root.mainloop()
    
    def destroy(self):
        """Destroy the main window"""
        if self.root:
            self.root.destroy()
            self.logger.info("Main window destroyed")