---
course: 電磁學（一）（中興大學物理系）
episode: 47
lecture: 電磁學（一）16-2 電四極
date: 2021-01-08（YouTube 上傳日）
video: https://youtu.be/VyH4ts480ss
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4.1（pp. 153–154）、Problem 3.52（p. 165，電四極張量 $Q_{ij}$ 與電八極）（PDF pp. 172–173, 184）
---

# 第 47 集 · 電磁學（一）16-2：多極展開量綱修正、電四極張量 $Q_{ij}$ 嚴格推導（Griffiths Prob. 3.52）、高階張量與並向量基底 [▶ 影片](https://youtu.be/VyH4ts480ss)

← 上一集：[046（靜電勢的多極展開及電偶極）](046-multipole-expansion-dipole.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[048（多極展開之整理和例題）](048-multipole-expansion-summary-examples.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 47 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（41:03，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §3.4.1、Problem 3.52（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂修正】` 承接前集板書細節的即時更正
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「電單極／電偶極／電四極／電八極」→ 電單級／電偶級／電污級／電四級／電視機／電次級／電八級、「領先項」→ 領弦像、「$1/r, 1/r^2, 1/r^3$」→ 二分之一、二平方分之一、二三次方分之一、「量綱」→ 量剛、「啞指標（啞巴）」→ 雅巴、「場點／源點」→ 長點／圓點、「常向量」→ 長向量／長項量、「Kronecker $\delta_{ij}$」→ Chronic Delta、「$\vec{e}_r$」→ ER／1r、「$\vec{e}_1\vec{e}_1, \vec{e}_1\vec{e}_2, \vec{e}_3\vec{e}_3$」→ 1111、1112、1313、「$Q_{ij}$」→ WIJ、「一階張量」→ 一階樁量、「並向量（dyad）」→ 並向量。

> 這一集完整推導靜電勢多極展開的第三項——**電四極項（electric quadrupole）**（正好對應課本 **Problem 3.52**）：開篇先回應學生指正，以量綱分析補回第 46 集電四極漏寫的 $r'^2$ 與電八極漏寫的 $r'^3$，並補上啞變數加撇說明與電偶極的分量寫法；接著針對 $V_{\text{quad}}$ 展開詳盡代數推導，特別示範「**求和號平方必須把第二個啞指標改名（此 $i$ 非彼 $i$）**」與「**不拆 $r'^2$，改用白痴等式 $1 = \vec{e}_r\cdot\vec{e}_r$ 與 Kronecker $\delta_{ij}$ 對齊成雙重求和**」兩大絕招，乾淨導出電四極二階張量 $Q_{ij}$ 與矩陣乘積式 $V_{\text{quad}} = \frac{1}{4\pi\epsilon_0 r^3}\sum_{i,j}\left(\vec{e}_r\right)_i Q_{ij}\left(\vec{e}_r\right)_j$；最後統整 $D$ 維空間 $N$ 階張量（$D^N$ 個分量）、簡述三階張量電八極，並介紹以**並向量（dyad）** $\vec{e}_i\vec{e}_j$ 構成二階張量 $\overleftrightarrow{Q} = \sum_{i,j} Q_{ij}\vec{e}_i\vec{e}_j$ 的九個基底。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 承接第 46 集：量綱修正（補回 $r'^2, r'^3$）與多極展開物理圖像](#1-承接第-46-集量綱修正補回-r2-r3與多極展開物理圖像)
- [2. 電四極張量 $Q_{ij}$ 與 $V_{\text{quad}}\left(\vec{r}\right)$ 的完整推導（Griffiths Prob. 3.52）](#2-電四極張量-q_ij-與-v_textquadleftrright-的完整推導griffiths-prob-352)
  - [2.1 求和號平方的關鍵功夫：「此 $i$ 非彼 $i$」](#21-求和號平方的關鍵功夫此-i-非彼-i)
  - [2.2 白痴等式 $1 = \vec{e}_r\cdot\vec{e}_r$ 與 Kronecker $\delta_{ij}$ 對齊雙重求和](#22-白痴等式-1--vece_rcdotvece_r-與-kronecker-delta_ij-對齊雙重求和)
  - [2.3 抽出電四極二階張量 $Q_{ij}$ 與矩陣乘積形式](#23-抽出電四極二階張量-q_ij-與矩陣乘積形式)
- [3. 高階張量概念（$D^N$ 分量）、電八極提示與並向量基底 $\vec{e}_i\vec{e}_j$](#3-高階張量概念dn-分量電八極提示與並向量基底-vece_ivece_j)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 補回第 46 集漏寫的 $r'^2, r'^3$（量綱檢驗）；重溫多極展開目的與電偶極分量寫法 | [▶ 00:00](https://youtu.be/VyH4ts480ss?t=0) | §3.4.1–3.4.2（pp. 153–155） |
| 電四極積分改寫、求和號平方「此 $i$ 非彼 $i$」與 $1 = \vec{e}_r\cdot\vec{e}_r$、$\delta_{ij}$ 技巧 | [▶ 10:55](https://youtu.be/VyH4ts480ss?t=655) | Problem 3.52(a)（p. 165） |
| 定義二階張量 $Q_{ij}$、$V_{\text{quad}}$ 矩陣形式與 $D$ 維 $N$ 階張量（$D^N$ 分量） | [▶ 24:23](https://youtu.be/VyH4ts480ss?t=1463) | Problem 3.52(a)（p. 165） |
| 簡述電八極（三階張量，27 分量）與二階張量之並向量基底 $\overleftrightarrow{Q} = \sum_{i,j} Q_{ij}\vec{e}_i\vec{e}_j$ | [▶ 32:11](https://youtu.be/VyH4ts480ss?t=1931) | Problem 3.52(d)（p. 165） |

---

## 1. 承接第 46 集：量綱修正（補回 $r'^2, r'^3$）與多極展開物理圖像

[▶ 00:00](https://youtu.be/VyH4ts480ss?t=0)

- `【課堂修正】`（[▶ 00:00](https://youtu.be/VyH4ts480ss?t=0)）：學生指出第 46 集整理多極展開式時，電四極積分漏了 $r'^2$、電八極積分漏了 $r'^3$。
  - **量綱檢驗**：靜電勢 $V\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\iiint_\Omega \dfrac{\rho\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|} d^3r'$ 中，除電荷量與 $4\pi\epsilon_0$ 外，整體長度量綱必為**分母長度一次方（$L^{-1}$）**：
    - 電單極項（$\propto r^{-1}$）：分子 $r'^0$；
    - 電偶極項（$\propto r^{-2}$）：分子須有 $r'^1$；
    - 電四極項（$\propto r^{-3}$）：分子須有 **$r'^2$**；
    - 電八極項（$\propto r^{-4}$）：分子須有 **$r'^3$**。
- **啞積分變數與加撇約定**（[▶ 04:38](https://youtu.be/VyH4ts480ss?t=278)）：被積分積掉的變數與被求和求掉的指標都是「啞巴」，改名不影響結果；但為清楚區分源點 $\vec{r}'$ 與場點 $\vec{r}$，講者順應學生建議一律補上撇號 $\vec{r}'$。
- **多極展開的完整意義**（[▶ 01:36](https://youtu.be/VyH4ts480ss?t=96)）：
  對局限於有限區域 $\Omega$ 的任意電荷分布 $\rho\left(\vec{r}'\right)$，將 $\frac{1}{\left|\vec{r}-\vec{r}'\right|}$ 以小參數 $r'/r$ 做泰勒展開（保留無窮多項仍嚴格相等），並依 $1/r, 1/r^2, 1/r^3, 1/r^4, \dots$ 由低階往高階排列：
  $$
  V\left(\vec{r}\right) = V_{\text{mono}}\left(\vec{r}\right) + V_{\text{dipole}}\left(\vec{r}\right) + V_{\text{quad}}\left(\vec{r}\right) + V_{\text{oct}}\left(\vec{r}\right) + \cdots
  $$
  每一階積分分別抽取出這團電荷所蘊含的「位於原點的理想電單極 $Q$、理想電偶極 $\vec{p}$、理想電四極 $\overleftrightarrow{Q}$、理想電八極……」成分！
- **電偶極項的直角座標分量寫法**（[▶ 09:19](https://youtu.be/VyH4ts480ss?t=559)）：
  第 46 集已得 $V_{\text{dipole}}\left(\vec{r}\right) = \dfrac{\vec{p}\cdot\vec{e}_r}{4\pi\epsilon_0 r^2}$，用直角座標分量（$i = 1, 2, 3$ 對應 $x, y, z$）可改寫為：
  $$
  V_{\text{dipole}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 r^2}\sum_{i=1}^{3} p_i \left(\vec{e}_r\right)_i
  $$
  這正好為接下來的電四極推導鋪路！

---

## 2. 電四極張量 $Q_{ij}$ 與 $V_{\text{quad}}\left(\vec{r}\right)$ 的完整推導（Griffiths Prob. 3.52）

[▶ 10:55](https://youtu.be/VyH4ts480ss?t=655)

多極展開的第三項（$\propto 1/r^3$）為：
$$
V_{\text{quad}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 r^3}\iiint_\Omega r'^2\,P_2\left(\cos\alpha\right)\rho\left(\vec{r}'\right) d^3r' = \frac{1}{4\pi\epsilon_0 r^3}\iiint_\Omega \frac{1}{2}\left(3\cos^2\alpha - 1\right) r'^2\rho\left(\vec{r}'\right) d^3r'
$$
先將 $\dfrac{1}{4\pi\epsilon_0 r^3}$ 暫放一旁，專注拆解積分部分。利用 $\cos\alpha = \vec{e}_{r'}\cdot\vec{e}_r$ 並將 $r'^2$ 乘入括號（注意到 $r'\vec{e}_{r'} = \vec{r}'$）：
$$
\iiint_\Omega \frac{1}{2}\left[3\left(\vec{r}'\cdot\vec{e}_r\right)^2 - r'^2\right]\rho\left(\vec{r}'\right) d^3r'
$$
以直角座標分量展開內積 $\vec{r}'\cdot\vec{e}_r = \sum_{i=1}^{3} r'_i \left(\vec{e}_r\right)_i$，得到：
$$
\iiint_\Omega \frac{1}{2}\left[3\left(\sum_{i=1}^{3} r'_i\left(\vec{e}_r\right)_i\right)^2 - r'^2\right]\rho\left(\vec{r}'\right) d^3r'
$$

### 2.1 求和號平方的關鍵功夫：「此 $i$ 非彼 $i$」

[▶ 15:04](https://youtu.be/VyH4ts480ss?t=904)

- **絕對不可犯的荒唐錯誤**：將 $\left(\sum_{i=1}^{3} A_i\right)^2$ 誤寫成 $\sum_{i=1}^{3} A_i^2$（丟失所有 6 個交叉項！）。
- **正確代數處理**：
  $\left(\sum_{i=1}^{3} A_i\right)^2 = \left(\sum_{i=1}^{3} A_i\right)\left(\sum_{i=1}^{3} A_i\right)$ 中，兩個求和號各自獨立遍歷 $1, 2, 3$——**此 $i$ 非彼 $i$**！既然求和指標是啞巴，把第二個改名為 $j$：
  $$
  \left(\sum_{i=1}^{3} A_i\right)^2 = \left(\sum_{i=1}^{3} A_i\right)\left(\sum_{j=1}^{3} A_j\right) = \sum_{i=1}^{3}\sum_{j=1}^{3} A_i A_j
  $$
  （展開恰有 3 個平方項＋6 個交叉項，合併即 $A_1^2+A_2^2+A_3^2+2A_1A_2+2A_1A_3+2A_2A_3$。）
- 套回第一項：
  $$
  3\left(\sum_{i=1}^{3} r'_i\left(\vec{e}_r\right)_i\right)^2 = 3\sum_{i=1}^{3}\sum_{j=1}^{3} r'_i r'_j \left(\vec{e}_r\right)_i \left(\vec{e}_r\right)_j
  $$

### 2.2 白痴等式 $1 = \vec{e}_r\cdot\vec{e}_r$ 與 Kronecker $\delta_{ij}$ 對齊雙重求和

[▶ 20:46](https://youtu.be/VyH4ts480ss?t=1246)

第一項已是對 $i, j$ 的雙重求和，而第二項 $-r'^2$ 還沒有對 $i, j$ 求和。**經驗鐵則：切勿去拆動 $r'^2$ 本身**，而是用以下三步巧變：
1. **白痴等式**：$r'^2 = 1 \cdot r'^2 = \left(\vec{e}_r\cdot\vec{e}_r\right) r'^2$（因 $\vec{e}_r$ 是單位向量，$\left|\vec{e}_r\right|^2 = 1$）。
2. **展開 $\vec{e}_r\cdot\vec{e}_r$**：
   $$
   r'^2 = \left[\sum_{i=1}^{3} \left(\vec{e}_r\right)_i^2\right] r'^2
   $$
3. **刻意引入 Kronecker $\delta_{ij}$**（$i = j$ 為 $1$，$i \neq j$ 為 $0$），補出第二個對 $j$ 的求和：
   $$
   r'^2 = \sum_{i=1}^{3}\sum_{j=1}^{3} \left(\vec{e}_r\right)_i \left(\vec{e}_r\right)_j\, r'^2 \delta_{ij}
   $$

### 2.3 抽出電四極二階張量 $Q_{ij}$ 與矩陣乘積形式

[▶ 23:20](https://youtu.be/VyH4ts480ss?t=1400)

將兩項合併並運用兩點性質：（1）積分變數是源點 $\vec{r}'$，故場點單位向量 $\left(\vec{e}_r\right)_i, \left(\vec{e}_r\right)_j$ 是常數可提出積分外；（2）求和為有限項（$3\times 3 = 9$ 項）、積分區 $\Omega$ 有限，故求和與積分順序可安心交換：
$$
\iiint_\Omega \frac{1}{2}\left[3\left(\vec{r}'\cdot\vec{e}_r\right)^2 - r'^2\right]\rho\left(\vec{r}'\right) d^3r' = \sum_{i=1}^{3}\sum_{j=1}^{3} \left(\vec{e}_r\right)_i \underbrace{\left[\frac{1}{2}\iiint_\Omega \left(3 r'_i r'_j - r'^2 \delta_{ij}\right)\rho\left(\vec{r}'\right) d^3r'\right]}_{\equiv\,Q_{ij}} \left(\vec{e}_r\right)_j
$$
定義**電四極張量（electric quadrupole tensor）**在直角座標中的第 $\left(i, j\right)$ 分量（Griffiths Problem 3.52(a), p. 165）：
$$
Q_{ij} \equiv \frac{1}{2}\iiint_\Omega \left(3 r'_i r'_j - r'^2 \delta_{ij}\right)\rho\left(\vec{r}'\right) d^3r', \qquad i, j \in \left\{1, 2, 3\right\}
$$
代回即得**電四極靜電勢通式**：
$$
V_{\text{quad}}\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0 r^3}\sum_{i=1}^{3}\sum_{j=1}^{3} \left(\vec{e}_r\right)_i Q_{ij} \left(\vec{e}_r\right)_j
$$
- **視覺優勢**（[▶ 28:33](https://youtu.be/VyH4ts480ss?t=1713)）：刻意把 $Q_{ij}$ 夾在 $\left(\vec{e}_r\right)_i$ 與 $\left(\vec{e}_r\right)_j$ 中間，一眼就能看出它等價於矩陣乘積
  $$
  \left(\text{1}\times\text{3 列矩陣 } \vec{e}_r^{\,T}\right)\left(\text{3}\times\text{3 方陣 } Q\right)\left(\text{3}\times\text{1 行矩陣 } \vec{e}_r\right) = \text{純量}
  $$

---

## 3. 高階張量概念（$D^N$ 分量）、電八極提示與並向量基底 $\vec{e}_i\vec{e}_j$

[▶ 26:01](https://youtu.be/VyH4ts480ss?t=1561)、[▶ 32:11](https://youtu.be/VyH4ts480ss?t=1931)

- **本課程首次遇見二階張量（rank-2 tensor）**：
  - $Q_{ij}$ 有 2 個指標，在三維空間中共有 $3^2 = 9$ 個分量，具**雙重方向性**（可排成 $3\times 3$ 方陣，$i$ 為列指標、$j$ 為行指標）。
  - **推廣至 $D$ 維空間中的 $N$ 階張量**：具有 $N$ 個指標，每個指標取 $1, \dots, D$，共有 **$D^N$ 個分量**（例如狹義相對論四維時空中 $D = 4$，廣義相對論會用到四階張量）：

| 階數 $N$ | 名稱 | 方向性 | 三維（$D=3$）分量數 | 多極對應 | 講者記號 |
|---|---|---|---|---|---|
| $0$ | 純量（scalar） | 0 重（無方向） | $3^0 = 1$ | 電單極 $Q$ | 無箭頭 |
| $1$ | 向量（vector） | 1 重方向性 | $3^1 = 3$ | 電偶極 $\vec{p}$ | 單箭頭 $\vec{p}$ |
| $2$ | 二階張量 | 2 重方向性 | $3^2 = 9$ | 電四極 $\overleftrightarrow{Q}$ | 雙箭頭 $\overleftrightarrow{Q}$ |
| $3$ | 三階張量 | 3 重方向性 | $3^3 = 27$ | 電八極 | 三箭頭（講者自創示意） |
| $4$ | 四階張量 | 4 重方向性 | $3^4 = 81$ | 電十六極 | 四箭頭（類推） |

- **電八極（electric octupole）簡述（細節留作習題，Griffiths Prob. 3.52(d)）**（[▶ 32:11](https://youtu.be/VyH4ts480ss?t=1931)）：
  在 $r'^3 P_3\left(\cos\alpha\right) = \dfrac{1}{2}\left[5\left(\vec{r}'\cdot\vec{e}_r\right)^3 - 3 r'^2\left(\vec{r}'\cdot\vec{e}_r\right)\right]$ 中：
  - 第一項 $\left(\sum_i r'_i \left(\vec{e}_r\right)_i\right)^3$ 改名啞指標得三重求和 $\sum_{i,j,\ell}$；
  - 第二項同樣不動 $r'^2$，以 $r'^2 = r'^2\left(\vec{e}_r\cdot\vec{e}_r\right)$ 配 Kronecker $\delta$ 湊成三重求和 $\implies$ 得到帶三個指標（$3^3 = 27$ 分量）的三階電八極張量！本課程僅詳推至電四極。

- **二階張量本體與九個並向量（dyad）基底**（[▶ 36:52](https://youtu.be/VyH4ts480ss?t=2212)）：
  - 類比一階張量（向量）的基底展開：$\vec{A} = \sum_{i=1}^{3} A_i\vec{e}_i = A_1\vec{e}_1 + A_2\vec{e}_2 + A_3\vec{e}_3$。
  - 二階張量 $\overleftrightarrow{Q}$ 與其九個分量 $Q_{ij}$ 的關係為：
    $$
    \overleftrightarrow{Q} = \sum_{i=1}^{3}\sum_{j=1}^{3} Q_{ij}\,\vec{e}_i\vec{e}_j = Q_{11}\vec{e}_1\vec{e}_1 + Q_{12}\vec{e}_1\vec{e}_2 + \cdots + Q_{33}\vec{e}_3\vec{e}_3
    $$
    其中兩個單位向量並排 $\vec{e}_i\vec{e}_j$ 中間**既沒有點積（$\cdot$）也沒有叉積（$\times$）**，稱為**並向量（dyad）**，九個並向量 $\left\{\vec{e}_1\vec{e}_1, \vec{e}_1\vec{e}_2, \dots, \vec{e}_3\vec{e}_3\right\}$ 正構成三維二階張量空間的九個基底！

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 求和號平方技巧 | $\left(\sum_i A_i\right)^2 = \sum_{i,j} A_i A_j$ | 此 $i$ 非彼 $i$，切勿漏掉交叉項 |
| 補齊雙重求和技巧 | $r'^2 = \left(\vec{e}_r\cdot\vec{e}_r\right)r'^2 = \sum_{i,j}\left(\vec{e}_r\right)_i\left(\vec{e}_r\right)_j r'^2\delta_{ij}$ | 不動 $r'^2$ 本身 |
| 電四極張量分量（Prob. 3.52） | $Q_{ij} = \dfrac{1}{2}\iiint_\Omega \left(3 r'_i r'_j - r'^2\delta_{ij}\right)\rho\left(\vec{r}'\right) d^3r'$ | 對稱無跡二階張量（$3\times 3$ 方陣） |
| 電四極靜電勢 | $V_{\text{quad}}\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0 r^3}\sum_{i,j=1}^{3}\left(\vec{e}_r\right)_i Q_{ij}\left(\vec{e}_r\right)_j$ | 視覺上即 $\vec{e}_r^{\,T} Q \vec{e}_r$ |
| 二階張量並向量展開 | $\overleftrightarrow{Q} = \sum_{i,j=1}^{3} Q_{ij}\,\vec{e}_i\vec{e}_j$ | $\vec{e}_i\vec{e}_j$ 為並向量（無點無叉） |
| $D$ 維 $N$ 階張量分量數 | $D^N$（$N=0$ 純量、$N=1$ 向量、$N=2$ 二階、$N=3$ 三階…） | $D=3$ 時電四極 9 分量、電八極 27 分量 |

---

## 5. 與後續集數的連結

- **多極展開之整理與例題（第 48 集）**：下節開頭講者將完整總整理 $V = V_{\text{mono}} + V_{\text{dipole}} + V_{\text{quad}} + \cdots$ 各項的座標原點相依性（最低階非零多極矩與原點無關），並實際計算多極展開例題。
- **虛像法（第 49 集）**：電磁學（一）最終壓軸！
