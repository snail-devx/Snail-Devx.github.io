# snail-devx.github.io

`snail-devx` 的 GitHub Pages 用户级站点仓库，公开地址：[https://snail-devx.github.io/](https://snail-devx.github.io/)

> 当前 GitHub 仓库名为 `Snail-Devx.github.io`，建议改为全小写 `snail-devx.github.io` 以严格符合 Pages 用户级站点命名要求。

## 启用 Pages

1. 在仓库 **Settings → Pages → Build and deployment** 中选择 **Deploy from a branch**，分支 `main`、目录 `/ (root)`，保存。
2. 推送后等待约 1–10 分钟，访问 [https://snail-devx.github.io/](https://snail-devx.github.io/)。

## 日常更新

```bash
# 修改 index.html 后
git add .
git commit -m "update site"
git push
```

## 本地预览

直接用浏览器打开 `index.html`，或在目录下运行任意静态服务器，例如：

```bash
python -m http.server 8000
```

## 许可

MIT，见 [LICENSE](LICENSE)。
