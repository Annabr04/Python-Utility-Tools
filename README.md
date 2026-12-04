# Python-Utility-Tools

Short Python scripts that demonstrate scripting and HTTP API usage.

## Scripts

All three live in `PythonUtilities/`.

- `json_formatter.py` — pretty-print a JSON file or string
- `api_get_post.py` — send a GET or POST request and print the response
- `file_reader.py` — read a text file and print it

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Examples

```bash
python PythonUtilities/json_formatter.py data.json
python PythonUtilities/api_get_post.py GET https://reqres.in/api/users
python PythonUtilities/api_get_post.py POST https://reqres.in/api/users '{"name":"Megan","job":"QA Tester"}'
python PythonUtilities/file_reader.py notes.txt
```

`api_get_post.py` takes the URL and optional JSON body on the command line. It does not ship with API keys.


## Tests

```bash
pip install -r requirements.txt
pytest -v
```

`pytest.ini` sets `pythonpath = PythonUtilities`. HTTP calls in `api_get_post.py` use a 10-second timeout (tests mock `requests`; no live network). `file_reader.py` refuses files larger than 1 MiB.

## License

MIT. See [LICENSE](LICENSE).
