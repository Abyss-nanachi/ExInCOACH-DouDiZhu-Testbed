# Project Name

------

## **Backend**: A Django-based web service providing RESTful API support.

- **Frontend**: The `llm_agent` module handles LLM-powered decision-making (e.g., game strategies, reasoning tasks).
- **Extensibility**: You can easily switch between different LLMs (such as Qwen, GPT, DeepSeek, etc.) by modifying `llm_agent/models.py`.

------

## Usage Instructions

### 1. Environment Setup

Make sure Python (≥ 3.8) is installed, then create and activate a virtual environment:

```
python -m venv venv
source venv/bin/activate      # Linux/macOS
# or
venv\Scripts\activate         # Windows
```

Install dependencies (assuming you have a `requirements.txt` file):

```
pip install -r requirements.txt
```

------

### 2. Start the Backend Server

Navigate to the project root directory and launch the Django development server:

```
cd pve_server
python manage.py runserver
```

Visit: http://127.0.0.1:8000

------

### 3. Launch the Frontend LLM Agent

Run the agent from the `llm_agent` directory:

```
cd pve_server/llm_agent
python run_douzero.py
```

This script starts an LLM-based DouZero agent to perform gameplay or testing tasks.

------

### 4. Switching the LLM Model

You can change the default model by editing the configuration in `llm_agent/models.py`. 

------

## Output Files

- Experimental results are saved to:
  - `experiment_results.csv`
  - `v3_results.csv`
- Runtime logs are written to:
  - `llm_agent_log.txt`

------

## References

- Django Official Documentation
- Hugging Face Transformers
- Qwen Model Guide

------

## Contributions & Feedback

We welcome Issues and Pull Requests!
 If you have any questions, feel free to contact us at: **your-email@example.com**