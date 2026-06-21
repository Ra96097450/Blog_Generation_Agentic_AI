# Blog Generation Project

An AI-powered blog generation service built with **LangGraph** and **Groq LLM**. This project uses an agentic graph-based architecture to automatically generate blog titles and content based on user-provided topics.

## Features

- 🤖 **AI-Powered Blog Generation** - Generate complete blog posts with titles and content
- 📊 **Graph-Based Architecture** - Uses LangGraph for orchestrated multi-step processing
- ⚡ **Fast LLM Integration** - Powered by Groq's high-speed language models
- 🌐 **REST API** - FastAPI-based HTTP endpoint for blog generation
- 🔄 **State Management** - Type-safe state management with Pydantic models
- 🚀 **Ready for Deployment** - Configured for easy deployment and scaling

## Project Structure

```
BLOG_GENERATION_AGENTIC_AI/
├── app.py                      # FastAPI application entry point
├── main.py                     # CLI entry point
├── payload.json                # Example request payload
├── pyproject.toml              # Project configuration and dependencies
├── README.md                   # This file
└── src/
    ├── graphs/
    │   ├── __init__.py
    │   └── graph_builder.py    # LangGraph workflow builder
    ├── llms/
    │   ├── __init__.py
    │   └── groqllm.py          # Groq LLM configuration
    ├── nodes/
    │   ├── __init__.py
    │   └── blognode.py         # Blog generation nodes
    └── states/
        ├── __init__.py
        └── blogstate.py        # State definitions and schemas
```

## Installation

### Prerequisites
- Python 3.13+
- Groq API Key
- `uv` package manager ([install uv](https://docs.astral.sh/uv/getting-started/installation/))

### Setup

1. **Clone or extract the project**
   ```bash
   cd BLOG_GENERATION_AGENTIC_AI
   ```

2. **Install dependencies using uv**
   ```bash
   uv sync
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root:
   ```bash
   GROQ_API_KEY=your_groq_api_key_here
   LANGCHAIN_API_KEY=your_langchain_api_key_here
   ```

## Usage

### API Server

Start the FastAPI server using uv:

```bash
uv run python app.py
```

The server will run at `http://0.0.0.0:8000`

### Generate a Blog

Send a POST request to the `/generate_blog` endpoint:

```bash
curl -X POST http://localhost:8000/generate_blog \
  -H "Content-Type: application/json" \
  -d '{"topic": "The Future of Artificial Intelligence in Everyday Life"}'
```

Or use the provided example payload:

```bash
curl -X POST http://localhost:8000/generate_blog \
  -H "Content-Type: application/json" \
  -d @payload.json
```

### Response Format

```json
{
  "data": {
    "topic": "The Future of Artificial Intelligence in Everyday Life",
    "blog": {
      "title": "Generated Blog Title",
      "content": "Generated blog content..."
    },
    "current_language": "english"
  }
}
```

## Architecture

### Components

#### Graph Builder (`src/graphs/graph_builder.py`)
- Orchestrates the blog generation workflow
- Creates a LangGraph state graph with two main nodes
- Supports multiple use cases (currently "topic")

#### Blog Nodes (`src/nodes/blognode.py`)
- **title_creation**: Generates blog titles based on the topic
- **content_generator**: Creates detailed blog content

#### State Management (`src/states/blogstate.py`)
- **BlogState**: Main state TypedDict containing topic, blog, and language
- **Blog**: Pydantic model with title and content fields

#### LLM Integration (`src/llms/groqllm.py`)
- Configures and initializes Groq LLM
- Handles API authentication

### Workflow

```
START 
  ↓
title_creation (Generate title based on topic)
  ↓
content_generator (Generate blog content based on topic and title)
  ↓
END
```

## Technologies Used

- **LangGraph** - Agentic workflow orchestration
- **LangChain** - LLM framework and utilities
- **Groq** - High-performance language model inference
- **FastAPI** - Web framework for REST API
- **Pydantic** - Data validation and settings management
- **Uvicorn** - ASGI web server

## Dependencies

See `pyproject.toml` for the complete list. Key dependencies:

- `langgraph>=1.2.6` - Graph-based workflow orchestration
- `langchain>=1.3.10` - LLM framework
- `langchain-groq>=1.1.3` - Groq LLM integration
- `fastapi>=0.137.2` - Web framework
- `uvicorn>=0.49.0` - ASGI server

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `GROQ_API_KEY` | Your Groq API key | Yes |
| `LANGCHAIN_API_KEY` | LangChain API key for LangSmith integration | Optional |

## Development

### Run with Auto-Reload

```bash
uv run python app.py
```

The server runs with `reload=True` by default for development.

### CLI Usage

```bash
uv run python main.py
```

## Extending the Project

### Add New Blog Generation Workflows

1. Create a new node in `src/nodes/blognode.py`
2. Add it to the graph in `src/graphs/graph_builder.py`
3. Connect edges to define the workflow

### Add New LLM Providers

1. Create a new file in `src/llms/` (e.g., `openai_llm.py`)
2. Implement the LLM configuration
3. Update graph builder to support the new provider

### Add New Endpoints

Add new POST endpoints in `app.py` and implement corresponding graph configurations.

## Troubleshooting

### API Key Issues
- Ensure `GROQ_API_KEY` is set in your `.env` file
- Verify the API key is valid and has appropriate permissions

### Connection Errors
- Check that the Groq API is accessible
- Verify network connectivity

### Performance Issues
- Groq's LLM is optimized for speed; consider adjusting model parameters
- Monitor token usage and API rate limits

## Future Enhancements

- [ ] Support for multiple blog types (tutorial, news, opinion, etc.)
- [ ] Multi-language blog generation
- [ ] Blog post refinement and editing workflows
- [ ] Database integration for blog storage
- [ ] User authentication and authorization
- [ ] Analytics and usage tracking
- [ ] Web UI for blog generation

## License

Specify your license here (e.g., MIT, Apache 2.0, etc.)

## Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a pull request

## Support

For issues or questions:
- Check the project documentation
- Review LangGraph documentation: https://langchain-ai.github.io/langgraph/
- Review LangChain documentation: https://python.langchain.com/
- Check Groq documentation: https://groq.com/

## Authors

Rajib Seakh ----->>>>
Email id: rajibseakh89@gmail.com

## Acknowledgments

- Built with [LangGraph](https://langchain-ai.github.io/langgraph/)
- Powered by [Groq](https://groq.com/)
- Framework by [LangChain](https://langchain.com/)
