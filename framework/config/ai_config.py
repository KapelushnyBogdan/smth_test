"""
AI Configuration
"""
from config.environment import get_env_config

# Get environment config instance
env = get_env_config()

AI_CONFIG = {
    'api_key': env.anthropic_api_key,
    'model': 'claude-sonnet-4-5-20250929',
    'max_tokens': 4096
}

def get_ai_config():
    """Returns AI configuration"""
    return AI_CONFIG

# ---
# Update log:
# - 2026-02-26 22:18
