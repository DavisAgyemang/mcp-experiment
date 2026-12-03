# mcp-experiment
## English to Spanish translation

Install the dependency and run the script with a quoted phrase or piped text:

```sh
python3 -m pip install -r requirements.txt
python3 translate.py "Where is the train station?"
echo "Good morning" | python3 translate.py
```

The script sends the input text to Google Translate over the internet and prints the Spanish translation. Each invocation accepts up to 5,000 characters.
