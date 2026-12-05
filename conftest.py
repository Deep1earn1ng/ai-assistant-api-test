# -*- coding: utf-8 -*-
import os
import pytest
import requests

BASE_URL = os.getenv("ASSISTANT_BASE_URL", "http://127.0.0.1:8000")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def token(base_url):
    """登录拿 token。TODO: 替换为真实登录接口"""
    resp = requests.post(base_url + "/api/login", json={"username": "tester", "password": "123456"}, timeout=10)
    if resp.status_code != 200:
        pytest.skip("登录失败，跳过需要鉴权的用例")
    return resp.json().get("token", "")


@pytest.fixture
def headers(token):
    return {"Authorization": "Bearer " + token, "Content-Type": "application/json"}
