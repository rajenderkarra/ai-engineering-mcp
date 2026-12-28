from mcp_engineering.mcp_servers.weather_server import mcp

if __name__ == "__main__":
    mcp.run(transport="stdio")
