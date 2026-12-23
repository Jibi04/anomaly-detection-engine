# YOU DON'T HAVE TO IMPLEMENT EVERYTHING YOU ENCOUNTER -- EXPAND YOUR UNDERSTANDING OF THE PROBLEM YOU'RE TRYING TO SOLVE.

## What am I working on?
- A System metric anomaly detection engine, that polls system metrics, classifies the state of the system informs the user and makes recommendations.
The purpose is to improve my systems design knowledge, math implementation and serve as an introduction to algorithms design.


## What have I done?
- The producer layer.
It polls system metrics and exposes them through an SSE (Server Sent Event) which will be eventually be injested by the algorithm layer for metrics analysis and classification.

- Designed Ingestor and Translator Schema 
I've designed communication contracts between the Ingestor (algorithm) and Translator.

- Exposed the SSE startup CLI Endpoint
I've designed a basic TYPER-base cli endpoint for starting the FastAPI server.

- Logger setup
I've setup logging using logging.config.DictConfig each stage / layer initializes it's logger name. It currently only has a console handler. It is being implemented in the producer layer already.

- The skeletal client layer 

## Where did I stop?
Testing Dashboard simulations

## What do I understand about the architecture?
The anomaly engine has Four major layers. 
i. Producer: 
polls the system metrics and exposes them using and SSE, its deployment design would feature Redis-Streams for streaming the metrics rather an SSE.
ii. Ingestor (algorithm): 
Connects to the Producer SSE server ingests metrics and performs computations determing the state of the system
iii. Translator:
Called by the ingestor, converts ingestor numbers to human readable text and offers recommendations where necessary, sends the translated information initially through a websocket to the dashboard. It's deployment design would feature Redis-Streams for streaming translator response.
iv. Client:
The Dashboard that renders the information sent from the translator using a live dashboard interface it would render the information initially using typer and rich layout eventually for deployment it would be rendered using prometheus + grafana for the initial deployment and eventually introduce a web interface.

## What don't I understand?
- How to design the anomaly detection algorithm
- How the Translator would convert the algorithm results into human readable text (do I make a generic rule or make it intelligent or attach an agent for translation.)
- how to design the translated schema to reflect the metrics not just a single metric

## What should I investigate next?
- Redis-Streams
- How proffesional anomaly detection systems work. 

## What would I implement next?
- Live state for the client dashboard

## What is the smallest meaningful thing I can attempt tomorrow
- Determine the Translated results schema for client consumption
- A simple redis-stream implementation

## resources
- https://docs.victoriametrics.com/anomaly-detection/
- https://www.meegle.com/en_us/topics/anomaly-detection/advanced-anomaly-detection-techniques