# Muse 教學網站（圖文版）

依 Drive「交接手冊_Muse教學網站圖文版.md」製作。靜態輸出在 `dist/`，入口 `dist/index.html`，步驟圖在 `dist/assets/steps/`（已壓縮至寬 720px），Logo 在 `dist/assets/inheritclub-logo.png`。

## 安宏已確認（2026-11-26）
- 贊助者專屬：頁首保留「本頁為二代學｜鄭安宏贊助訂閱專屬，請勿外流。」
- 短影音先不嵌入
- 改 App Store 國家在關掉 VPN 後做（註冊成功後就不需要 VPN），所以「收尾：關 VPN、取消試用」排在「選做：下載 App」之前

## 步驟排列
準備＋提醒 1 → 01–06 開 VPN → 07–09 註冊 → 10–14 兌換邀請碼 → 15 關 VPN、16 取消試用＋提醒 2 → 17-1～17-4 選做 App → FAQ → 收尾 CTA

## 截圖待補（頁面上是占位卡，沒有用其他圖頂替）
- 步驟 16：訂閱項目 › Brave VPN › 取消
- 步驟 17-4：更改國家或地區 › 美國 › 同意條款 › 填資料
- 步驟 17-4：App Store 搜尋到 Muse、App 開啟畫面
- 邀請碼 3LKKLD 已用完，頁面不放安宏的邀請碼，也拿掉邀請朋友頁截圖；兌換步驟改成「有朋友給的邀請碼才做」
- muse-app-start.jpg 與 muse-success-page.jpg 疑似同一張，未使用

## 部署
尚未發布。照底版交接的 Cloudflare Pages SOP，用新的專案，不覆蓋 guide.inheritclub.com；等安宏授權與子網域決定。`dist` 內加了 `noindex`，正式公開時再決定是否拿掉。
