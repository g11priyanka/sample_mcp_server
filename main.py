from server import mcp

# Import tools so they register with @mcp.tool()
import tools.csv_tools
import tools.parquet_tools


if __name__ == "__main__":
    print("Starting MCP server...")
    mcp.run()

'''
import threading
import io
import matplotlib
matplotlib.use("Agg")  # Non-GUI backend to avoid Tkinter errors
import matplotlib.pyplot as plt
import pandas as pd
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
from server import mcp
import tools.csv_tools  # register MCP tools
import tools.parquet_tools

# -----------------------------
# FastAPI setup
# -----------------------------
app = FastAPI()
dataframe = None  # store uploaded CSV in memory

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI is working!"}

@app.post("/upload_csv/")
async def upload_csv(file: UploadFile = File(...)):
    global dataframe
    contents = await file.read()
    dataframe = pd.read_csv(io.BytesIO(contents))
    rows, cols = dataframe.shape
    return {"message": f"Uploaded {rows} rows and {cols} columns"}

@app.get("/summary/")
def get_summary():
    global dataframe
    if dataframe is None:
        return {"error": "No dataset uploaded yet"}
    return {
        "shape": dataframe.shape,
        "columns": list(dataframe.columns),
        "summary": dataframe.describe().to_dict()
    }

@app.get("/plot/{column_name}")
def plot_column(column_name: str):
    global dataframe
    if dataframe is None:
        return {"error": "No dataset uploaded yet"}
    if column_name not in dataframe.columns:
        return {"error": f"Column '{column_name}' not found"}

    plt.figure()
    dataframe[column_name].hist(bins=20)
    plt.title(f"Histogram of {column_name}")
    plt.xlabel(column_name)
    plt.ylabel("Frequency")

    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")

# -----------------------------
# Run MCP + FastAPI together
# -----------------------------
def start_fastapi():
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)

if __name__ == "__main__":
    # Start FastAPI in a daemon thread
    threading.Thread(target=start_fastapi, daemon=True).start()

    # Start MCP in main thread
    print("Starting MCP server on default port (usually 5000)")
    mcp.run()





'''
