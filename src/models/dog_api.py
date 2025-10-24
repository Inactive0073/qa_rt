from typing import Optional, Any

import json
import requests
from urllib.parse import urljoin


class DogApiClientError(RuntimeError):
    pass


class DogApiClient:
    BASE = "https://dog.ceo/api/"

    def __init__(self, session=None):
        self.session = session or requests.Session()
        self._last_response: Optional[requests.Response] = None
        self._last_json: Optional[dict[Any, Any]] = None

    def _get(self, path: str):
        url = urljoin(self.BASE, path.lstrip("/"))
        self._last_response = self.session.get(url, timeout=10)
        try:
            self._last_json = self._last_response.json()
        except ValueError:
            self._last_json = None
        return self

    def random_image(self):
        return self._get("/breeds/image/random")

    def breed_list(self):
        return self._get("/breeds/list/all")

    def breed_random_image(self, breed):
        return self._get(f"/breed/{breed}/images/random")

    def should_be_success(self):
        assert self._last_json is not None, "No JSON in last response"
        assert self._last_json.get("status") == "success" and (
            self._last_response is not None
            and self._last_response.status_code in (200, 201)
        ), f"Status is not success: {self._last_json}"
        return self

    def should_be_error(self):
        assert self._last_json is not None, "No JSON in last response"
        assert self._last_json.get("status") == "error", (
            f"Status is not error: {self._last_json}"
        )
        return self

    def should_be_not_found(self):
        assert self._last_json is not None, "No JSON in last response"
        code = self._last_json.get("code")
        if code is None:
            assert (
                self._last_response is not None
                and self._last_response.status_code == 404
            ), f"Status is not 404: {self._last_json}"
        else:
            assert code == 404 and self._last_json.get("status") == "error", (
                f"Status is not 404: {self._last_json}"
            )
        return self

    def should_have_message_url(self):
        msg = (self._last_json or {}).get("message")
        assert isinstance(msg, str) and msg.startswith("http"), (
            f"Message is not a URL: {msg}"
        )
        return self

    @property
    def last_response(self):
        if self._last_response is None:
            raise DogApiClientError(
                "No last response available — did you call a request method?"
            )
        return self._last_response

    @property
    def last_json(self):
        if self._last_json is None:
            raise DogApiClientError(
                "No JSON available — did you call a request method?"
            )
        return self._last_json

    def json(self):
        return self.last_json
