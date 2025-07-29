from slack_search.searcher import SlackSearcher
import sys

def main():
    # Accept a search query and optional limits from the command line
    query = sys.argv[1] if len(sys.argv) > 1 else "test"
    result_limit = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    thread_limit = int(sys.argv[3]) if len(sys.argv) > 3 else 5

    print(f"Running Slack search for: '{query}' (results: {result_limit}, thread messages: {thread_limit})")

    searcher = SlackSearcher(result_limit=result_limit, thread_limit=thread_limit)
    results = searcher.search(query)  # Uses the class default result_limit

    print("\nSearch Results:")
    for i, res in enumerate(results):
        if isinstance(res, str):
            print(f"{i+1}. {res}")
        else:
            print(f"{i+1}. {res['text']}")
            if 'metadata' in res and res['metadata']:
                meta = res['metadata']
                print(f"   Channel: {meta.get('channel_name')} (ID: {meta.get('channel_id')})")
                print(f"   User: {meta.get('user')}")
                print(f"   Timestamp: {meta.get('timestamp')}")
                print(f"   Permalink: {meta.get('permalink')}")

    # Fetch thread context for each result (if possible)
    for i, res in enumerate(results):
        if isinstance(res, dict):
            metadata = res.get("metadata", {})
            channel_id = metadata.get("channel_id")
            ts = metadata.get("timestamp")
            if channel_id and ts:
                print(f"\nFetching thread context for result {i+1} (channel_id '{channel_id}', ts '{ts}')...")
                thread_context = searcher.get_thread_context(channel_id, ts)  # Uses the class default thread_limit
                print(f"Thread context ({len(thread_context)} messages):")
                for msg in thread_context:
                    print(f"- {msg.get('text', '')}")
            else:
                print(f"\nResult {i+1}: No channel_id or timestamp found; cannot fetch thread context.")
        else:
            print(f"\nResult {i+1}: Not a dict result; cannot fetch thread context.")

if __name__ == "__main__":
    main()