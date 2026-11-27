"""Offline unit tests for scripts/groww_research.py."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from scripts.groww_research import GrowwAuthError, GrowwResearchClient, handle_mcp_message


def _mock_response(status: int, payload: dict) -> MagicMock:
    resp = MagicMock()
    resp.status_code = status
    resp.json.return_value = payload
    resp.text = json.dumps(payload)
    return resp


class GrowwResearchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.cache_path = Path(self.tmpdir.name) / "token_cache.json"
        self.env_patch = patch.dict(
            "os.environ",
            {
                "GROWW_API_KEY": "test_api_key_123",
                "GROWW_ACCESS_SECRET": "test_secret_456",
                "GROWW_ACCESS_TOKEN": "",
                "GROWW_TOTP_SECRET": "",
            },
            clear=False,
        )
        self.env_patch.start()
        self.client = GrowwResearchClient(env_path=Path(self.tmpdir.name) / "missing.env", cache_path=self.cache_path)

    def tearDown(self) -> None:
        self.env_patch.stop()
        self.tmpdir.cleanup()

    @patch("scripts.groww_research.requests.post")
    def test_approval_auth_caches_token_and_redacts_secrets_on_403(self, mock_post: MagicMock) -> None:
        mock_post.return_value = _mock_response(
            403,
            {"error": {"errorCode": "403", "errorMessage": "Session approval required before generating token test_secret_456"}},
        )
        with self.assertRaises(GrowwAuthError) as ctx:
            self.client.authenticate()
        self.assertNotIn("test_secret_456", str(ctx.exception))
        self.assertIn("Approve today's API session", str(ctx.exception))

        mock_post.return_value = _mock_response(200, {"token": "tok_abc", "expiry": "2099-01-01T06:00:00"})
        first = self.client.authenticate()
        second = self.client.authenticate()
        self.assertEqual(first["token"], "tok_abc")
        self.assertEqual(second["source"], "cache")
        self.assertEqual(mock_post.call_count, 2)

    @patch("scripts.groww_research.requests.get")
    @patch("scripts.groww_research.requests.post")
    def test_401_refreshes_cached_token_and_fetches_candles(self, mock_post: MagicMock, mock_get: MagicMock) -> None:
        self.cache_path.write_text(json.dumps({"token": "stale_tok", "expiry": "2099-01-01T06:00:00"}), encoding="utf-8")
        mock_post.return_value = _mock_response(200, {"token": "fresh_tok", "expiry": "2099-01-01T06:00:00"})
        mock_get.side_effect = [
            _mock_response(401, {"message": "expired"}),
            _mock_response(200, {"payload": {"candles": [[1700000000, 100, 105, 99, 104, 1000]]}}),
        ]
        res = self.client.get_historical_candles("RELIANCE", days=5, interval_minutes=1440)
        self.assertEqual(len(res["payload"]["candles"]), 1)
        self.assertEqual(mock_get.call_count, 2)
        self.assertEqual(mock_get.call_args.kwargs["params"]["trading_symbol"], "RELIANCE")

    @patch("scripts.groww_research.requests.get")
    def test_mcp_initialize_list_and_call(self, mock_get: MagicMock) -> None:
        with patch.dict("os.environ", {"GROWW_ACCESS_TOKEN": "direct_tok"}, clear=False):
            init_resp = handle_mcp_message(self.client, {"jsonrpc": "2.0", "id": 1, "method": "initialize"})
            list_resp = handle_mcp_message(self.client, {"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
            mock_get.return_value = _mock_response(200, {"payload": {"last_price": 2950.5}})
            call_resp = handle_mcp_message(
                self.client,
                {
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {"name": "groww_get_quote", "arguments": {"symbol": "RELIANCE"}},
                },
            )
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "groww-research")
        self.assertEqual(len(list_resp["result"]["tools"]), 5)
        self.assertFalse(call_resp["result"]["isError"])
        self.assertIn("2950.5", call_resp["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
