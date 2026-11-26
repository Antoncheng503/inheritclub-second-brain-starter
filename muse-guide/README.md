# Muse 教學網站（圖文版）

依 Drive「交接手冊_Muse教學網站圖文版.md」製作。靜態輸出在 `dist/`，入口 `dist/index.html`，步驟圖在 `dist/assets/steps/`（已壓縮至寬 720px），Logo 在 `dist/assets/inheritclub-logo.png`。

## 安宏已確認（2026-11-26）
- 贊助者專屬：頁首保留「本頁為二代學｜鄭安宏贊助訂閱專屬，請勿外流。」
- 短影音先不嵌入
- 改 App Store 國家在關掉 VPN 後做（註冊成功後就不需要 VPN），所以「收尾：關 VPN、取消試用」排在「選做：下載 App」之前

## 步驟排列
準備＋提醒 1 → 01–06 開 VPN → 07–09 註冊 → 10–14 兌換邀請碼（有碼才做）→ 15 關 VPN、16 取消試用＋提醒 2 → 17 改國家入口（三張截圖左右滑動）、18 改成美國＋帳單地址範例 → FAQ → 收尾 CTA

## 截圖
- 安宏確認沒有其他截圖：步驟 16（取消試用）、步驟 18（改美國、填資料、下載 App）用文字說明，不放占位卡
- 步驟 18 的帳單地址是範例：300 Post St, San Francisco, CA 94108，電話 415 555-0123（555-01xx 是美國保留的範例號碼）
- 邀請碼 3LKKLD 已用完，頁面不放安宏的邀請碼，也拿掉邀請朋友頁截圖
- muse-app-start.jpg 與 muse-success-page.jpg 疑似同一張，未使用
- 改國家三張截圖已重新遮蔽，原尺寸版在 `masked/`

## 部署（2026-11-26，安宏授權）
- 平台：Cloudflare Pages，帳戶 Anton Account，專案 `inheritclub-muse`（新專案，沒有動 `inheritclub-guide`）
- 正式網址：https://muse.inheritclub.com/ （對外只用這個）
- 平台預設網址：https://inheritclub-muse.pages.dev/ （僅排錯用）
- DNS：`inheritclub.com` 新增 CNAME `muse` → `inheritclub-muse.pages.dev`（Proxied），沒有改其他紀錄
- 部署方式：`python3 muse-guide/deploy_pages.py`，把 `dist/` 打包成單一 `_worker.js`（Pages 進階模式）上傳到同一專案。只需要 API Token（Account › Cloudflare Pages › Edit）
  - 原因：標準直接上傳要另一組臨時金鑰，在 Claude 雲端環境會被網路代理換掉；第一次用一般方式上傳的版本（6dbd7921）因此缺檔、回 500，已被新版取代
  - 新版 wrangler 4 會把 `pages` 指令轉成 Workers，不要用
  - 在自己電腦也可以改用 Cloudflare 後台「直接上傳」`dist/` 的內容
- 已驗收（2026-11-26）：正式網址 HTTPS 200、免登入、內容與 repo 的 `dist/index.html` 相同、Logo 與步驟圖 200
- 頁面保留 `noindex`（贊助者專屬）
- 支持安宏區塊（FAQ 後）：單筆支持二代學 → /sponsor（持續領取會員網站工具包及特約等福利）；臉書訂閱每月 30 元起 → facebook.com/zheng.a.hong/subscribenow（純支持寫作，發文會收到通知）。右下角固定按鈕改為「支持安宏」，捲到這個區塊

### 之後更新
改 `dist/` 後執行 `python3 muse-guide/deploy_pages.py`，自訂網域沿用。
