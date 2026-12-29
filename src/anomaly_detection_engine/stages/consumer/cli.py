import threading
import typer
from anomaly_detection_engine.stages.consumer.service import Consumer
from anomaly_detection_engine.stages.consumer.ui.main import main


dashboard_app = typer.Typer()

@dashboard_app.command("run-dash")
def run_dashboard():
    print("dashboard initialized")
    # consumer = Consumer()
    # t1 = threading.Thread(target=consumer.recieve, name="consumer:reciever")
    # t1.start()
    main()
    # t1.join(.3)


if __name__ == "__main__":
    # response = asyncio.run(
    #     messenger.run(func_callable=runner)
    # )
    # print(response)
    dashboard_app()