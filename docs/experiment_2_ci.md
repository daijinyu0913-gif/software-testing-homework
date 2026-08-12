# 实验二：持续集成测试

## 正常配置

`.github/workflows/test.yml` 在 push 到 main 以及面向 main 的 Pull Request 时运行：检出代码、配置 Python 3.11、安装依赖、执行 `pytest -v`。先把最终正确代码推送到 GitHub，确认 Actions 中出现一次真实成功运行。

## 人工演示“失败 - 分析 - 修复 - 成功”

以下操作必须在你自己的 GitHub 仓库实际完成。为避免影响 main，建议在实验分支操作：

```bash
git checkout -b experiment/ci-failure-demo
```

1. 在 `tests/test_api.py` 的 `test_nonexistent_post_returns_404` 中，临时把正确的 `404` 改为错误的 `201`。这是有意制造的断言错误，实际响应仍是 404。
2. 本地运行 `pytest -v`，确认失败并理解差异。
3. 提交并推送：

```bash
git add tests/test_api.py
git commit -m "test: demonstrate CI failure"
git push -u origin experiment/ci-failure-demo
```

4. 在 GitHub 为该分支创建面向 main 的 Pull Request，以触发 `pull_request` 工作流。
5. Actions 变红后，进入失败运行，展开 `Run tests`。截图应同时包含仓库/工作流身份、红色失败状态、失败用例名和 `assert 404 == 201` 附近信息。
6. 把 `201` 改回正确的 `404`，先本地运行 `pytest -v`，再提交：

```bash
git add tests/test_api.py
git commit -m "fix: correct API test assertion"
git push
```

7. 等待同一个 Pull Request 的新工作流运行。截图绿色运行概要，以及展开后的 `Run tests` 通过信息。

## 分析要点

第一次失败的根因是测试预期错误，不是 API 返回错误。第二次提交修正测试预期后，GitHub Actions 自动重新安装依赖并回归测试，形成“发现 - 定位 - 修改 - 再测试”的闭环。最终仓库和合并内容必须保持 `404`，不要保留故意错误。报告只能填写你看到的真实 Actions 运行时间、状态和链接。
