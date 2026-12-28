import typer
import uvicorn
from anomaly_detection_engine.client.main import producer_app
app = typer.Typer()
app.add_typer(producer_app, name="producer")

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