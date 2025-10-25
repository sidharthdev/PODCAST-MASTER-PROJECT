"""
Configuration loader for different environments.

This module provides centralized configuration management
with environment-specific settings.
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from functools import lru_cache


class ConfigLoader:
    """Configuration loader with environment support."""
    
    def __init__(self, environment: str = None):
        """
        Initialize configuration loader.
        
        Args:
            environment: Environment name (dev, staging, prod)
        """
        self.environment = environment or os.getenv('ENVIRONMENT', 'development')
        self.config_dir = Path(__file__).parent
        self._config = None
    
    @lru_cache(maxsize=1)
    def load_config(self) -> Dict[str, Any]:
        """
        Load configuration for current environment.
        
        Returns:
            Configuration dictionary
        """
        config_file = self.config_dir / f"{self.environment}.yaml"
        
        if not config_file.exists():
            raise FileNotFoundError(f"Configuration file not found: {config_file}")
        
        with open(config_file, 'r') as f:
            config = yaml.safe_load(f)
        
        # Resolve environment variables
        config = self._resolve_env_vars(config)
        
        return config
    
    def _resolve_env_vars(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """
        Resolve environment variables in configuration.
        
        Args:
            config: Configuration dictionary
            
        Returns:
            Configuration with resolved environment variables
        """
        if isinstance(config, dict):
            return {k: self._resolve_env_vars(v) for k, v in config.items()}
        elif isinstance(config, list):
            return [self._resolve_env_vars(item) for item in config]
        elif isinstance(config, str) and config.startswith('${') and config.endswith('}'):
            # Extract environment variable name
            env_var = config[2:-1]
            # Handle default values
            if ':-' in env_var:
                var_name, default_value = env_var.split(':-', 1)
                return os.getenv(var_name, default_value)
            else:
                return os.getenv(env_var, config)
        else:
            return config
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key.
        
        Args:
            key: Configuration key (supports dot notation)
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        if self._config is None:
            self._config = self.load_config()
        
        keys = key.split('.')
        value = self._config
        
        try:
            for k in keys:
                value = value[k]
            return value
        except (KeyError, TypeError):
            return default
    
    def get_database_url(self) -> str:
        """Get database URL."""
        return self.get('database.url')
    
    def get_redis_url(self) -> str:
        """Get Redis URL."""
        return self.get('redis.url')
    
    def get_secret_key(self) -> str:
        """Get secret key."""
        return self.get('security.secret_key')
    
    def get_cors_origins(self) -> list:
        """Get CORS allowed origins."""
        return self.get('cors.allowed_origins', [])
    
    def get_audio_settings(self) -> Dict[str, Any]:
        """Get audio processing settings."""
        return self.get('audio_processing', {})
    
    def get_cloud_storage_settings(self) -> Dict[str, Any]:
        """Get cloud storage settings."""
        return self.get('cloud_storage', {})
    
    def is_debug(self) -> bool:
        """Check if debug mode is enabled."""
        return self.get('app.debug', False)
    
    def get_logging_config(self) -> Dict[str, Any]:
        """Get logging configuration."""
        return self.get('logging', {})


# Global configuration instance
config = ConfigLoader()


def get_config() -> ConfigLoader:
    """Get global configuration instance."""
    return config


def get_database_url() -> str:
    """Get database URL from configuration."""
    return config.get_database_url()


def get_redis_url() -> str:
    """Get Redis URL from configuration."""
    return config.get_redis_url()


def get_secret_key() -> str:
    """Get secret key from configuration."""
    return config.get_secret_key()


def get_cors_origins() -> list:
    """Get CORS allowed origins from configuration."""
    return config.get_cors_origins()


def is_debug() -> bool:
    """Check if debug mode is enabled."""
    return config.is_debug()



