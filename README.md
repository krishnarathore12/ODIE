# `.env` File Format for UV Sync & Run

This project uses a `.env` file to manage environment variables for running and syncing with [uv](https://github.com/astral-sh/uv).

## Example `.env` File

```env
GOOGLE_API_KEY=
GROQ_API_KEY=
LMNR_PROJECT_API_KEY=
ANONYMIZED_TELEMETRY=false
```

## Usage

1. **Create a `.env` file** in your project root with the required variables.
2. **Sync dependencies** using:
    ```sh
    uv sync
    ```
3. **Run the application**:
    ```sh
    uv run main.py
    ```

## Notes

- To use your own browser see https://docs.browser-use.com/customize/browser/real-browser
- Uncomment the Laminar.initialize() and add the api key in .env.
