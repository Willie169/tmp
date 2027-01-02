import re
import pdfplumber
import pandas as pd
import numpy as np

PDF_FILE = "115-1_電子學一_成績公布表_1231.pdf"

# 學號格式：英文字母開頭，共 9 碼，例如 B12504014、B13B02058
sid_re = re.compile(r"^[A-Z][0-9A-Z]{8}$")

rows = []

with pdfplumber.open(PDF_FILE) as pdf:
    for page_no, page in enumerate(pdf.pages, start=1):
        tables = page.extract_tables()

        for table in tables:
            for row in table:
                if not row:
                    continue

                cells = [
                    (c or "").strip().replace("\n", "").replace(" ", "")
                    for c in row
                ]

                # 找到學號所在欄位
                idx = None
                for j, c in enumerate(cells):
                    if sid_re.match(c):
                        idx = j
                        break

                if idx is None:
                    continue

                sid = cells[idx]

                # 學號後面應有 6 個成績欄位
                vals = cells[idx + 1: idx + 7]
                vals += [""] * (6 - len(vals))

                def to_num(x):
                    if x == "" or x in ("-", "—", "N/A"):
                        return 0.0
                    return float(x)

                scores = [to_num(v) for v in vals[:6]]

                rows.append(
                    [sid] + scores + [page_no]
                )

cols = [
    "學號",
    "Quiz 1", "Quiz 2", "Midterm",
    "Quiz 3", "Quiz 4", "Final",
    "頁碼"
]

df = pd.DataFrame(rows, columns=cols)

score_cols = ["Quiz 1", "Quiz 2", "Midterm", "Quiz 3", "Quiz 4", "Final"]
df[score_cols] = df[score_cols].apply(pd.to_numeric, errors="coerce").fillna(0)

# 加權總分
df["加權總分"] = (
    0.075 * (
        df["Quiz 1"] + df["Quiz 2"] + df["Quiz 3"] + df["Quiz 4"]
    )
    + 0.35 * (
        df["Midterm"] + df["Final"]
    )
)

# 檢查重複學號
dup = df[df.duplicated("學號", keep=False)]
if not dup.empty:
    print("警告：以下學號重複出現，請確認是否要合併或刪除：")
    print(dup[["學號", "頁碼"]].to_string(index=False))

# 每位學生 PR：排名百分位
df["PR"] = df["加權總分"].rank(pct=True, method="average") * 100

# 總體統計
print("人數 =", len(df))
print("加權平均 =", round(df["加權總分"].mean(), 4))
print("樣本標準差 =", round(df["加權總分"].std(ddof=1), 4))
print("母體標準差 =", round(df["加權總分"].std(ddof=0), 4))

# 每個 PR = 1~99 對應的成績
# np.percentile 預設 linear，等同 Excel PERCENTILE.INC
pr_table = pd.DataFrame({
    "PR": range(1, 100),
    "對應成績": [
        np.percentile(df["加權總分"], p)
        for p in range(1, 100)
    ]
})

# 輸出
df.to_csv("weighted_scores.csv", index=False, encoding="utf-8-sig")
pr_table.to_csv("pr_scores.csv", index=False, encoding="utf-8-sig")

print("\nPR 1~99 對應成績：")
print(pr_table.round(2).to_string(index=False))

print("\n已輸出：weighted_scores.csv、pr_scores.csv")
