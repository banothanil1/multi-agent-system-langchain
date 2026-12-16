from src.pipeline.pipeline import run_reasearch_pipeline
from rich import print

topic = "what is the impact of ai on job market in 2026"
output = run_reasearch_pipeline(topic)
print(output)   