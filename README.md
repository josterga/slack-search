# 6. `slack-search` — Slack Message Search

Requires: Slack API Key

- **Description:**  
  Search Slack messages and threads, with optional embedding ranking.
- **Entrypoint:**  
  `from slack_search.searcher import SlackSearcher`
- **Configurable Arguments:**
  - `slack_token`: Slack API token (or from env).
  - `include_metadata`: Include message metadata.
  - `raw_text_output`: Return only text.
  - `result_limit`: Max results.
  - `thread_limit`: Max thread messages.

- **Example:**
  ```python
  from slack_search.searcher import SlackSearcher
  searcher = SlackSearcher(result_limit=5, thread_limit=5)
  results = searcher.search("search query")
  ```