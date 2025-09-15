from server import mcp
from utils.file_reader import read_csv_summary

@mcp.tool()
def summarize_csv_file(filename: str) -> str:
    return read_csv_summary(filename)


'''
from server import mcp
import pandas as pd

dataframe = None  # optional: use this separately or link with FastAPI global

@mcp.tool()
def ping():
    print("Registering ping tool")
    return "MCP is alive!"

@mcp.tool()
def upload_csv_tool(file_path: str):
    """Tool to upload CSV for Claude"""
    global dataframe
    dataframe = pd.read_csv(file_path)
    return f"CSV loaded with shape {dataframe.shape}"

@mcp.tool()
def summarize_csv_tool():
    """Tool to summarize uploaded CSV for Claude"""
    global dataframe
    if dataframe is None:
        return "No CSV uploaded yet"
    return dataframe.describe().to_dict()


@mcp.tool()
def plot_column_tool(column_name: str):
    """
    Generate a plot for the given column and save as PNG.
    Claude can call this tool to get a chart.
    """
    import matplotlib.pyplot as plt
    global dataframe
    if dataframe is None:
        return "No dataset uploaded yet"
    if column_name not in dataframe.columns:
        return f"Column '{column_name}' not found"

    plt.figure()
    dataframe[column_name].hist(bins=20)
    plt.title(f"Histogram of {column_name}")
    plt.xlabel(column_name)
    plt.ylabel("Frequency")

    file_path = f"data/{column_name}_hist.png"
    plt.savefig(file_path)
    plt.close()
    return f"Plot saved at {file_path}"

'''
