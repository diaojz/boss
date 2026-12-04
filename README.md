# boss · 前端 / 全栈 / AI Agent 面试卡片

[boss.chengbei.org](https://boss.chengbei.org)（GitHub Pages，`diaojz/boss`，公开）

一次只聊一道题的面试卡片，也能当自学题库：29 题、8 层由浅入深，每题三层追问（说清楚 → 有案例 → 有取舍）+ 好回答信号与红旗。

## 用法
- **面试模式**：一次一题，点「继续深聊」或按空格逐层解锁追问；候选人评分 1–5、笔记、标星。
- **自学模式**（顶部按钮）：五层全部展开，每题可标「已掌握」（`D`），章节条显示掌握进度。
- **操作**：桌面 `←` `→` 切题、`空格` 深聊、`S` 标星、`1`–`5` 打分；手机左右滑切题、双击空白处深聊。
- **筛选**：只看标星、未问过、打乱；最后一页可导出面试记录（Markdown）。
- 笔记、评分、标星、掌握进度只存在本机浏览器（localStorage），页面已设 `noindex`。

## 开发
- 源码：`src/questions.js`（题目）、`src/template.html`（界面）、`src/build.py`（拼成单文件 `index.html`）
- 改题后：`python3 -I src/build.py`，再提交推送
- 滑动组件：[Swiper](https://swiperjs.com) 11（MIT，已内嵌，离线可用）

## 部署
- GitHub Pages（main 分支根目录），`CNAME` = `boss.chengbei.org`，已强制 HTTPS。
- Cloudflare DNS：`CNAME boss → diaojz.github.io`，仅 DNS（灰云）。
- 新域名证书不会自动签发：设置自定义域名后若提示 certificate does not exist yet，把 Pages 的 cname 清空再设回来即可触发（约 1 分钟），再开 Enforce HTTPS。
- 本机 Clash 会让该域名返回 502，属代理问题；用手机流量或加直连规则。

## 隐私
- 候选人简历、复盘、交接文档放 `.private/`（已 `.gitignore`），仓库公开内容不含任何候选人信息。
