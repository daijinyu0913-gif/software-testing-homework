# 实验三：代码审查

## 实验目标

通过真实 Pull Request 完成“开发者提交 - Reviewer 拒绝 - 开发者修改 - Reviewer 通过 - 合并”。不要伪造评论或审批；Reviewer 应使用另一 GitHub 账号，或邀请同学协作。

## 准备一个合理的审查缺陷

最终代码已经正确设置 timeout。实验时从 main 新建分支，再临时将 `api_client.py` 中 `get_post` 的请求改为不带 timeout 的 `requests.get(url)`，以便 Reviewer 识别真实的可靠性风险。

```bash
git checkout main
git pull origin main
git checkout -b feature/improve-http-request
# 编辑 api_client.py：临时移除 get_post 请求中的 timeout
git add api_client.py
git commit -m "feat: add post query client"
git push -u origin feature/improve-http-request
```

在 GitHub 创建面向 main 的 Pull Request，描述新增/修改内容和测试方式，并邀请另一账号或同学作为 Reviewer。

## 第一次审查：Request changes

Reviewer 应检查请求是否可能无限等待、HTTP 错误是否被处理，以及更改是否有测试。可在缺少 timeout 的代码行留下简短评论：

> 网络请求没有设置 timeout。远程服务无响应时程序可能长期阻塞，请设置合理超时，并确认调用方能处理 requests 异常。

Reviewer 选择 **Request changes**。此时截图 PR 的 Files changed 页面、行级评论和 Changes requested 状态。

## 修改并重新提交

开发者将调用恢复为最终正确形式：

```python
response = requests.get(url, timeout=self.timeout)
response.raise_for_status()
```

实际项目中保留现有的清晰多行写法即可。然后执行并提交：

```bash
pytest -v
git add api_client.py
git commit -m "fix: add timeout to HTTP request"
git push
```

push 会自动更新原 Pull Request，不要新建第二个 PR。

## 第二次审查、通过与合并

Reviewer 查看新提交和 CI 结果，确认 timeout 与异常处理已存在，然后选择 **Approve**。开发者确认最初被指出的修改确实包含在最终 diff 中，待检查通过后点击 **Merge pull request**。最后本地同步：

```bash
git checkout main
git pull origin main
git log --oneline --graph -8
```

报告证据应覆盖：第一版缺陷、Reviewer 的 Request changes、修复提交、Approve、Merge 后提交历史。评论、审批与合并必须由真实平台操作产生。
