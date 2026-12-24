import gradio as gr

from backend import handle_login


def on_login_click(username: str, password: str) -> str:
    """
    Wrapper that calls backend.handle_login and returns the message string.
    Wired to the Login button's click event.
    """
    return handle_login(username, password)


def build_app():
    """
    Construct and return the Gradio Blocks application.

    Returns:
        A configured gr.Blocks instance with all components and event handlers wired.
    """
    with gr.Blocks() as demo:
        gr.Markdown("# Login")

        username = gr.Textbox(label="Username", placeholder="Enter username")

        password = gr.Textbox(label="Password", type="password", placeholder="Enter password")

        login_button = gr.Button("Login", variant="primary")

        message = gr.Markdown(label="Message")

        login_button.click(
            fn=on_login_click,
            inputs=[username, password],
            outputs=[message],
        )

    return demo


if __name__ == "__main__":
    demo = build_app()
    demo.launch()
