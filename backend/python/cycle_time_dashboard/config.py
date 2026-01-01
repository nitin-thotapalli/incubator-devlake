"""
Configuration file for CycleFix AI Dashboard
"""

import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class DashboardConfig:
    """Dashboard configuration settings"""

    # Application
    app_title: str = "CycleFix AI"
    app_icon: str = "🚀"
    layout: str = "wide"

    # Screen dimensions
    screen_width: int = 1440
    screen_height: int = 900

    # Theme colors
    primary_color: str = "#667EEA"
    secondary_color: str = "#764BA2"
    success_color: str = "#48BB78"
    warning_color: str = "#ECC94B"
    danger_color: str = "#F56565"
    background_color: str = "#0E1117"
    card_background: str = "#1E2127"

    # Metrics thresholds
    cycle_time_elite: float = 1.0  # days
    cycle_time_high: float = 7.0
    cycle_time_medium: float = 30.0

    burnout_risk_high: float = 0.8  # 80% load
    burnout_risk_medium: float = 0.6  # 60% load

    # Data refresh
    refresh_interval: int = 300  # seconds (5 minutes)
    cache_ttl: int = 600  # seconds (10 minutes)

@dataclass
class IntegrationConfig:
    """External integration configuration"""

    # Database
    db_host: Optional[str] = os.getenv("DEVLAKE_DB_HOST", "localhost")
    db_port: int = int(os.getenv("DEVLAKE_DB_PORT", "3306"))
    db_user: Optional[str] = os.getenv("DEVLAKE_DB_USER", "devlake")
    db_password: Optional[str] = os.getenv("DEVLAKE_DB_PASSWORD", "")
    db_name: str = os.getenv("DEVLAKE_DB_NAME", "lake")

    # GitHub OAuth
    github_client_id: Optional[str] = os.getenv("GITHUB_CLIENT_ID")
    github_client_secret: Optional[str] = os.getenv("GITHUB_CLIENT_SECRET")

    # Jira OAuth
    jira_client_id: Optional[str] = os.getenv("JIRA_CLIENT_ID")
    jira_client_secret: Optional[str] = os.getenv("JIRA_CLIENT_SECRET")

    # Gmail OAuth
    gmail_client_id: Optional[str] = os.getenv("GMAIL_CLIENT_ID")
    gmail_client_secret: Optional[str] = os.getenv("GMAIL_CLIENT_SECRET")

    # Slack
    slack_webhook_url: Optional[str] = os.getenv("SLACK_WEBHOOK_URL")
    slack_channel: str = os.getenv("SLACK_CHANNEL", "#engineering")

# Singleton instances
dashboard_config = DashboardConfig()
integration_config = IntegrationConfig()
