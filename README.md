# Databricks Data Access

This project provides a Python interface to access data from your Databricks data warehouse.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configuration:**
   Your Databricks credentials are already configured in `config.py`:
   - Server: `dbc-f4ba6223-6a9f.cloud.databricks.com`
   - Catalog: `campaign`
   - Schema: `silver`
   - Tables: `campaigns`, `reports`

## Usage

### Basic Usage

Run the main demo script:
```bash
python main.py
```

This will:
- Test the connection to Databricks
- Show available tables
- Display table structures
- Run example queries on your data

### Interactive Mode

For custom SQL queries:
```bash
python main.py --interactive
```

### Programmatic Usage

```python
from databricks_connector import DatabricksConnection
from example_queries import DatabricksQueries

# Using the connection manager
with DatabricksConnection() as db:
    # Get sample data
    campaigns = db.get_campaigns_data(limit=10)
    reports = db.get_reports_data(limit=10)
    
    # Custom query
    result = db.execute_query("SELECT * FROM campaign.silver.campaigns LIMIT 5")

# Using pre-built queries
queries = DatabricksQueries()
top_campaigns = queries.get_top_performing_campaigns(10)
recent_activity = queries.get_recent_activity(30)
```

## Available Queries

The `example_queries.py` file contains several pre-built queries:

- `get_campaigns_overview()` - Basic campaign statistics
- `get_reports_overview()` - Basic report statistics
- `get_campaigns_by_status()` - Campaigns grouped by status
- `get_reports_by_type()` - Reports grouped by type
- `get_campaign_performance()` - Campaign performance metrics
- `get_top_performing_campaigns()` - Top performing campaigns
- `get_recent_activity()` - Recent activity across both tables
- `search_campaigns()` - Search campaigns by name/description
- `get_monthly_trends()` - Monthly trends for campaigns and reports

## Files

- `config.py` - Databricks connection configuration
- `databricks_connector.py` - Main connection and query utilities
- `example_queries.py` - Pre-built query examples
- `main.py` - Demo script and interactive mode
- `requirements.txt` - Python dependencies

## Troubleshooting

If you encounter issues:

1. **Connection errors:** Verify your Databricks credentials and ensure the warehouse is running
2. **Permission errors:** Ensure you have access to the `campaign.silver` catalog and schema
3. **Import errors:** Run `pip install -r requirements.txt` to install dependencies
4. **Query errors:** Check that table names and column names exist in your schema

## Security Note

Your Databricks access token is stored in `config.py`. In production, consider using environment variables or a secure configuration management system.
