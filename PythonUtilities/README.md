# Python Utilities

A small set of Python scripts that demonstrate scripting and API usage.

## Files

- `json_formatter.py` – Pretty-print a JSON file or string
- `api_get_post.py` – Simple CLI tool to send GET/POST requests
- `file_reader.py` – Safe text file reader

## Requirements

```bash
pip install requests
```

## Examples

```bash
python json_formatter.py data.json
python api_get_post.py GET https://reqres.in/api/users
python api_get_post.py POST https://reqres.in/api/users '{"name":"Megan","job":"QA Tester"}'
python file_reader.py notes.txt
```
