# Gen AI API Basics

Three small Python scripts using the Gemini API.

| Script | What it shows |
| --- | --- |
| `1_chat.py` | A basic chat call |
| `2_json_output.py` | Free text to validated JSON with Pydantic |
| `3_embeddings.py` | Semantic similarity with embeddings and cosine score |

## Run

Needs Python 3.11+ and a key from https://aistudio.google.com

```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"      # PowerShell: $env:GEMINI_API_KEY="your-key"
python 1_chat.py
```
