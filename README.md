# qbRenameFile

一个用于自动重命名 qBittorrent 种子文件的 Python 工具。

## 功能

- 通过 qBittorrent Web API 连接到本地 qBittorrent 实例
- 自动识别匹配特定模式的种子
- 批量重命名种子文件
- 支持异步并发操作，提高重命名效率

## 要求

- Python >= 3.10
- httpx >= 0.28.1
- qBittorrent 实例运行在 `http://localhost:8080`

## 安装

使用 `uv` 包管理器安装依赖：

```bash
uv sync
```

或使用 pip：

```bash
pip install -r requirements.txt
```

## 配置

编辑 `main.py` 中的以下配置：

```python
URL = "http://localhost:8080"  # qBittorrent Web UI 地址

# 在 login() 函数中填入你的凭证
name = "your_username"
password = "your_password"
```

## 使用

运行脚本：

```bash
python main.py
```

### 工作流程

1. **登录**：使用提供的凭证登录 qBittorrent
2. **获取种子列表**：从 qBittorrent 获取所有种子信息
3. **过滤**：根据正则表达式模式筛选需要重命名的种子
4. **重命名**：异步批量重命名匹配的种子文件

## 正则表达式模式

默认匹配模式：

```
\[Sakurato\]\s+(Sousou\s+no\s+Frieren\s+S2)\s+\[(\d+)\](.*)
```

重命名模式：

```
\1E\2 \3
```

**示例**：
- 原始名称：`[Sakurato] Sousou no Frieren S2 [02][HEVC-10bit 1080p AAC][CHS&CHT].mkv`
- 重命名后：`Sousou no Frieren S2E02 [HEVC-10bit 1080p AAC][CHS&CHT].mkv`

## 输出

脚本会在 `out.json` 中保存获取的种子列表信息，便于调试和查看。

## 注意事项

- 确保 qBittorrent 正在运行且 Web UI 已启用
- 首次运行前，请验证登录凭证是否正确
- 脚本会异步执行重命名操作，请耐心等待完成
- 重命名操作的结果会在控制台输出

## 故障排除

### 登录失败
- 检查 qBittorrent 是否正在运行
- 验证用户名和密码是否正确
- 确保 Web UI 地址配置正确

### 没有种子被重命名
- 检查正则表达式模式是否与种子名称匹配
- 查看 `out.json` 文件中的种子列表
- 验证种子的 `root_path` 字段值

### 异步任务失败
- 检查网络连接
- 查看控制台错误信息
- 确保 qBittorrent API 响应正常

## 许可证

MIT
