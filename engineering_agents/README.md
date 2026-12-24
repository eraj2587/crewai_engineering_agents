# Engineering Agents Crew

Welcome to the Engineering Agents Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:

```bash
crewai install
```

### Customizing

**Add your** `DEEPAI_API_KEY` and `GEMINI_API_KEY` **into the** `.env` **file**
**and ** `SERPER_API_KEY` **if you want to user SERPER web search tool**

- Modify `src/engineering_agents/config/agents.yaml` to define your agents
- Modify `src/engineering_agents/config/tasks.yaml` to define your tasks
- Modify `src/engineering_agents/crew.py` to add your own logic, tools and specific args
- Modify `src/engineering_agents/main.py` to add custom inputs for your agents and tasks

### gemini specific configurations

Add google genai package via command 
```sh
uv add "crewai[google-genai]"
```
#for mcp tool binding

```sh
uv run python -c "import crewai; print(crewai.__version__, crewai.__file__)"
uv run python -c "import crewai.mcp.tool_resolver; print('OK')"
```

Add below code to crew.py file to initialize gemini LLM

```python
    load_dotenv(override=True)
    API_KEY= os.getenv("GEMINI_API_KEY")

    gemini_llm_3_8_flash = LLM(
        model="gemini/gemini-3.8-flash",  # Note the 'gemini/' prefix
        temperature=0.7,
    )

    gemini_llm_4_hydrogen = LLM(
        model="gemini/gemini-4-hydrogen",  # Note the 'gemini/' prefix
        temperature=0.7,
    )

    gemini_llm_3_1_flash_lite = LLM(
        model="gemini/gemini-3.1-flash-lite",  # Note the 'gemini/' prefix
        temperature=0.7,
    )

    local_llm = LLM(
    model="ollama/qwen3:8b",  # Must match a model shown in `ollama list` install it first ollama pull qwen3:8b
    base_url="http://localhost:11434/v1"
)

    openrouter_llm = LLM(
        model="openrouter/openrouter/free",
        base_url="https://openrouter.ai/api/v1",
        api_key=os.environ["OPENROUTER_API_KEY"],
    )
    #....
    #use above llm object while initializing Agent
```

For LiteLLM provider support, install `litellm` directly with `uv add litellm`.
Avoid `uv add "crewai[litellm]"` with CrewAI 1.14.4: its extra currently selects
LiteLLM versions whose pinned OpenAI and python-dotenv dependencies conflict with CrewAI.

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai traces enable
$ crewai run
```

This command initializes the engineering_agents Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the create a `report.md` file with the output of a research on LLMs in the root folder.

## Understanding Your Crew

The engineering_agents Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

## Support

For support, questions, or feedback regarding the engineering_agents Crew or crewAI.

- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
