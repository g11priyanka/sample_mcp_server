from server import mcp

# Import tools so they register with @mcp.tool()
import tools.csv_tools
import tools.parquet_tools

if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run()
