# ai-assistant-api-test

智能助手（对话类）接口的自动化测试练习。

> 个人学习项目。重点不是把框架写得多全，而是把“对话类接口该怎么测”想清楚。

## 对话接口比普通接口难测在哪

| 难点 | 处理方式 |
|---|---|
| 返回是自然语言，没有固定期望 | 断言结构 + 关键词 + 拒答标记，不做全文比对 |
| 多轮上下文 | 用 session_id 串起来，专门测上下文继承与隔离 |
| 响应慢、易超时 | 单独设超时用例，验证超时后的提示 |
| 并发下上下文串号 | 多线程并发同一用户与不同用户交叉验证 |

## 目录

```
conftest.py        登录态、测试数据、公共 fixture
tests/
  test_chat.py     会话接口用例
  test_session.py  上下文继承与隔离
  test_exception.py 异常与超时
data/
  cases.yaml       数据驱动的用例
pytest.ini
requirements.txt
```

## 运行

```bash
pip install -r requirements.txt
pytest -v --html=report.html
```

## 待完成

- [ ] 接入真实助手接口地址
- [ ] 补充并发用例（threading + 校验 session 隔离）
- [ ] 增加响应时间断言
- [ ] 报告接入 allure
