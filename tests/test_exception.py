# -*- coding: utf-8 -*-
import time
import requests
import pytest


@pytest.mark.slow
def test_response_time(base_url, headers):
    """单次问答响应时间应可控"""
    start = time.time()
    requests.post(base_url + "/api/qa", json={"query": "压力阀校验周期"}, headers=headers, timeout=60)
    cost = time.time() - start
    assert cost < 10, "单次问答超过 10 秒，需排查检索或生成链路"


def test_invalid_json(base_url, headers):
    """非法 JSON 不应导致 500"""
    resp = requests.post(base_url + "/api/qa", data="{bad json", headers=headers, timeout=10)
    assert 400 <= resp.status_code < 500
