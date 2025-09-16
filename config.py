"""
Configuration for Databricks and LangGraph Integration
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Anthropic API Configuration
ANTHROPIC_CONFIG = {
    "api_key": os.getenv("ANTHROPIC_API_KEY", "your_anthropic_api_key_here"),
    "model": "claude-3-5-sonnet-20241022"
}

# Databricks connection settings
DATABRICKS_CONFIG = {
    "server_hostname": os.getenv("DATABRICKS_SERVER_HOSTNAME", "your_databricks_server_here"),
    "http_path": os.getenv("DATABRICKS_HTTP_PATH", "/sql/1.0/warehouses/your_warehouse_id"),
    "access_token": os.getenv("DATABRICKS_ACCESS_TOKEN", "your_databricks_token_here"),
    "catalog": "campaign",
    "schema": "silver"
}

# Table names
TABLES = {
    "campaigns": "campaign",
    "reports": "reports"
}

# LangGraph Configuration
LANGGRAPH_CONFIG = {
    "max_iterations": 10,
    "temperature": 0.1,
    "system_prompt": """You are a marketing analytics assistant with access to Databricks data.
You can help users analyze campaign performance, reports data, and marketing metrics.

Available data sources:
- Campaign data: campaign.silver.campaign (campaign_id, campaign_name, status, channel, budget, start_date, end_date)
- Reports data: campaign.silver.reports (report_id, campaign_id, impressions, clicks, conversions, cost, CTR, CVR)

Always provide clear, actionable insights based on the actual data."""
}

