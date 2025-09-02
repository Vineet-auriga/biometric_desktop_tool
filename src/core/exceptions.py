"""
Custom Exception Classes for Biometric Integration Tool

Defines hierarchy of exceptions used throughout the application following TRD specifications.
"""


class BiometricToolException(Exception):
    """
    Base exception for all biometric tool-related errors
    
    All custom exceptions should inherit from this base class to maintain
    consistent error handling throughout the application.
    """
    pass


class DatabaseConnectionError(BiometricToolException):
    """
    Raised when database connection operations fail
    
    This includes connection pool exhaustion, PostgreSQL server unavailability,
    authentication failures, and other database connectivity issues.
    """
    pass


class DeviceConnectionError(BiometricToolException):
    """
    Raised when biometric device communication fails
    
    This includes network connectivity issues, device authentication failures,
    protocol errors, and device hardware problems.
    """
    pass


class ValidationError(BiometricToolException):
    """
    Raised when data validation fails
    
    This includes invalid attendance records, malformed device configurations,
    constraint violations, and business rule violations.
    """
    pass


class ConfigurationError(BiometricToolException):
    """
    Raised when configuration loading or validation fails
    
    This includes missing configuration files, invalid configuration values,
    and environment setup issues.
    """
    pass


class SyncError(BiometricToolException):
    """
    Raised when HRMS synchronization operations fail
    
    This includes API connectivity issues, authentication failures,
    data format mismatches, and conflict resolution failures.
    """
    pass