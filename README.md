# 软件测试综合实验

本项目以公开 REST 服务 [JSONPlaceholder](https://jsonplaceholder.typicode.com/) 的 posts 接口为测试对象，用一套简洁的 Python 代码完成南京航空航天大学《软件测试综合实验》中三个实验：服务单元测试、持续集成测试和代码审查。

## 实验目的

- 根据接口的缺陷风险设计测试，而不是单纯堆积用例。
- 使用 pytest 完成接口校验、参数化和异常路径测试。
- 使用 GitHub Actions 在 push 和 Pull Request 时自动执行测试。
- 使用分支、Pull Request 和 Reviewer 完成代码审查闭环。

## 项目结构

```text
api_client.py                  REST API 客户端
validator.py                   返回数据验证函数
main.py                        接口调用演示
tests/test_api.py              pytest 测试用例
.github/workflows/test.yml     GitHub Actions 配置
docs/                          风险分析和实验指导文档
```

## 环境要求

- Python 3.9 或更高版本（CI 使用 Python 3.11）
- 可访问 `https://jsonplaceholder.typicode.com`
- Git（实验二、三需要 GitHub 仓库）

## 安装、运行和测试

```bash
python -m pip install -r requirements.txt
python main.py
pytest -v
```

JSONPlaceholder 的 POST 是模拟写入：响应会返回新 id，但数据不会永久保存。

## 三个实验

1. 服务单元测试：阅读 [实验一说明](docs/experiment_1_unit_test.md)，运行 `pytest -v` 并记录真实结果。
2. 持续集成测试：推送到 GitHub 后，工作流会自动安装依赖并运行 pytest；失败到成功的演示见 [实验二说明](docs/experiment_2_ci.md)。
3. 代码审查：新建功能分支并提交 Pull Request，由另一账号或同学先 Request changes，修改后再 Approve 和 Merge；详见 [实验三说明](docs/experiment_3_code_review.md)。

建议按 [截图清单](docs/screenshot_checklist.md) 收集证据，并在截图中显示姓名、学号或仓库身份信息。
