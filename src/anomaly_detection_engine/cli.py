import typer
import uvicorn

app = typer.Typer()

@app.command()
def api():
    """Starts the producer SSE"""
    uvicorn.run(
        "anomaly_detection_engine.api.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
    )

if __name__ == "__main__":
    app()