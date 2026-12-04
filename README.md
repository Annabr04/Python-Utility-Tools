# Python-Utility-Tools

Small command-line utilities that demonstrate packaging, scripting, and HTTP API usage. Install with `pip install -e .` and run the console scripts, or invoke the modules under `PythonUtilities/`.

## Scripts

| Script | Entry point | Description |
|--------|-------------|-------------|
| `PythonUtilities/json_formatter.py` | `json-formatter` | Pretty-print a JSON file or string |
| `PythonUtilities/api_get_post.py` | `api-get-post` | Send a GET or POST request and print the response |
| `PythonUtilities/file_reader.py` | `file-reader` | Read a UTF-8 text file and print it (1 MiB size cap) |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Examples

```bash
json-formatter data.json
json-formatter '{"ok": true}'
api-get-post GET https://reqres.in/api/users
api-get-post POST https://reqres.in/api/users '{"name":"Megan","job":"QA Tester"}'
file-reader notes.txt
```

The same commands still work as `python PythonUtilities/json_formatter.py ...` (and likewise for the other two scripts). `api-get-post` takes the URL and optional JSON body on the command line. It does not ship with API keys. HTTP calls use a 10-second timeout. `file-reader` refuses files larger than 1 MiB.

### Exit codes (`json-formatter`)

`json-formatter` exits `1` when the input is invalid JSON, including:

- an existing file that cannot be parsed
- a raw string argument that cannot be parsed (and is not a file)

Earlier versions printed an error for a raw invalid string but exited `0`. Invalid JSON now always exits `1`.

## Tests

```bash
pip install -e ".[dev]"
ruff check .
pytest -v
```

Tests mock `requests` and do not use the live network. GitHub Actions runs ruff and pytest on Python 3.11, 3.12, and 3.13.

## License

MIT. See [LICENSE](LICENSE).
