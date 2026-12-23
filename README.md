# web-report-publish

用來公開分享各種分析報告的靜態網站。每份報告都是一個獨立的 HTML 檔，資料與圖表都包在檔案裡，不需要後端，瀏覽器打開就能看。

主題不限，目前收錄的是 Path of Exile 系列的市場分析與改版解讀。

## 線上瀏覽

透過 GitHub Pages 發布：<https://kilbc634.github.io/web-report-publish/>

需要先在 repo 的 Settings → Pages 把來源設為 `main` 分支的根目錄，網址才會生效。

## 目錄結構

```
index.html      報告總目錄（首頁）
reports/        每份報告一個 HTML 檔
```

## 目前的報告

| 報告 | 說明 | 資料期間 |
|---|---|---|
| [POE2 碑牌後綴價格掃描](reports/poe2_tablet_suffix_price_report.html) | Path of Exile 2 1.0 Conquerors of Wraeclast 聯盟，8 種碑牌的全部 134 條後綴逐條查交易站最便宜的掛單，找出真正讓碑牌變值錢的後綴，附社群實測的洗出機率 | 2026-12-22，另附 12-23 重新掃描的價格變動 |
| [Path of Exile 2 正式版 1.0.0 更新說明中文詳解](reports/poe2_1_0_patch_notes_report.html) | Path of Exile 2 正式版，官方 patch notes 逐行全譯（含 11 張昇華天賦樹截圖的逐框轉錄），專有名詞採官方繁中譯名並附英文對照，並對既有內容的調整附「差異影響」、對新內容附「潛能探索」 | 2026-12-08（原文發布日），已納入官方至 12-11 的後續更新 |
| [神廟時薪監看報告](reports/poe_temple_watch_report.html) | Path of Exile 3.30 Covens 聯盟，比較六種 Temple of Atzoatl 賺錢做法的時薪，附 Atziri 掉落率列表與價格走勢 | 2026-11-26 至 2026-11-29 |

## 新增報告

1. 把報告的 HTML 檔放進 `reports/`。檔案要能獨立開啟，不要引用本機路徑。
2. 在 `index.html` 的清單最上面複製一個 `<li>` 區塊，改掉連結、標題、說明與日期。
3. 在上面的「目前的報告」表格加一列。
4. 發布前確認檔案裡沒有帳號、金鑰、私人網址等不該公開的內容。

## 注意事項

- 報告是特定時間點的快照，不會自動更新；價格類的內容很快就會過時。
- 報告裡的估算（例如掉落率、時薪）都附有假設與資料來源，請搭配閱讀，不代表實際收益。
- 引用的第三方資料歸原作者所有，來源列在各報告內。
