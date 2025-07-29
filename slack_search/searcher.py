from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from .config import get_env
import os
import numpy as np

class SlackSearcher:
    def __init__(
        self,
        slack_token=None,
        include_metadata=True,
        raw_text_output=False,
        result_limit=20,
        thread_limit=20
    ):
        self.slack_token = slack_token or get_env("SLACK_API_KEY") or os.getenv("SLACK_API_KEY")
        self.include_metadata = include_metadata
        self.raw_text_output = raw_text_output
        self.result_limit = result_limit
        self.thread_limit = thread_limit

        self.client = WebClient(token=self.slack_token)

    def search(self, query, count=None):
        count = count if count is not None else self.result_limit
        try:
            response = self.client.search_messages(query=query, count=count)
            matches = response["messages"]["matches"]
        except SlackApiError as e:
            print(f"Slack API error: {e}")
            return []

        results = []
        for match in matches:
            result_text = match["text"]
            channel_info = match.get("channel", {})
            metadata = {
                "channel_id": channel_info.get("id", ""),
                "channel_name": channel_info.get("name", ""),
                "user": match.get("username", ""),
                "timestamp": match.get("ts", ""),
                "permalink": match.get("permalink", "")
            }
            if self.raw_text_output:
                results.append(result_text)
            else:
                results.append({
                    "text": result_text,
                    "score": 0.5,
                    "metadata": metadata if self.include_metadata else {}
                })
        return results

    def get_thread_context(self, channel_id, thread_ts, limit=None):
        limit = limit if limit is not None else self.thread_limit
        try:
            thread = self.client.conversations_replies(channel=channel_id, ts=thread_ts, limit=limit)
            return thread.get("messages", [])
        except SlackApiError:
            return []