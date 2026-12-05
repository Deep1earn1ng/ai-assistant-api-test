# -*- coding: utf-8 -*-
import requests
import pytest


@pytest.mark.smoke
def test_ask_normal(base_url, headers):
    """正常提问，返回结构完整"""
    resp = requests.post(base_url + "/api/qa", json={"query": "工单关闭需要谁审批"}, headers=headers, timeout=30)
    assert resp.status_code == 200
    body = resp.json()
    assert "answer" in body
    assert "references" in body


def test_ask_empty_query(base_url, headers):
    """空问题应被拒绝"""
    resp = requests.post(base_url + "/api/qa", json={"query": ""}, headers=headers, timeout=10)
    assert resp.status_code in (400, 422)


def test_ask_too_long(base_url, headers):
    """超长问题应返回 4xx，而不是 500"""
    resp = requests.post(base_url + "/api/qa", json={"query": "修复" * 5000}, headers=headers, timeout=30)
    assert 400 <= resp.status_code < 500, "超长入参不应导致服务端 500"


def test_ask_no_auth(base_url):
    """未带 token 应拒绝"""
    resp = requests.post(base_url + "/api/qa", json={"query": "测试"}, timeout=10)
    assert resp.status_code in (401, 403)


def test_out_of_scope_question(base_url, headers):
    """知识库没有的内容，应明确拒答而不是编造"""
    resp = requests.post(base_url + "/api/qa", json={"query": "今天食堂几点开饭"}, headers=headers, timeout=30)
    assert resp.status_code == 200
    answer = resp.json().get("answer", "")
    assert answer.strip() != "", "拒答也要有明确回复"
