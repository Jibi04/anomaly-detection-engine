import asyncio
import typer
from anomaly_detection_engine.sims.translator import Translator

producer_app = typer.Typer()

@producer_app.command("produce")
def start_producing():
    translator = Translator()
    asyncio.run(translator.translate())


if __name__ == "__main__":
    # response = asyncio.run(
    #     messenger.run(func_callable=runner)
    # )
    # print(response)
    producer_app()