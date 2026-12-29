# Research Help

[English](README.md) | 繁體中文

協助研究者找出值得研究的問題、驗證前提、界定範圍、撰寫論文及繪製圖表。

## 設計理念

1. **貢獻優先。** 說明讀者能從研究中學到什麼，以及這些認識可能改變哪些決策。
2. **先確認問題，再選解法。** 找出誰遇到問題，以及現有方法能解決到什麼程度。
3. **先驗證，再投入。** 優先檢驗最可能影響研究去留的假設。
4. **保留最小充分範圍。** 採用足以支持主張的最小設計，保留檢驗主張所需的全部證據。
5. **證據可追溯。** 每項重要主張都能追溯到具體的文獻段落、實驗或證明。
6. **研究者決策。** 研究者選擇方向、核准範圍與階段變更，並決定何時停止。

## 整體架構

可以從任一步驟開始。研究紀錄都是選用的。缺少文件時，agent 會先搜尋現有的草稿、程式、實驗結果與決策紀錄，只完成有依據的部分，並列出缺少或互相矛盾的資料。

```mermaid
flowchart TD
    A["find-problem"] --> B["validate-problem plan"]
    B -->|Plan and exploratory stage approved| C["check-scope define · EXPLORATORY"]
    C -->|Scope approved| D["Run validation"]
    D --> E["check-scope complete"]
    E -->|Checks remain within budget| D
    E -->|Complete or stopped| F["validate-problem review"]
    F --> Q{"Enough evidence to recommend?"}
    Q -->|Insufficient information| R["List missing evidence"]
    R -->|Evidence available| F
    Q -->|Yes| G{"Recommendation"}
    G -->|Continue validation| B
    G -->|Reformulate| A
    G -->|Proceed| H{"Researcher approves CONFIRMED?"}
    H -->|Yes| I["check-scope define · CONFIRMED"]
    H -->|Pending or declined| J["Keep current stage"]
    I -->|Scope approved| K["Research execution"]
    K --> L["check-scope complete"]
    L -->|Continue| K
    L -->|Stop and write| M["write-paper"]
    L -->|Reassess| N["validate-problem reassess"]
    N --> Q
    G -->|Close| O{"Researcher approves closure?"}
    L -->|Close| O
    O -->|Yes| P["Archive"]
    O -->|Pending or declined| J
    D -.-> T["make-fig"]
    K -.-> T
    M -.-> T
```

虛線表示在驗證、實驗或寫作時都可按需呼叫 `make-fig`。若證據不足以提出建議，agent 會列出缺少的資料，暫時保留判斷，待資料補齊後再評估。只有能指出預算內可釐清疑問的具體測試時，才建議 `CONTINUE VALIDATION`。

## 各項功能

### `find-problem`

貢獻檢查（Contribution Test）探討假說成立或失敗各能帶來什麼認識、誰能運用這項發現，以及有沒有更簡單的方法可以回答同一個問題。跨領域移植技術時，先找出支持需求的獨立證據，並檢查技術假設在新情境下是否成立。

### `validate-problem`

依研究問題選用七項檢查，包括量測或論證的有效性、問題是否存在、重要性、現有替代方案、改進空間、可行性及預期貢獻能否成立。分別記錄判準訂定的時間，以及驗證證據是否獨立於形成假說與設計測試時使用的資料。

四種建議為 `PROCEED`（繼續研究）、`CONTINUE VALIDATION`（繼續驗證）、`REFORMULATE`（重新定義問題）與 `CLOSE`（結案）。只有 `validate-problem` 評估階段轉換。單獨核准驗證計畫不會改變研究階段。探索階段的判準、預算與停止條件以核准的驗證計畫為準。`check-scope complete` 回報進度，`validate-problem review` 判定證據。

### `check-scope`

在 `EXPLORATORY` 階段只做驗證前提所需的工作，在 `CONFIRMED` 階段規劃支持論文主張所需的證據。刪除測試（Deletion Test）會檢查省略某項變更後，哪些主張或驗證決策會失去依據。證據充分時，將變更分為 `REQUIRED`（必要）、`SUPPORTING`（輔助）、`BACKLOG`（延後）或 `REJECT`（不採用）。

審查或縮減範圍時，對照最初核准的版本，檢查累積變更與剩餘預算。依事先約定的停止條件，決定何時交回驗證評估，或建議開始寫作、繼續研究、重新評估或結案。

### `write-paper`

擬定大綱或大幅修改時，`write-paper` 會檢視相近論文的敘事方式。局部起草與潤稿會略過這一步。檢查文稿時，若有已核准的研究合約，會逐項對照主張是否符合範圍。每次操作都會另附來源與原文位置，標示僅依據摘要的主張。若需要全文，會列出待確認項目，並請研究者提供 PDF 或相關段落。

`write-paper` 審查時會檢查結果能否比較、各章節的說法是否一致，以及本研究相對於前人工作的貢獻。例如，若圖表只量測推論延遲，摘要卻把數字當成端到端延遲，agent 會指出兩者的差異。修改與潤稿時會保留原意及已確認的修正。涉及科學含義的變更會另列建議，交由研究者核准。

### `make-fig`

使用 Matplotlib 和 SciencePlots 將資料或方程式繪成圖表。預設採用 IEEE 樣式與向量 PDF，樣式、檔案格式和欄寬可分別指定。點陣圖優先使用指定解析度，其次採用樣式設定。兩者都未指定時，線圖使用 600 dpi，其他圖片使用 300 dpi。遇到重複量測時，可保留個別觀測值，或指定統計量與誤差棒的定義。agent 會檢查繪圖結果，並在圖檔旁保存可重現該圖的 Python 程式。

## 使用方式與範例

在 agent 載入對應的 skill 資料夾。若支援斜線指令，可直接參考下表。也可以請 agent 先讀取連結中的 `SKILL.md`，再指定操作與研究背景。

| Skill | 用途與操作 | 範例 |
| --- | --- | --- |
| [find-problem](skills/find-problem/SKILL.md) | 探索研究問題 · `explore`, `formulate`, `critique`, `compare` | `/find-problem explore 固定的聚合排程在什麼情況下會失效？` |
| [validate-problem](skills/validate-problem/SKILL.md) | 驗證研究前提 · `plan`, `review`, `reassess` | `/validate-problem plan 以固定排程為基準，設計兩週內能完成的驗證。` |
| [check-scope](skills/check-scope/SKILL.md) | 界定研究範圍 · `define`, `review`, `reduce`, `complete` | `/check-scope reduce 閱讀草稿，找出可以省略的實驗。` |
| [write-paper](skills/write-paper/SKILL.md) | 依領域與證據撰寫論文 · `outline`, `draft`, `review`, `revise`, `polish` | `/write-paper outline 比較資安與理論論文如何引入相近的研究結果，再為這篇論文擬定大綱。` |
| [make-fig](skills/make-fig/SKILL.md) | 使用 SciencePlots 繪圖，預設為 IEEE 樣式與向量 PDF | `/make-fig 讀取 results.csv，以 clients 為橫軸、latency_ms 為縱軸，輸出 figures/latency.pdf` |

## Repo 結構

```text
research-help/
    LICENSE
    README.md
    README.zh-TW.md
    check_consistency.py
    skills/
        find-problem/SKILL.md
        validate-problem/SKILL.md
        check-scope/SKILL.md
        write-paper/
            SKILL.md
            references/
                research-types.md
                narrative.md
                scientific-writing.md
        make-fig/SKILL.md
```

修改共用段落後，請在專案根目錄執行 `python3 check_consistency.py`。

## 研究專案的檔案結構

需要保存時，請 agent 將研究紀錄寫入目前專案。圖表路徑和檔名可自行指定。

多個問題可在同一份問題紀錄和同一份驗證紀錄中各自分節。編號在整個專案內唯一。跨階段沿用問題（`Q1`）、假說（`H1`）、主張（`C1`）、證據（`E1`）與來源（`S1`）的編號。沒有編號的舊紀錄仍可使用。驗證結案後，研究方向是否歸檔仍由研究者另行決定。

若要在後續對話沿用紀錄，可請 agent 將論述架構與研究者決策存入 `research/OUTLINE.md`，將各項主張的證據與待補資料存入 `research/SOURCES.md`。agent 會依目前的來源核對舊紀錄，只寫入你指定的檔案。

```text
research-project/
    research/
        PROBLEM.md
        VALIDATION.md
        OUTLINE.md
        SOURCES.md
    RESEARCH_SCOPE.md
    figures/
        latency.py
        latency.pdf
```

## 研究者與 AI 的分工

agent 可整理證據、提出測試方案、指出缺漏並協助修改文稿。研究者負責決策與實驗執行，可自行選用 AI 工具。論文審稿、回覆審稿意見與投稿規範檢查由研究者親自處理。
