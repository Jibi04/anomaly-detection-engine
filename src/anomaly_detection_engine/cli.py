import typer
import uvicorn
from anomaly_detection_engine.stages.consumer.cli import dashboard_app
from anomaly_detection_engine.stages.translator.cli import translator_app
from anomaly_detection_engine.stages.producer.cli import producer_app

app = typer.Typer()
app.add_typer(dashboard_app)
app.add_typer(translator_app)
app.add_typer(producer_app)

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