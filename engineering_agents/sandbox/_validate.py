import gradio as gr
import app

demo = app.build_app()

assert isinstance(demo, gr.Blocks), "build_app must return a gr.Blocks instance"
print("Blocks constructed:", type(demo).__name__)
print("Validation successful: app.py imported and Blocks constructed without error.")
