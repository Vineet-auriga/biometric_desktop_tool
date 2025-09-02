"""
Logging Configuration Module

Provides centralized logging setup following TRD specifications
for 90-day retention and structured logging.
"""

import logging
import logging.handlers
import os
from pathlib import Path
from typing import Optional


def setup_logging(
    log_level: str = "INFO",
    log_file: Optional[str] = None,
    console_logging: bool = True,
    max_bytes: int = 100 * 1024 * 1024,  # 100MB
    backup_count: int = 90  # 90 days retention
) -> logging.Logger:
    """
    Setup application logging with rotation and retention
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional log file path
        console_logging: Whether to log to console
        max_bytes: Maximum log file size before rotation
        backup_count: Number of backup files to keep
        
    Returns:
        Configured root logger
    """
    # Create logs directory if it doesn't exist
    project_root = Path(__file__).parent.parent.parent
    log_dir = project_root / "logs"
    log_dir.mkdir(exist_ok=True)
    
    # Set default log file if not provided
    if log_file is None:
        log_file = log_dir / "biometric_tool.log"
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Add file handler with rotation
    file_handler = logging.handlers.RotatingFileHandler(
        log_file,
        maxBytes=max_bytes,
        backupCount=backup_count,
        encoding='utf-8'
    )
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)
    
    # Add console handler if requested
    if console_logging:
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        root_logger.addHandler(console_handler)
    
    # Log initial message
    root_logger.info("Logging system initialized")
    root_logger.info(f"Log level: {log_level}")
    root_logger.info(f"Log file: {log_file}")
    
    return root_logger


class StructuredLogger:
    """
    Structured logger for consistent log formatting
    """
    
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
    
    def log_event(self, level: str, event: str, **kwargs):
        """
        Log structured event with additional context
        
        Args:
            level: Log level
            event: Event description
            **kwargs: Additional context data
        """
        log_method = getattr(self.logger, level.lower())
        
        # Format message with context
        message = f"Event: {event}"
        if kwargs:
            context_str = ", ".join(f"{k}={v}" for k, v in kwargs.items())
            message += f" | Context: {context_str}"
        
        log_method(message)
    
    def log_performance(self, operation: str, duration: float, **kwargs):
        """Log performance metrics"""
        self.log_event(
            "info",
            f"Performance: {operation}",
            duration=f"{duration:.3f}s",
            **kwargs
        )
    
    def log_error(self, error: Exception, operation: str, **kwargs):
        """Log error with context"""
        self.log_event(
            "error",
            f"Error in {operation}: {str(error)}",
            error_type=type(error).__name__,
            **kwargs
        )