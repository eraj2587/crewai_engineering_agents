import inspect

import gradio as gr

print("Blocks signature:", inspect.signature(gr.Blocks.__init__))
print()
print("launch signature:", inspect.signature(gr.Blocks.launch))
print()
try:
    t = gr.themes.Base(
        primary_hue=gr.themes.colors.amber,
        secondary_hue=gr.themes.colors.blue,
        neutral_hue=gr.themes.colors.slate,
    )
    print("theme object ok:", type(t))
    with gr.Blocks(theme=t) as demo:
        gr.Markdown("# hi")
    print("Blocks with theme constructed OK")
except Exception as e:
    print("theme error:", type(e).__name__, e)
