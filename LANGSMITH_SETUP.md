# LangSmith Configuration Guide

## What is LangSmith?

LangSmith is a unified platform for debugging, testing, and monitoring LangChain applications. With LangSmith tracing enabled, your code reviewer will automatically log all LLM calls, including:

- Input/output data
- Token usage
- Latency metrics
- Error information
- Custom metadata

## Setup Instructions

### 1. Get Your LangSmith API Key

1. Go to [LangSmith](https://smith.langchain.com/)
2. Sign up or log in
3. Navigate to Settings → API Keys
4. Create a new API key and copy it

### 2. Configure Your Environment

Choose one of the following methods:

#### Option A: Using Environment Variables (Recommended)

1. Create or update your `.env` file in the project root:

```bash
LANGSMITH_API_KEY=your_api_key_here
LANGSMITH_PROJECT=code-reviewer
```

2. Restart your Streamlit app

#### Option B: Using Streamlit Secrets

1. Create `.streamlit/secrets.toml` in your project root (if it doesn't exist):

```toml
LANGSMITH_API_KEY = "your_api_key_here"
LANGSMITH_PROJECT = "code-reviewer"
```

2. Restart your Streamlit app

#### Option C: Docker/Deployment

Set environment variables in your deployment configuration:

```bash
export LANGSMITH_API_KEY=your_api_key_here
export LANGSMITH_PROJECT=code-reviewer
```

### 3. Verify LangSmith is Enabled

When you run the app, you should see a badge in the top-right corner:
- **🔍 LangSmith Enabled** - Tracing is active
- **⊘ LangSmith Disabled** - Tracing is not configured

## What Gets Traced?

With LangSmith enabled, each code review will create a trace that includes:

1. **Code Review Trace**
   - Language of the code being reviewed
   - Code length and preview
   - Model being used (llama-3.3-70b-versatile)
   - Temperature and max tokens
   - Generated review output

2. **Metrics**
   - Response time
   - Token usage
   - API errors (if any)

3. **Metadata**
   - Application: `automated_code_reviewer`
   - Language: The programming language being reviewed

## Viewing Traces in LangSmith

1. Go to [LangSmith Dashboard](https://smith.langchain.com/)
2. Select your project (`code-reviewer` by default)
3. View all traces, filter by date, latency, tokens, etc.
4. Click on individual traces to see detailed input/output

## Environment Variables Reference

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `LANGSMITH_API_KEY` | Yes | None | Your LangSmith API key |
| `LANGSMITH_PROJECT` | No | `code-reviewer` | Project name for organizing traces |
| `LANGSMITH_TRACING` | Auto | `true` | Enable/disable tracing |
| `LANGSMITH_ENDPOINT` | Auto | `https://api.smith.langchain.com` | LangSmith API endpoint |

## Troubleshooting

### Traces Not Appearing?

1. Verify `LANGSMITH_API_KEY` is set correctly
2. Check that the API key is not expired
3. Ensure the project name matches your LangSmith project
4. Restart the Streamlit app after setting environment variables

### Performance Impact?

LangSmith tracing adds minimal overhead (~10-50ms) and is non-blocking. Reviews will complete slightly slower but all functionality remains the same.

### Costs?

- LangSmith has a free tier with trace logging included
- Free tier includes up to 1 million trace events/month
- Paid plans available for higher volumes

## Integration Details

The tracing is integrated in:

- `utils/tracing.py` - Core LangSmith initialization and context managers
- `reviewer.py` - Automatically wraps code review calls with tracing
- `app.py` - Displays LangSmith status in the UI

Each code review creates a trace with contextual information that helps you:
- Monitor performance over time
- Debug any issues with reviews
- Analyze token usage patterns
- Track API reliability

## Example LangSmith Trace Structure

```
code_review
├── language: "Python"
├── code_length: 256
├── code_preview: "def calculate_sum(numbers):..."
└── response: "The code is well-optimized..."
```

For more information, see [LangSmith Documentation](https://docs.smith.langchain.com/).
