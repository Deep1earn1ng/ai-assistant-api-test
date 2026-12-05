# -*- coding: utf-8 -*-
import requests


def test_context_inherit(base_url, headers):
    """多轮对话：第二问的指代能被正确理解"""
    s = requests.Session()
    r1 = s.post(base_url + "/api/qa", json={"query": "循环泵的检修周期是多久"}, headers=headers, timeout=30)
    sid = r1.json().get("session_id")
    r2 = s.post(base_url + "/api/qa", json={"query": "它的备件有哪些", "session_id": sid}, headers=headers, timeout=30)
    assert r2.status_code == 200
    # TODO: 校验回答中是否延续了“循环泵”这个上下文


def test_session_isolated(base_url, headers):
    """不同会话之间上下文不串"""
    a = requests.post(base_url + "/api/qa", json={"query": "设备 A 的参数"}, headers=headers, timeout=30).json()
    b = requests.post(base_url + "/api/qa", json={"query": "设备 B 的参数"}, headers=headers, timeout=30).json()
    assert a.get("session_id") != b.get("session_id")
