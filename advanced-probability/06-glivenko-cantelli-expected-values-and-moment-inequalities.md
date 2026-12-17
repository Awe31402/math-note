---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 6
lecture: Lec06
date: 待補
video: https://youtu.be/XLM-K3vNnsA
notes: '講義 `4.pdf`（Section 20）`20-64` ～ `20-71`；`5.pdf`（Section 21: Expected Values）`21-1` ～ `21-35`；`6.pdf`（Section 22）開場預告'
---

# 第 6 集 · Lec06：Glivenko-Cantelli 定理、期望值積分、動差不等式與常見重尾分布 [▶ 影片](https://youtu.be/XLM-K3vNnsA)

← 上一集：[05](05-sigma-fields-distributions-and-convergence-in-probability.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-etemadi-slln-maximal-inequalities-and-convergence-in-distribution.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 6 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:01:21，whisper large-v3-turbo）＋ 講義 `4.pdf` `20-64`–`20-71`、`5.pdf` `21-1`–`21-35`、`6.pdf` 開場預告
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生主動提問與回答
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Glivenko-Cantelli」聽成「Grivenko / Grevenko」，「quantile function」有時正常、將「infimum」聽成「Inferment / Infinement」，「empirical」聽成「imperial」，「Lebesgue」聽成「Lebes / Lebeck's」，「Dirac delta」聽成「direct delta」，「Bienaymé」聽成「B.A.N.M.E.」，「Chebyshev」聽成「Chebyshef / Chevyshev / Trebyshev / Chef-Chef」，「Jensen」聽成「Genseat」，「convex」聽成「COMEVEX / comeback / comebacks」，「Hölder」聽成「Holder」，「Cauchy-Schwarz」聽成「Colchus-Wars / culture swast」，「Lyapunov」聽成「Liapunov / the app of」，「uncorrelated」聽成「uncoated」，「cumulant」聽成「Cumen」，「Taylor」聽成「Tilet / 態勒」，「Cauchy」聽成「Culture / Coachie / Colch / cultry」，「Gosset」聽成「Gold Set」，「Erlangian」聽成「Arangian」，「Snedecor」聽成「Standard / Sneder / Snecler」，「Bilateral exponential」聽成「Videal Exponential」，「Arcsine」聽成「Oxine / Oxide」，「Pareto」聽成「Paretto / Parato」，「Weibull」聽成「Webord / webboard」，「Poisson」聽成「Pourzone / prozone」，「封包流量」聽成「風暴流量」，「outlier」聽成「outliner」，「Etemadi」聽成「etimati」，「Borel-Cantelli」聽成「boreal cantilemma / Barrell Cantilemma」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集先為 Section 20 畫下句點，再一口氣完整講完 **Section 21：Expected Values（期望值與動差）**，並預告下一集 Section 22 的 Etemadi 強大數法則。五大主線：(1) **Glivenko-Cantelli 定理（Theorem 20.6）完整證明**——面對不可數實數軸上的 $\sup_{x\in\mathbb{R}} \left|F_n(x) - F(x)\right|$，透過 **$Y$ 軸 $1/m$ 切割與分位數函數（quantile function）$\phi(u)$** 將問題離散化為 $m$ 個點（含左極限 $x_{m,k}^-$ 處理跳躍點），再以有限交集與強大數法則收尾；緊接著以 **Lebesgue 分布分解定理**總結所有 CDF 皆為「離散＋絕對連續＋奇異」之凸組合；(2) **期望值與動差計算**：$E[X] = E[X^+] - E[X^-]$、可積性，以及極實用的 **CCDF 積分公式**（$E[X] = \int_0^\infty \Pr[X > t]\,dt$ 及其 $\alpha^+$ 截尾推廣）；(3) **五大核心動差不等式與等號成立條件**：Markov、Bienaymé-Chebyshev、Jensen（**支撐線 support line** 簡潔證法）、Hölder（含 Cauchy-Schwarz）與 Lyapunov；(4) **聯合積分、兩兩獨立（pairwise independence）與 MGF 正收斂半徑**：以兩次擲幣反例證明兩兩獨立不等於完全獨立但仍滿足變異數可加性，再以 **Cauchy 與 Student-$t$ 分布**（推導 Gamma 捲積封閉性與 Beta 積分）展示「有限高階動差存在，但 MGF 僅在 $t=0$ 有定義、無法微分取得動差」；(5) **通訊與排序理論常見分布總覽**（Snedecor $F$、雙邊指數、Beta／Arcsine、Pareto 重尾與 Noah Effect、Cauchy 尺度封閉性、指數 $1/2$ 單邊穩定分布、Weibull 與最大次序統計量、Logistic 等），最後預告下集 **Etemadi 兩兩獨立強大數法則**的四大證明武器。

---

## 目錄

- [0. 本集導覽與結構](#0-本集導覽與結構)
- [1. Section 20 收尾：Glivenko-Cantelli 定理與分布分解（`20-64`–`20-71`）](#1-section-20-收尾glivenko-cantelli-定理與分布分解20-6420-71)
  - [1.1 Glivenko-Cantelli 定理證明：以 $Y$ 軸切割與 Quantile Function 離散化（`20-64`–`20-69`）](#11-glivenko-cantelli-定理證明以-y-軸切割與-quantile-function-離散化20-6420-69)
  - [1.2 分布分解定理：離散、絕對連續與奇異 CDF（`20-70`–`20-71`）](#12-分布分解定理離散絕對連續與奇異-cdf20-7020-71)
- [2. 期望值、動差與 CCDF 積分計算（`21-1`–`21-6`）](#2-期望值動差與-ccdf-積分計算21-121-6)
  - [2.1 期望值存在性、可積性與絕對動差單調性（`21-1`–`21-4`）](#21-期望值存在性可積性與絕對動差單調性21-121-4)
  - [2.2 免微分算期望值：CCDF 面積公式與 $\alpha^+$ 截尾定理（`21-5`–`21-6`）](#22-免微分算期望值ccdf-面積公式與-alpha-截尾定理21-521-6)
- [3. 五大動差不等式與等號成立條件（`21-7`–`21-17`）](#3-五大動差不等式與等號成立條件21-721-17)
  - [3.1 Markov 與 Bienaymé-Chebyshev 不等式（`21-8`–`21-9`）](#31-markov-與-bienaym-chebyshev-不等式21-821-9)
  - [3.2 Jensen 不等式與支撐線（Support Line）證法（`21-10`–`21-13`）](#32-jensen-不等式與支撐線support-line證法21-1021-13)
  - [3.3 Hölder、Cauchy-Schwarz 與 Lyapunov 不等式（`21-14`–`21-17`）](#33-hlder-cauchy-schwarz-與-lyapunov-不等式21-1421-17)
- [4. 聯合積分、兩兩獨立與 MGF 的正收斂半徑（`21-18`–`21-29`）](#4-聯合積分兩兩獨立與-mgf-的正收斂半徑21-1821-29)
  - [4.1 共變異數、積的可積性與兩兩獨立反例（`21-18`–`21-21`）](#41-共變異數積的可積性與兩兩獨立反例21-1821-21)
  - [4.2 MGF 的正收斂半徑：Cauchy 與 Student-$t$ 分布深度剖析（`21-22`–`21-29`）](#42-mgf-的正收斂半徑cauchy-與-student-t-分布深度剖析21-2221-29)
- [5. 通訊、重尾流量與排序理論常見分布速覽（`21-30`–`21-35`）](#5-通訊重尾流量與排序理論常見分布速覽21-3021-35)
- [6. 下集預告：Etemadi 兩兩獨立強大數法則的四大武器（Section 22）](#6-下集預告etemadi-兩兩獨立強大數法則的四大武器section-22)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與前後集數的連結](#8-與前後集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 本集導覽與結構

| 主題 | 影片 | 講義 |
|---|---|---|
| Glivenko-Cantelli 定理完整證明：quantile function、$1/m$ 離散化、有限交集收尾 | [▶ 00:00](https://youtu.be/XLM-K3vNnsA?t=0) | `20-64`–`20-69` |
| Lebesgue 分布分解定理：離散、絕對連續、奇異 CDF（含二維奇異範例） | [▶ 24:44](https://youtu.be/XLM-K3vNnsA?t=1484) | `20-70`–`20-71` |
| Section 21 開場：期望值定義、可積性、絕對動差、標準常態動差遞迴 | [▶ 29:49](https://youtu.be/XLM-K3vNnsA?t=1789) | `21-1`–`21-4` |
| CCDF 面積算期望值與 $\alpha^+$ 截尾推廣定理（網路封包流量應用） | [▶ 38:26](https://youtu.be/XLM-K3vNnsA?t=2306) | `21-5`–`21-6` |
| Markov、Bienaymé-Chebyshev、Jensen（Support Line）、Hölder、Cauchy-Schwarz、Lyapunov | [▶ 49:14](https://youtu.be/XLM-K3vNnsA?t=2954) | `21-7`–`21-17` |
| 聯合積分、獨立積可積性、兩兩獨立反例（擲幣 $X, Y, Z$）與變異數可加性 | [▶ 1:10:42](https://youtu.be/XLM-K3vNnsA?t=4242) | `21-18`–`21-21` |
| MGF 正收斂半徑、Cauchy、Student-$t$（Gamma 捲積封閉、Beta 積分、$\chi^2$、Maxwell） | [▶ 1:18:16](https://youtu.be/XLM-K3vNnsA?t=4696) | `21-22`–`21-29` |
| 常見分布總覽：Snedecor $F$、雙邊指數、Beta／Arcsine、Pareto（Noah Effect）、Cauchy、Stable $1/2$、Weibull、Logistic、高斯／指數／Poisson | [▶ 1:43:18](https://youtu.be/XLM-K3vNnsA?t=6198) | `21-30`–`21-35` |
| Section 22 預告：Etemadi 兩兩獨立強大數法則四大證明技巧 | [▶ 1:55:35](https://youtu.be/XLM-K3vNnsA?t=6935) | `22-1`–`22-3`（預告） |

---

## 1. Section 20 收尾：Glivenko-Cantelli 定理與分布分解（`20-64`–`20-71`）

### 1.1 Glivenko-Cantelli 定理證明：以 $Y$ 軸切割與 Quantile Function 離散化（`20-64`–`20-69`）

[▶ 00:00](https://youtu.be/XLM-K3vNnsA?t=0)

承接 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md) §6.2 結尾，設 $X_1, X_2, \dots$ 為 i.i.d.，共同 cdf 為 $F\left(x\right)$，經驗分布函數為 $F_n\left(x\right) = \frac{1}{n}\sum_{k=1}^{n} \mathbf{1}_{\left(-\infty, x\right]}\left(X_k\right)$。要證明 **Glivenko-Cantelli 定理（Theorem 20.6）**：

$$
D_n \equiv \sup_{x \in \mathbb{R}} \left|F_n\left(x\right) - F\left(x\right)\right| \xrightarrow{n \to \infty} 0 \qquad \text{with probability } 1.
$$

#### 證明的核心精神（為何不平庸？）[▶ 02:07](https://youtu.be/XLM-K3vNnsA?t=127)

- 雖然由強大數法則，對每個**固定** $x \in \mathbb{R}$ 都有 $F_n(x) \to F(x)$ w.p. 1，但 $\sup$ 取在**不可數**集合 $\mathbb{R}$ 上，不能直接從逐點收斂推出均勻收斂（`20-69` 反例：$f_n(x) = \mathbf{1}_{[n, \infty)}(x)$ 逐點 $\to 0$，但 $\sup_{x\in\mathbb{R}} f_n(x) \equiv 1$）。
- **破解策略（標準離散化套路）**：固定任意正整數 $m$，在 **$Y$ 軸（機率值 $[0, 1]$）以步長 $1/m$ 切割**，挑出**有限個關鍵點** $x_{m,1}, \dots, x_{m,m}$；證明
  $$
  0 \le D_n \le D_{m,n} + \frac{1}{m},
  $$
  其中 $D_{m,n}$ 是有限個點（與其左極限）上的最大誤差，故 $D_{m,n} \to 0$ w.p. 1，進而對**每一個** $m \ge 1$ 皆有 $\Pr\left[0 \le \limsup_{n\to\infty} D_n \le 1/m\right] = 1$，取 $m \to \infty$ 即證得 $\Pr\left[\lim_{n\to\infty} D_n = 0\right] = 1$！

#### 完整推導步驟（`20-64`–`20-68`）

1. **逐點與左極限的強大數法則（`20-64`）**[▶ 07:11](https://youtu.be/XLM-K3vNnsA?t=431)：
   因為一般 cdf 僅保證**右連續**、可能有跳躍點（jump），除右端點值 $F(x)$ 外，還必須定義左極限 $F(x^-) \equiv \lim_{\delta \downarrow 0} F(x - \delta) = \Pr[X < x]$ 與 $F_n(x^-) = \frac{1}{n}\sum_{k=1}^{n} \mathbf{1}_{(-\infty, x)}(X_k)$。
   對每個固定 $x \in \mathbb{R}$，由強大數法則，以下兩個事件機率皆為 $1$：
   $$
   A_x \equiv \left[\lim_{n \to \infty} F_n\left(x\right) = F\left(x\right)\right], \qquad
   B_x \equiv \left[\lim_{n \to \infty} F_n\left(x^-\right) = F\left(x^-\right)\right], \qquad
   \Pr\left[A_x\right] = \Pr\left[B_x\right] = 1.
   $$
2. **分位數函數（Quantile Function，`20-65`）**[▶ 09:46](https://youtu.be/XLM-K3vNnsA?t=586)：
   因 cdf 有跳躍或水平段、反函數未必存在，定義標準廣義反函數——**分位數函數**：
   $$
   \phi\left(u\right) \equiv \inf\left\{x \in \mathbb{R} : u \le F\left(x\right)\right\}, \qquad 0 \le u \le 1
   $$
   （約定空集合的 $\inf$ 為 $+\infty$，如高斯分布對 $u = 1$）。由 $F$ 的右連續性，$\left\{x \in \mathbb{R} : u \le F(x)\right\} = \left[\phi(u), \infty\right)$，恆有夾擠關係：
   $$
   F\left(\phi\left(u\right)^-\right) \le u \le F\left(\phi\left(u\right)\right).
   $$
3. **以 $1/m$ 切點夾擠任意 $x \in \mathbb{R}$（`20-65`–`20-66`）**[▶ 11:48](https://youtu.be/XLM-K3vNnsA?t=708)：
   令 $x_{m,k} \equiv \phi\left(\frac{k}{m}\right)$（$1 \le k \le m$），並令 $x_{m,0} \equiv -\infty$。由上式：
   $$
   F\left(x_{m,k}^-\right) \le \frac{k}{m} \le F\left(x_{m,k}\right) \qquad \text{與} \qquad F\left(x_{m,k-1}^-\right) \le \frac{k-1}{m} \le F\left(x_{m,k-1}\right),
   $$
   兩式相減立得相鄰格點間的落差不超過 $1/m$：
   $$
   F\left(x_{m,k}^-\right) - F\left(x_{m,k-1}\right) \le \frac{k}{m} - \frac{k-1}{m} = \frac{1}{m}.
   $$
   （即使因大跳躍導致 $x_{m,k-1} = x_{m,k}$，此區間內沒有滿足 $x_{m,k-1} \le x < x_{m,k}$ 的 $x$，不影響論證。）對任何落於區間 $x_{m,k-1} \le x < x_{m,k}$ 的實數 $x$，因 $F$ 非遞減有 $F(x_{m,k-1}) \le F(x) \le F(x_{m,k}^-)$，故：
   $$
   F\left(x_{m,k}^-\right) \le F\left(x_{m,k-1}\right) + \frac{1}{m} \le F\left(x\right) + \frac{1}{m}, \qquad
   F\left(x_{m,k-1}\right) \ge F\left(x_{m,k}^-\right) - \frac{1}{m} \ge F\left(x\right) - \frac{1}{m}.
   $$
4. **控制整體最大誤差 $D_n$（`20-67`）**[▶ 17:58](https://youtu.be/XLM-K3vNnsA?t=1078)：
   定義有限個關鍵點（共 $2m$ 個量）的最大誤差：
   $$
   D_{m,n} \equiv \max_{k = 1, \dots, m} \left\{\left|F_n\left(x_{m,k}\right) - F\left(x_{m,k}\right)\right|,\ \left|F_n\left(x_{m,k}^-\right) - F\left(x_{m,k}^-\right)\right|\right\}.
   $$
   對任意 $x \in \left[x_{m,k-1}, x_{m,k}\right)$，利用 $F_n$ 的非遞減性做雙向夾擠：
   $$
   \begin{aligned}
   F_n\left(x\right) &\le F_n\left(x_{m,k}^-\right) \le F\left(x_{m,k}^-\right) + D_{m,n} \le F\left(x\right) + \frac{1}{m} + D_{m,n}, \\
   F_n\left(x\right) &\ge F_n\left(x_{m,k-1}\right) \ge F\left(x_{m,k-1}\right) - D_{m,n} \ge F\left(x\right) - \frac{1}{m} - D_{m,n}.
   \end{aligned}
   $$
   因此對所有 $x \in \left(-\infty, x_{m,m}\right)$ 皆有 $\left|F_n(x) - F(x)\right| \le D_{m,n} + \frac{1}{m}$。（以下**不是逐字稿內容**，是補齊右尾 $x \ge x_{m,m}$ 的情況：若 $x_{m,m} = \infty$ 則前面已涵蓋整個 $\mathbb{R}$；若 $x_{m,m} < \infty$，因 $F(x_{m,m}) \ge 1$ 故對一切 $x \ge x_{m,m}$ 有 $F(x) = 1$ 且 $1 \ge F_n(x) \ge F_n(x_{m,m}) \ge F(x_{m,m}) - D_{m,n} = 1 - D_{m,n}$，同樣滿足 $\left|F_n(x) - F(x)\right| \le D_{m,n} \le D_{m,n} + \frac{1}{m}$。）對全體 $x \in \mathbb{R}$ 取 $\sup$ 即得：
   $$
   0 \le D_n = \sup_{x \in \mathbb{R}} \left|F_n\left(x\right) - F\left(x\right)\right| \le D_{m,n} + \frac{1}{m}.
   $$
5. **有限交集與收尾（`20-68`）**[▶ 20:34](https://youtu.be/XLM-K3vNnsA?t=1234)：
   【口頭】老師特別修正原投影片將交集誤印成聯集的筆誤：若 $\Pr[A] = \Pr[B] = 1$，則 $\Pr[A \cap B] = \Pr[A] + \Pr[B] - \Pr[A \cup B] = 1 + 1 - 1 = 1$；歸納推廣至有限個事件交集，得：
   $$
   \Pr\left[\bigcap_{k=1}^{m} \left(A_{x_{m,k}} \cap B_{x_{m,k}}\right)\right] = 1.
   $$
   （因只有**有限個**數列，各別 $\to 0$ 保證其 $\max$ 亦 $\to 0$，故 $\Pr\left[\lim_{n\to\infty} D_{m,n} = 0\right] = 1$！）
   由此對每個正整數 $m$ 皆有 $\Pr\left[0 \le \limsup_{n\to\infty} D_n \le 1/m\right] = 1$；再對可數個 $m = 1, 2, \dots$ 取交集，即得 $\Pr\left[\lim_{n\to\infty} D_n = 0\right] = 1$。$\blacksquare$

【口頭】[▶ 23:43](https://youtu.be/XLM-K3vNnsA?t=1423) 反思（`20-69`）：整個證明完全沒出現底層抽象的 $\left(\Omega, \mathcal{F}, P\right)$，只用到了觀測機率空間的 cdf——顯示對多數工程問題而言，掌握 cdf 已足夠，但理解底層機率空間仍是必要基本功。

---

### 1.2 分布分解定理：離散、絕對連續與奇異 CDF（`20-70`–`20-71`）

[▶ 24:44](https://youtu.be/XLM-K3vNnsA?t=1484)

#### Theorem（Lebesgue 分布分解定理 / Decomposition of Distribution，`20-70`–`20-71`）

任何一個分布函數 $F\left(x\right)$ 都可以唯一分解為三種基本類型 CDF 的凸組合（像三原色 RGB 湊出所有顏色）：

$$
F\left(x\right) = \alpha_1 F_d\left(x\right) + \alpha_2 F_{ac}\left(x\right) + \alpha_3 F_s\left(x\right),
\qquad \alpha_1, \alpha_2, \alpha_3 \ge 0,\quad \alpha_1 + \alpha_2 + \alpha_3 = 1.
$$

1. **離散型 $F_d$（discrete cdf）**：支撐集為可數集合，圖形呈階梯狀跳躍。數學上沒有嚴謹的密度函數（工程上為方便才引進 Dirac delta 函數 $\delta(t)$，數學不視為一般實函數）。
2. **絕對連續型 $F_{ac}$（absolutely continuous cdf）**：存在非負可測密度 $f_{ac}$ 使 $F_{ac}(x) = \int_{-\infty}^{x} f_{ac}(t)\, dt$（必處處連續、無跳躍）。
3. **奇異型 $F_s$（singular continuous cdf）**：**處處連續（無跳躍），但沒有密度**（導數幾乎處處為 $0$，積分無法還原；一維構造見 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md) §4 的偏倚二進位展開）。
   - **高維奇異分布極易構造（`20-71`）**：設 $X_1, X_2 \sim \mathcal{N}(0, 1)$ 但強制 $\Pr\left[X_1 + X_2 = 0\right] = 1$（即 $X_2 = -X_1$）。所有機率質量集中在二維平面的一條零面積直線上，邊際連續、聯合 cdf 連續，但二維聯合 pdf $f_{X_1, X_2}(x_1, x_2)$ **不存在**！

---

## 2. 期望值、動差與 CCDF 積分計算（`21-1`–`21-6`）

### 2.1 期望值存在性、可積性與絕對動差單調性（`21-1`–`21-4`）

[▶ 29:49](https://youtu.be/XLM-K3vNnsA?t=1789)

#### 定義與基本性質（`21-1`–`21-3`）

- **期望值**：$E\left[X\right] = E\left[X^+\right] - E\left[X^-\right] = \int_{0}^{\infty} x\, dF_X(x) - \int_{-\infty}^{0} (-x)\, dF_X(x)$。
  1. **存在性（Billingsley 慣例）**：$E[X]$ 存在 $\iff$ $E[X^+]$ 與 $E[X^-]$ **至少有一個有限**（允許 $+\infty$ 或 $-\infty$ 作為合法期望值，僅禁止 $\infty - \infty$；老師提醒部分教科書把 $\pm\infty$ 也歸為不存在）。
  2. **可積性（integrable）**：$X$ 可積 $\iff E\left[|X|\right] = E[X^+] + E[X^-] < \infty$（正負兩部皆有限）。
  3. **可測函數 $g(X)$ 的期望值**：對任意 $\mathcal{B}/\mathcal{B}$-可測函數 $g : \mathbb{R} \to \mathbb{R}$，集合 $\{x : g(x) \ge 0\} = g^{-1}([0, \infty)) \in \mathcal{B}$ 與 $\{x : g(x) < 0\} \in \mathcal{B}$ 皆為互斥 Borel 集，故
     $$
     E\left[g\left(X\right)\right] = \int_{\left\{x : g(x) \ge 0\right\}} g\left(x\right) dF_X\left(x\right) - \int_{\left\{x : g(x) < 0\right\}} \left[-g\left(x\right)\right] dF_X\left(x\right).
     $$
- **$k$ 階絕對動差與單調性（`21-2`）**[▶ 34:55](https://youtu.be/XLM-K3vNnsA?t=2095)：
  $E\left[|X|^k\right] = \int_{-\infty}^{\infty} |x|^k\, dF_X(x)$ 恆存在（可為 $+\infty$）。若 $k$ 階絕對動差有限，則所有低階 $j \le k$ 絕對動差皆有限，證法只需一行不等式：
  $$
  \left|x\right|^j \le 1 + \left|x\right|^k \qquad \left(0 \le j \le k\right).
  $$
  【口頭】通訊應用：1 階動差對應 DC 分量、2 階動差對應總能量（DC$^2$ ＋ AC 變異數），而當輸出功率頻譜密度 $|H(f)|^2 S_X(f)$ 遺失濾波器**相位資訊**時，常需量測 **3 階動差（高階統計量）**來還原相位！
- **Example 21.1：標準常態分布的各階動差（`21-4`）**[▶ 37:25](https://youtu.be/XLM-K3vNnsA?t=2245)：
  對 $X \sim \mathcal{N}(0, 1)$ 做分部積分得遞迴式 $E\left[X^k\right] = (k - 1)E\left[X^{k-2}\right]$，故：
  $$
  E\left[X^k\right] =
  \begin{cases}
  0, & k \text{ 為奇數}, \\
  1 \times 3 \times 5 \times \cdots \times \left(k - 1\right), & k \text{ 為偶數（呈雙階乘快速成長）}.
  \end{cases}
  $$

---

### 2.2 免微分算期望值：CCDF 面積公式與 $\alpha^+$ 截尾定理（`21-5`–`21-6`）

[▶ 38:26](https://youtu.be/XLM-K3vNnsA?t=2306)

#### Theorem（非負隨機變數期望值 ＝ CCDF 面積，`21-5`）

對任意非負隨機變數 $X \ge 0$（即使 $E[X] = \infty$ 仍成立）：

$$
E\left[X\right] = \int_{0}^{\infty} \Pr\left[X > t\right] dt = \int_{0}^{\infty} \Pr\left[X \ge t\right] dt.
$$

- **幾何直覺**：對離散非負 $X$（取 $x_i$ 機率 $p_i$），CDF 上方的「互補 CDF（complementary CDF, CCDF）$= 1 - F_X(t)$」水平切條恰為寬 $x_i$、高 $p_i$ 的長方形，總面積 $\sum p_i x_i = E[X]$！而且 $X = 0$ 處的點質量 $p_0 \cdot 0 = 0$ 不影響期望值，故 $\Pr[X > t]$ 與 $\Pr[X \ge t]$ 積分相等。
- **一般實隨機變數（`[48:13]` 口頭補充）**：由 $E[X] = E[X^+] - E[X^-]$，將 CDF 從 $x = 0$ 切開：
  $$
  E\left[X\right] = \int_{0}^{\infty} \left[1 - F_X\left(t\right)\right] dt - \int_{-\infty}^{0} F_X\left(t\right) dt.
  $$

#### Theorem（$\alpha^+$ 截尾積分推廣，`21-6`）

[▶ 40:58](https://youtu.be/XLM-K3vNnsA?t=2458)

注意 $\int_{0}^{\infty} x\, dF_X(x) = \int_{0^+}^{\infty} x\, dF_X(x)$ 恆成立（因 $0 \cdot p_0 = 0$），但對一般 $\alpha > 0$，若 $\alpha$ 處有點質量則 $\int_{\alpha}^{\infty} \ne \int_{\alpha^+}^{\infty}$。排除端點 $\alpha$ 後，對任意 $\alpha \ge 0$：

$$
\int_{\alpha^+}^{\infty} x\, dF_X\left(x\right) = \alpha \Pr\left[X > \alpha\right] + \int_{\alpha}^{\infty} \Pr\left[X > t\right] dt.
$$

**證明（指示函數技巧）**[▶ 45:09](https://youtu.be/XLM-K3vNnsA?t=2709)：令非負隨機變數 $Y \equiv X \cdot \mathbf{1}_{\left[X > \alpha\right]}$（$X \le \alpha$ 時 $Y = 0$；$X > \alpha$ 時 $Y = X$）。則：
- 當 $0 \le t < \alpha$ 時，$\left[Y > t\right] = \left[X > \alpha\right]$（因 $Y$ 只能取 $0$ 或大於 $\alpha$ 的值）；
- 當 $t \ge \alpha$ 時，$\left[Y > t\right] = \left[X > t\right]$。
套用 `21-5` 定理並將積分於 $t = \alpha$ 拆成兩段（長方形面積 ＋ 右側 CCDF 尾端面積）：
$$
\int_{\alpha^+}^{\infty} x\, dF_X\left(x\right) = E\left[Y\right] = \int_{0}^{\alpha} \Pr\left[Y > t\right] dt + \int_{\alpha}^{\infty} \Pr\left[Y > t\right] dt = \alpha \Pr\left[X > \alpha\right] + \int_{\alpha}^{\infty} \Pr\left[X > t\right] dt. \qquad \blacksquare
$$

【口頭】工程價值：在網路封包流量量測中，用計數器直接累算經驗 CCDF $\Pr[X > t]$ 遠比估計密度 $dF_X(x)$ 容易且穩定；靠此定理不須微分就能直接由 CCDF 積分得到平均流量！

---

## 3. 五大動差不等式與等號成立條件（`21-7`–`21-17`）

[▶ 49:14](https://youtu.be/XLM-K3vNnsA?t=2954)

老師將動差不等式分為兩大家族：(a) **用動差壓機率**（Markov、Chebyshev）；(b) **用高階動差壓低階動差**（Hölder、Cauchy-Schwarz、Lyapunov），並強調每次學不等式都要問：**「等號何時成立？容不容易成立？」**

### 3.1 Markov 與 Bienaymé-Chebyshev 不等式（`21-8`–`21-9`）

1. **Markov 不等式（`21-8`）**：對任意 $k > 0, \alpha > 0$，
   $$
   \Pr\left[\left|X\right| \ge \alpha\right] \le \frac{1}{\alpha^k} E\left[\left|X\right|^k\right].
   $$
   - **證明**：點對點比較 $\left|x\right|^k \ge \alpha^k \cdot \mathbf{1}\left\{\left|x\right|^k \ge \alpha^k\right\}$，兩邊取期望值即得。
   - **等號充要條件**：$\Pr\left[\left|X\right| = 0 \text{ or } \alpha\right] = 1$（兩條函數曲線只在 $0$ 與 $\alpha$ 相交；只要有一絲機率落到這兩點之外即嚴格小於，故 Markov 上界通常偏鬆）。
2. **Bienaymé-Chebyshev 不等式（`21-9`）**[▶ 52:19](https://youtu.be/XLM-K3vNnsA?t=3139)：取 Markov 之 $k = 2$ 與 $X - E[X]$：
   $$
   \Pr\left[\left|X - E\left[X\right]\right| \ge \alpha\right] \le \frac{1}{\alpha^2} \operatorname{Var}\left[X\right].
   $$
   - **等號充要條件**：機率只能落在三個對稱點 $E[X]$ 與 $E[X] \pm \alpha$ 上，且滿足
     $$
     \Pr\left[X = E\left[X\right] + \alpha\right] = \Pr\left[X = E\left[X\right] - \alpha\right] = p, \qquad
     \Pr\left[X = E\left[X\right]\right] = 1 - 2p.
     $$
   （【口頭】Bienaymé 先提出此不等式但未給證明，其同事 Chebyshev 補上證明，故完整稱為 Bienaymé-Chebyshev 不等式。）

---

### 3.2 Jensen 不等式與支撐線（Support Line）證法（`21-10`–`21-13`）

[▶ 54:21](https://youtu.be/XLM-K3vNnsA?t=3261)

- **凸函數（convex function，`21-10`）**：對定義域上任意 $x_1, x_2$ 與 $\lambda \in [0, 1]$ 滿足 $\varphi\left(\lambda x_1 + (1 - \lambda)x_2\right) \le \lambda \varphi(x_1) + (1 - \lambda)\varphi(x_2)$；若等號僅在 $\lambda = 0$ 或 $1$ 成立（對 $x_1 \ne x_2$），稱為**嚴格凸（strictly convex）**。
- **支撐線（support line，`21-10`–`21-11`）**[▶ 55:52](https://youtu.be/XLM-K3vNnsA?t=3352)：在所有斜率為 $a$ 且滿足 $ax + b \le \varphi(x)$（$\forall x$）的直線中，「頂到最高」的那條稱為支撐線（高維稱為支撐平面 support hyperplane）。一般函數的支撐線未必與函數有交點，但**凸函數保證在其定義域內點處存在相交的支撐線**！

#### Lemma（Jensen 不等式，`21-12`–`21-13`）

設 $\varphi\left(\cdot\right)$ 在包含隨機變數 $X$ 取值集合 $\mathcal{X}$ 的凸集（區間，亦即包含 $\mathcal{X}$ 的凸包）上為凸函數（如此必然確保 $E\left[X\right]$ 落在 $\varphi$ 的定義域內且存在過 $\left(E[X], \varphi(E[X])\right)$ 的支撐線——例如擲骰子取值 $\{1,\dots,6\}$，平均 $3.5$ 須落在凸區間 $[1, 6]$ 內才能代 $\varphi(3.5)$！），則：

$$
\varphi\left(E\left[X\right]\right) \le E\left[\varphi\left(X\right)\right].
$$

- **支撐線證明（3 行完成）**：取過點 $\left(E[X], \varphi(E[X])\right)$ 的支撐線 $y = ax + b$，使 $ax + b \le \varphi(x)$（$\forall x \in \mathcal{X}$）且 $aE[X] + b = \varphi(E[X])$。兩邊對 $X$ 取期望值即得：
  $$
  \varphi\left(E\left[X\right]\right) = aE\left[X\right] + b \le E\left[\varphi\left(X\right)\right]. \qquad \blacksquare
  $$
- **等號充要條件**：存在 $a, b$ 使 $aE[X] + b = \varphi(E[X])$ 且 $\Pr\left[\varphi(X) = aX + b\right] = 1$（即在 $X$ 有機率落下的範圍上，$\varphi$ 幾乎必然退化為一條直線）。

---

### 3.3 Hölder、Cauchy-Schwarz 與 Lyapunov 不等式（`21-14`–`21-17`）

[▶ 1:00:31](https://youtu.be/XLM-K3vNnsA?t=3631)

#### 1. Hölder 不等式（`21-14`–`21-15`）

對 $p > 1, q > 1$ 且 $\frac{1}{p} + \frac{1}{q} = 1$：

$$
E\left[\left|XY\right|\right] \le E^{1/p}\left[\left|X\right|^p\right] E^{1/q}\left[\left|Y\right|^q\right].
$$

- **證明（由 Jensen ＋ Young 不等式）**：
  1. 因 $e^x$ 嚴格凸，由 Jensen：$\exp\left(\frac{s}{p} + \frac{t}{q}\right) \le \frac{1}{p} e^s + \frac{1}{q} e^t$（等號 $\iff s = t$）。
  2. 令 $a = e^{s/p}, b = e^{t/q}$（並可延拓至 $a, b \ge 0$），得 **Young 不等式**：$ab \le \frac{1}{p} a^p + \frac{1}{q} b^q$（等號 $\iff a^p = b^q$）。
  3. 設 $E[|X|^p], E[|Y|^q] > 0$（否則顯然成立），代入正規化變數 $a = \frac{|X|}{E^{1/p}[|X|^p]}$、$b = \frac{|Y|}{E^{1/q}[|Y|^q]}$，兩邊取期望值即得 $\frac{E[|XY|]}{E^{1/p}[|X|^p] E^{1/q}[|Y|^q]} \le \frac{1}{p} + \frac{1}{q} = 1$！$\blacksquare$
- **等號充要條件**：$\Pr\left[\frac{|X|^p}{E[|X|^p]} = \frac{|Y|^q}{E[|Y|^q]}\right] = 1$（或 $\Pr[X = 0] = 1$ 或 $\Pr[Y = 0] = 1$）；當 $E[|X|], E[|Y|] > 0$ 時即存在常數 $a > 0$ 使 $\Pr\left[|X|^p = a|Y|^q\right] = 1$。
- 【口頭】同樣證法可輕易推廣到三個或多個變數的廣義 Hölder 不等式（$\frac{1}{p} + \frac{1}{q} + \frac{1}{r} = 1$）。

#### 2. Cauchy-Schwarz 不等式（`21-16`）[▶ 1:06:35](https://youtu.be/XLM-K3vNnsA?t=3995)

取 Hölder 不等式 $p = q = 2$ 特例（通訊推導匹配濾波器 matched filter 必用）：

$$
E\left[\left|XY\right|\right] \le E^{1/2}\left[X^2\right] E^{1/2}\left[Y^2\right], \qquad \text{等號} \iff \exists\, a \text{ 使 } \Pr\left[X^2 = aY^2\right] = 1 \text{（設 } E|X|, E|Y| > 0\text{）}.
$$

#### 3. Lyapunov 不等式（`21-17`）[▶ 1:07:05](https://youtu.be/XLM-K3vNnsA?t=4025)

對 $0 < \alpha < \beta$（高階動差壓住低階動差）：

$$
E^{1/\alpha}\left[\left|Z\right|^\alpha\right] \le E^{1/\beta}\left[\left|Z\right|^\beta\right], \qquad \text{等號} \iff \exists\, a \ge 0 \text{ 使 } \Pr\left[\left|Z\right| = a\right] = 1.
$$

- **證明**：在 Hölder 不等式中令 $X = |Z|^\alpha$、$Y = 1$、$p = \frac{\beta}{\alpha} > 1$、$q = \frac{\beta}{\beta - \alpha}$，即得 $E[|Z|^\alpha] \le E^{\alpha/\beta}[|Z|^\beta]$，兩邊取 $1/\alpha$ 次方完工。$\blacksquare$
- 【口頭】極端階數直覺：若 $Z$ 支撐落在 $[1, 3]$ 上，當 $\beta \to \infty$ 時 $E^{1/\beta}[|Z|^\beta]$ 單調遞增逼近支撐集**最右端點**（本質上確界 $3$）；當 $\alpha$ 變小時 $E^{1/\alpha}[|Z|^\alpha]$ 單調遞減且不會低於左端點 $1$。（以下**不是逐字稿內容**，是依分析極限補的精確註記：$\lim_{\beta\to\infty} E^{1/\beta}[|Z|^\beta] = \operatorname{ess\,sup}|Z| = 3$ 精確成立；而 $\alpha \downarrow 0^+$ 時極限為幾何平均 $\exp\left(E[\ln|Z|]\right) \ge 1$，要取 $\alpha \to -\infty$ 才收斂到本質下確界 $\operatorname{ess\,inf}|Z| = 1$。）

---

## 4. 聯合積分、兩兩獨立與 MGF 的正收斂半徑（`21-18`–`21-29`）

### 4.1 共變異數、積的可積性與兩兩獨立反例（`21-18`–`21-21`）

[▶ 1:10:42](https://youtu.be/XLM-K3vNnsA?t=4242)

- **共變異數矩陣與不相關（`21-18`–`21-19`）**：$\operatorname{Cov}\left[\mathbf{X}, \mathbf{Y}\right] = E\left[(\mathbf{X} - E[\mathbf{X}])(\mathbf{Y} - E[\mathbf{Y}])^T\right]$（須每個分量之正負部期望至少一者有限）；若為零矩陣則稱**不相關（uncorrelated）**。
- **獨立積的可積性 Lemma（`21-19`）**：若 $X_1, \dots, X_k$ 獨立且**每個皆可積（$E|X_i| < \infty$）**，則乘積 $X_1 \cdots X_k$ 亦可積，且 $E\left[X_1 \cdots X_k\right] = E[X_1]\cdots E[X_k]$。（若其中有動差爆掉成 $\infty$，等式就存疑。）
- **兩兩獨立即足保變異數可加性（`21-19`）**：若 $X_1, \dots, X_k$ 僅需**兩兩獨立（pairwise independent）**（且二階動差有限，或講義寫可積），即有
  $$
  \operatorname{Var}\left[X_1 + \cdots + X_k\right] = \operatorname{Var}\left[X_1\right] + \cdots + \operatorname{Var}\left[X_k\right].
  $$
  【口頭】通訊雜訊總能量（二階累積量 cumulant）只需兩兩獨立即可直接相加，不需強假設完全獨立！

#### 經典反例：兩兩獨立 $\not\Rightarrow$ 完全獨立（`21-20`–`21-21`）

[▶ 1:14:43](https://youtu.be/XLM-K3vNnsA?t=4483)

獨立擲兩次公正硬幣，定義三個 0-1 隨機變數：
- $X = \mathbf{1}_{\{\text{第一次正面}\}}$；$Y = \mathbf{1}_{\{\text{第二次正面}\}}$；$Z = \mathbf{1}_{\{\text{兩次恰一正一反}\}}$（即 $Z = X \oplus Y$）。
1. **三者不完全獨立**：$\Pr[X = 1 \wedge Y = 1 \wedge Z = 1] = 0 \ne \frac{1}{2}\cdot\frac{1}{2}\cdot\frac{1}{2} = \frac{1}{8}$。
2. **任兩者彼此獨立**：顯然 $X \perp Y$；又 $\Pr[X = 1 \mid Z = 1] = \frac{1/4}{1/2} = \frac{1}{2} = \Pr[X = 1]$ 且 $\Pr[X = 1 \mid Z = 0] = \frac{1}{2}$，故 $X \perp Z$；同理 $Y \perp Z$。
3. **驗證變異數可加性（`21-21`）**：四種結果 $\{HH, HT, TH, TT\}$ 下 $X + Y + Z$ 依序取 $\{2, 2, 2, 0\}$，均值 $\frac{3}{2}$，故 $\operatorname{Var}[X + Y + Z] = \frac{3}{4}(2 - \frac{3}{2})^2 + \frac{1}{4}(0 - \frac{3}{2})^2 = \frac{3}{4} = \frac{1}{4} + \frac{1}{4} + \frac{1}{4} = \operatorname{Var}[X] + \operatorname{Var}[Y] + \operatorname{Var}[Z]$！

---

### 4.2 MGF 的正收斂半徑：Cauchy 與 Student-$t$ 分布深度剖析（`21-22`–`21-29`）

[▶ 1:18:16](https://youtu.be/XLM-K3vNnsA?t=4696)

#### 定義與正收斂半徑（`21-22`）

動差生成函數（MGF）定義為 $M_X\left(t\right) = E\left[e^{tX}\right] = \int_{-\infty}^{\infty} e^{tx}\, dF_X(x)$，**僅對使此積分有限的 $t$ 有定義**（若積分為 $\infty$ 則視為沒有定義！）。
- 若 $M_X(t)$ 在原點雙側開區間 $\left(-t_0, t_0\right)$（$t_0 > 0$）上皆有限，則 $M_X(t)$ 在 $t = 0$ 處具有**正收斂半徑（positive radius of convergence）**的 Taylor 展開 $M_X(t) = \sum_{k=0}^{\infty} \frac{t^k}{k!} E[X^k]$，且可微分取得各階動差：$M_X^{(k)}(0) = E[X^k]$。
- 若獨立的 $X_1, \dots, X_n$ 各自的 MGF 皆在 $(-t_0, t_0)$ 有定義，則其和的 MGF 也在 $(-t_0, t_0)$ 有定義且等於乘積 $\prod_{i=1}^{n} M_{X_i}(t)$。

#### 反例 1：Cauchy 分布的 MGF 僅在 $t = 0$ 有定義（`21-23`）

[▶ 1:23:24](https://youtu.be/XLM-K3vNnsA?t=5004)

對 $f(x) = \frac{1}{\pi(1+x^2)}$，對任意 $t \ne 0$，利用 $e^u \ge 1 + u \ge u$（$u \ge 0$）：

$$
E\left[e^{tX}\right] = \int_{0}^{\infty} \frac{e^{tx} + e^{-tx}}{\pi\left(1 + x^2\right)}\, dx \ge \int_{0}^{\infty} \frac{e^{\left|t\right|x}}{\pi\left(1 + x^2\right)}\, dx \ge \int_{1}^{\infty} \frac{\left|t\right|x}{\pi\left(x^2 + x^2\right)}\, dx = \frac{\left|t\right|}{2\pi}\int_{1}^{\infty} \frac{1}{x}\, dx = \infty!
$$

因此 $M_X(t)$ 僅在單點 $t = 0$ 有定義（值為 $1$），無法在原點微分。

#### 反例 2：Student-$t$ 分布——前 $n - 1$ 階動差皆有限存在，卻無法由 MGF 取得！（`21-24`–`21-29`）

[▶ 1:27:00](https://youtu.be/XLM-K3vNnsA?t=5220)

【口頭】小故事：「Student」是英國統計學家 **William Gosset** 任職釀酒公司受保密條款限制而採用的筆名。Student-$t$ 分布是小樣本統計的核心（$n = 1$ 即為 Cauchy 分布）。

1. **定義（`21-24`）**：設 $X, Y_1, \dots, Y_n \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0, 1)$，定義自由度為 $n$ 的 Student-$t$ 隨機變數：
   $$
   T_n \equiv \frac{X\sqrt{n}}{\sqrt{Y_1^2 + \cdots + Y_n^2}}.
   $$
   分母平方 $\chi_n^2 = Y_1^2 + \cdots + Y_n^2$ 服從自由度 $n$ 的**卡方分布（chi-square distribution）**，即參數 $\alpha = \frac{1}{2}, \nu = \frac{n}{2}$ 的 **Gamma 密度**：
   $$
   f_{\alpha, \nu}\left(x\right) = \frac{1}{\Gamma\left(\nu\right)} \alpha^{\nu} x^{\nu - 1} e^{-\alpha x} \qquad \left(x \ge 0,\ \alpha > 0,\ \nu > 0\right).
   $$
   【口頭】直覺解讀兩個拉扯參數：$x^{\nu-1}$ 把曲線往上拉（$\nu$ 越大越早抬升），$e^{-\alpha x}$ 把尾巴往下壓（$\alpha$ 控制衰減率），兩者相乘形成單峰（通訊衰落通道 fading 常用；當 $\nu \in \mathbb{N}$ 時又稱 Erlang 密度）。
2. **Gamma 密度的捲積封閉性與 Beta 積分（`21-25`）**[▶ 1:32:36](https://youtu.be/XLM-K3vNnsA?t=5556)：
   $$
   f_{\alpha, \mu} * f_{\alpha, \nu} = f_{\alpha, \mu + \nu}.
   $$
   - **證明**：在捲積積分 $\int_0^x (x - y)^{\mu-1} y^{\nu-1} dy$ 中代換 $y = xt$，即分離出 **Beta 積分（beta integral）**：
     $$
     B\left(\mu, \nu\right) = \int_{0}^{1} \left(1 - t\right)^{\mu - 1} t^{\nu - 1}\, dt = \int_{0}^{\infty} \frac{t^{\mu - 1}}{\left(1 + t\right)^{\mu + \nu}}\, dt = \frac{\Gamma\left(\mu\right)\Gamma\left(\nu\right)}{\Gamma\left(\mu + \nu\right)}.
     $$
   - **推論（`21-26`）**：單一 $Y_1^2$ 的 cdf 為 $2\Phi(\sqrt{y}) - 1$，微分得 $f_{1/2, 1/2}(y)$；再套用捲積封閉性立即推得 $\chi_n^2 \sim f_{1/2, n/2}$！（順帶一提：3 維粒子速率 $\sqrt{Y_1^2 + Y_2^2 + Y_3^2}$ 的密度 $v(x) = 2x f_{1/2, 3/2}(x^2)$ 即統計力學的 **Maxwell 密度**。）
3. **Student-$t$ 的密度公式（`21-26`–`21-27`）**[▶ 1:37:41](https://youtu.be/XLM-K3vNnsA?t=5861)：
   令 $\bar{Y} = \sqrt{Y_1^2 + \cdots + Y_n^2}$，對 cdf $\Pr[T_n \le t] = \int_0^\infty \Phi(yt/\sqrt{n}) \cdot 2y f_{1/2, n/2}(y^2)\, dy$ 微分並代換 $y = \sqrt{2s / (1 + t^2/n)}$，得：
   $$
   f_{T_n}\left(t\right) = \frac{C_n}{\left(1 + t^2/n\right)^{\left(n + 1\right)/2}}, \qquad C_n = \frac{\Gamma\left(\left(n + 1\right)/2\right)}{\Gamma\left(n/2\right)\sqrt{\pi n}}.
   $$
4. **MGF 處處發散 vs. 低階動差確實有限（`21-28`–`21-29`）**：
   - **MGF 僅在 $t = 0$ 有定義（`21-28`）**：對任意 $t \ne 0$，在 $x \ge \sqrt{n}$ 上用 $e^{|t|x} \ge \frac{|t|^n x^n}{n!}$，積分 $\ge \text{常數} \cdot \int_{\sqrt{n}}^{\infty} \frac{1}{x}\, dx = \infty$！故所有自由度的 $T_n$ 之 MGF 皆只在 $t = 0$ 等於 $1$，完全無法區分不同分布、也無法微分。
   - **動差卻存在至 $n - 1$ 階（`21-29`）**：對 $r < n$，令 $s = t^2/n$ 套用第二型 Beta 積分得：
     $$
     E\left[\left|T_n\right|^r\right] = n^{r/2}\frac{\Gamma\left(\left(r + 1\right)/2\right)\Gamma\left(\left(n - r\right)/2\right)}{\Gamma\left(n/2\right)\sqrt{\pi}} < \infty;
     $$
     當 $r \ge n$ 時，偶數階動差為 $+\infty$，奇數階動差因正負部皆為 $\infty$ 而**不存在（undefined）**！
   - **核心教訓**：存在有限動差（如 $n = 8$ 時 1–7 階動差皆有限）**不保證** MGF 具有正收斂半徑，此時必須直接積分求動差（或改用第 08–09 集的特徵函數！）。

---

## 5. 通訊、重尾流量與排序理論常見分布速覽（`21-30`–`21-35`）

[▶ 1:43:18](https://youtu.be/XLM-K3vNnsA?t=6198)

講義最後 6 頁系統整理了通訊、網路重尾流量與次序統計量中反覆出現的經典分布家族（多數皆可由高斯分布變形構造！）：

| 分布名稱 | 構造／定義 | 密度（或 CDF）與核心性質 | 工程與後續課程連結 |
|---|---|---|---|
| **Gamma**（`21-30`） | $f_{\alpha,\nu}(x)$，$x \ge 0$ | 均值 $\frac{\nu}{\alpha}$、變異數 $\frac{\nu}{\alpha^2}$；同 $\alpha$ 捲積封閉 | 無線通道 fading、$\chi^2$ 與 Erlang 分布 |
| **Snedecor $F$**（`21-30`） | $\dfrac{\frac{1}{m}\sum_{i=1}^{m} X_i^2}{\frac{1}{n}\sum_{j=1}^{n} Y_j^2}$ | $\propto \dfrac{z^{m/2 - 1}}{\left(1 + mz/n\right)^{(m+n)/2}}$（$z \ge 0$） | 多項式衰減重尾，見於網路封包流量 |
| **雙邊指數**（`21-30`） | $X_1 - X_2$（i.i.d. $\mathrm{Exp}(\alpha)$） | $\frac{1}{2}\alpha e^{-\alpha \lvert x\rvert}$；均值 $0$、變異數 $\frac{2}{\alpha^2}$ | 非高斯通訊雜訊模型（亦稱 Laplace 分布） |
| **Beta**（`21-31`） | $\beta_{\mu,\nu}(x)$，$0 < x < 1$ | $\frac{\Gamma(\mu+\nu)}{\Gamma(\mu)\Gamma(\nu)}(1-x)^{\mu-1}x^{\nu-1}$；均值 $\frac{\nu}{\mu+\nu}$ | 次序統計量（Lec13–14）核心分布 |
| **Arcsine／廣義 Arcsine**（`21-31`） | $\beta_{1/2,1/2}$／$\mu + \nu = 1$ | pdf $\frac{1}{\pi\sqrt{x(1-x)}}$、cdf $\frac{2}{\pi}\sin^{-1}(\sqrt{x})$ | Beta 特例，布朗運動與隨機漫步常見 |
| **Pareto**（`21-31`） | $Z = X^{-1} - 1$，$X \sim \beta_{\mu,\nu}$ | $\frac{\Gamma(\mu+\nu)}{\Gamma(\mu)\Gamma(\nu)}\frac{z^{\mu-1}}{(1+z)^{\mu+\nu}}$，尾巴 $\sim z^{-(\nu+1)}$ | [▶ 1:47:56](https://youtu.be/XLM-K3vNnsA?t=6476) 90 年代網路重尾流量與 **Noah Effect**（要嘛沒流、一塞就爆，需節點分流管制） |
| **Cauchy**（`21-32`） | $\alpha X / \lvert Y\rvert$（$X, Y \sim \mathcal{N}(0,1)$） | $\gamma_\alpha(x) = \frac{1}{\pi}\frac{\alpha}{x^2+\alpha^2}$，cdf $\frac{1}{2}+\frac{1}{\pi}\tan^{-1}(x/\alpha)$ | **捲積封閉**（$\gamma_s * \gamma_u = \gamma_{s+u}$）且**尺度封閉**（$aX \sim \gamma_{a\alpha}$，故 $\sum a_i X_i \sim \gamma_{\sum a_i\alpha_i}$，$a_i > 0$） |
| **指數 $1/2$ 單邊穩定分布**（`21-33`） | $Z = \alpha^2 X^{-2}$（$X \sim \mathcal{N}(0,1)$） | $f_\alpha(z) = \frac{\alpha}{\sqrt{2\pi}} z^{-3/2} e^{-\alpha^2/(2z)}$（$z \ge 0$） | [▶ 1:50:59](https://youtu.be/XLM-K3vNnsA?t=6659) 捲積封閉 $f_\alpha * f_\beta = f_{\alpha+\beta}$；**極端重尾**：須除以 **$n^2$**（$\frac{Z_1+\cdots+Z_n}{n^2} \sim f_\alpha$）才拉回同分布！ |
| **Weibull 與反 Weibull**（`21-34`） | $F_Y(y) = 1 - e^{-(y/\beta)^\alpha}$；$X = 1/Y$ | pdf $\frac{\alpha}{\beta}(y/\beta)^{\alpha-1} e^{-(y/\beta)^\alpha}$；$X = 1/Y$ 之 cdf 為 $e^{-1/(\beta x)^\alpha}$ | [▶ 1:52:29](https://youtu.be/XLM-K3vNnsA?t=6749) 次序統計量最大值 $X_{(n)}$ 漸近分布：Cauchy $X_{(n)}/n \Rightarrow e^{-(\alpha/\pi)/x}$；單邊穩定 $X_{(n)}/n^2 \Rightarrow e^{-(\alpha\sqrt{2/\pi})/x^{1/2}}$ |
| **Logistic**（`21-34`） | cdf（$\alpha > 0, \beta \in \mathbb{R}$） | $F(x) = \dfrac{1}{1 + e^{-\alpha x - \beta}}$ | Sigmoid 邏輯斯曲線 |
| **優良 MGF 家族**（`21-35`） | 高斯、指數、Poisson | 高斯 $e^{mt + \sigma^2 t^2/2}$（$\forall t$）；指數 $\frac{\alpha}{\alpha-t}$（$t < \alpha$）；Poisson $e^{\lambda(e^t-1)}$（$\forall t$） | [▶ 1:54:32](https://youtu.be/XLM-K3vNnsA?t=6872) 早期電信話務用 Poisson 模型（後來因尖峰時段 peak hour 聚集現象而修正） |

（註：講義 `21-34` 寫 $X = 1/Y$ 的反 Weibull 密度與 cdf 時漏寫了指數上的次方 $\alpha$ 且混用了符號 $y$，依 $F_X(x) = \Pr[Y \ge 1/x] = e^{-(1/(\beta x))^\alpha}$ 推算應為 $f_X(x) = \alpha\beta (\beta x)^{-1-\alpha} e^{-(\beta x)^{-\alpha}}$；又 Cauchy 與單邊穩定分布之最大值式子在講義以等號簡寫，嚴格而言為 $n \to \infty$ 的漸近極限。均已記於文末 `⚠️ 待確認清單`。）

---

## 6. 下集預告：Etemadi 兩兩獨立強大數法則的四大武器（Section 22）

[▶ 1:55:35](https://youtu.be/XLM-K3vNnsA?t=6935)

最後 6 分鐘正式開啟 **Section 22（獨立隨機變數之和）**，預告 1981 年 **Etemadi 強大數法則**：將古典強大數法則的「完全獨立（i.i.d.）」大幅放寬至只需**兩兩獨立同分布（pairwise independent & identically distributed）**且僅假設一階動差有限（$E|X_1| < \infty$，二階動差可能為 $\infty$！），仍有 $\frac{1}{n}\sum_{k=1}^n X_k \to E[X_1]$ w.p. 1！

因為這份證明長達 10 頁，老師先點出**四大核心武器**（下集 Lec07 逐步推導）：
1. **截尾（Truncation）**：因二階動差可能爆掉，定義 $Y_k = X_k \mathbf{1}_{[|X_k| \le k]}$ 強制把過大的值切掉（但 $Y_k$ 不再同分布）；
2. **Chebyshev／Cauchy-Schwarz 類二階上界**：因只有兩兩獨立，沒有 MGF 乘積可用，只能靠兩兩獨立仍成立的變異數可加性；
3. **Borel-Cantelli 引理**：證明「極限在機率裡面」（w.p. 1 收斂）的標準主力；
4. **幾何子數列（如 $\lfloor \alpha^n \rfloor$，越拉越遠）**：直接對每個 $n$ 加總會發散，必須先在稀疏的指數子數列上讓 Borel-Cantelli 級數收斂，再靠單調性補回中間項！

---

## 7. 一頁速查表

### 核心公式與定理

| 名稱 | 公式／結論 | 證明關鍵一步／等號條件 |
|---|---|---|
| Glivenko-Cantelli（Thm 20.6） | $\sup_{x\in\mathbb{R}} \lvert F_n(x) - F(x)\rvert \to 0$ w.p. 1 | $Y$ 軸 $1/m$ 切點 $x_{m,k} = \phi(k/m)$；$D_n \le D_{m,n} + 1/m$；有限交集機率 $= 1$ |
| 分布分解定理（`20-70`） | $F = \alpha_1 F_d + \alpha_2 F_{ac} + \alpha_3 F_s$ | 離散＋絕對連續＋奇異（連續但無密度） |
| CCDF 面積公式（`21-5`–`21-6`） | $E[X] = \int_0^\infty \Pr[X > t]\,dt$；$\int_{\alpha^+}^\infty x\,dF_X = \alpha\Pr[X>\alpha] + \int_\alpha^\infty \Pr[X>t]\,dt$ | 令 $Y = X\mathbf{1}_{[X>\alpha]}$ 拆 $[0, \alpha)$ 與 $[\alpha, \infty)$ |
| Markov 不等式（`21-8`） | $\Pr[\lvert X\rvert \ge \alpha] \le \alpha^{-k} E[\lvert X\rvert^k]$ | 等號 $\iff \Pr[\lvert X\rvert = 0 \text{ or } \alpha] = 1$ |
| Bienaymé-Chebyshev（`21-9`） | $\Pr[\lvert X - E[X]\rvert \ge \alpha] \le \alpha^{-2}\operatorname{Var}[X]$ | 等號 $\iff$ 對稱三點分布 $E[X], E[X]\pm\alpha$ |
| Jensen 不等式（`21-12`） | $\varphi(E[X]) \le E[\varphi(X)]$（需 $E[X] \in \mathcal{X}$） | 過 $(E[X], \varphi(E[X]))$ 的支撐線 $ax+b \le \varphi(x)$；等號 $\iff \varphi(X) = aX+b$ a.s. |
| Hölder／Cauchy-Schwarz（`21-14`–`21-16`） | $E[\lvert XY\rvert] \le E^{1/p}[\lvert X\rvert^p] E^{1/q}[\lvert Y\rvert^q]$ | $e^x$ 凸性 $\to$ Young 不等式；等號 $\iff \lvert X\rvert^p = a\lvert Y\rvert^q$ a.s. |
| Lyapunov 不等式（`21-17`） | $E^{1/\alpha}[\lvert Z\rvert^\alpha] \le E^{1/\beta}[\lvert Z\rvert^\beta]$（$0<\alpha<\beta$） | Hölder 取 $p=\beta/\alpha, Y=1$；等號 $\iff \lvert Z\rvert = a$ a.s. |
| 兩兩獨立變異數（`21-19`–`21-21`） | 兩兩獨立 $\implies \operatorname{Var}[\sum X_i] = \sum \operatorname{Var}[X_i]$ | 擲兩次硬幣 $X, Y, Z=X\oplus Y$ 僅兩兩獨立但變異數仍可加 |
| MGF 正收斂半徑（`21-22`–`21-29`） | $M_X(t)$ 在 $(-t_0, t_0)$ 有限 $\implies M_X^{(k)}(0) = E[X^k]$ | Student-$t$（$n$ 自由度）有 $1\dots n-1$ 階動差，但 $M_{T_n}(t)$ 僅在 $t=0$ 有定義 |

---

## 8. 與前後集數的連結

| 本集觀念 | 前後在哪裡用到 |
|---|---|
| Glivenko-Cantelli 定理與分布分解 | 完整總結 [第 04 集](04-random-variables-borel-sets-and-lebesgue-integral.md) 與 [第 05 集](05-sigma-fields-distributions-and-convergence-in-probability.md) 的 Section 20 |
| Hölder／Lyapunov 不等式 | 回顧 [第 02 集](02-large-deviations-and-chernoff-theorem.md) 的下界推導，並用於 [第 09 集](09-characteristic-functions-uniqueness-and-continuity-theorems.md) 由高階動差有限推得低階動差有限（註：此為 Lyapunov **不等式**，與 [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) 的中央極限定理 Lyapunov **條件**為同一位數學家之不同定理） |
| MGF 在原點發散的缺陷（Cauchy / Student-$t$） | 成為 [第 08 集](08-convergence-in-distribution-and-characteristic-functions.md) 與 [第 09 集](09-characteristic-functions-uniqueness-and-continuity-theorems.md) 改用「永遠存在且一致連續」之**特徵函數**的核心動機 |
| Beta 分布與 Weibull／極值漸近分布 | 直接銜接第 13–14 集的**次序統計量（Order Statistics）** |
| Etemadi 兩兩獨立 SLLN 預告 | 直接銜接第 07 集（Section 22 完整推導） |

---

## 附：本集一句話總結

> **這堂課把「從經驗資料還原分布」（Glivenko-Cantelli 用 $Y$ 軸 $1/m$ 切點征服不可數 $\sup$）與「從分布提煉平均與高階動差」（CCDF 面積公式、五大動差不等式、兩兩獨立變異數可加性）串成完整工具箱，同時用 Student-$t$ 與重尾家族清楚揭露了 MGF 正收斂半徑的極限——替下集 Etemadi 強大數法則與後續特徵函數理論埋下最紮實的伏筆。**

---

## ⚠️ 待確認清單

1. **上課日期待補**：逐字稿與講義均未記載實際錄影日期，暫以 `待補` 標註。
2. **講義 `21-34` 反 Weibull（$X = 1/Y$）公式與最大值極限**：講義印作 `$\alpha\beta(\beta y)^{-1-\alpha} e^{-1/(\beta y)}$` 與 `$e^{-1/(\beta x)}$`，依 $F_Y(y) = 1 - e^{-(y/\beta)^\alpha}$ 反推應為 `$\alpha\beta(\beta x)^{-1-\alpha} e^{-(\beta x)^{-\alpha}}$` 與 `$e^{-(\beta x)^{-\alpha}}$`；又同頁 Cauchy $X_{(n)}/n$ 與單邊穩定 $X_{(n)}/n^2$ 的 cdf 公式在嚴格意義下為 $n \to \infty$ 的極限分布（非有限 $n$ 精確等式）。
3. **講義 `20-71` 奇異 CDF 括弧註記**：講義寫「`(so the number of jumps is uncountably many, if it has jumps)`」，依第 05 集 §3.1 任意單調 cdf 至多有可數個跳躍點，故奇異連續 cdf 其實是**沒有跳躍（處處連續）但沒有密度**（同頁下一句已如此澄清）。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec06 錄影逐字稿（whisper large-v3-turbo，2:01:21）與講義 `4.pdf`（`20-64`–`20-71`）、`5.pdf`（Section 21，`21-1`–`21-35`）整理。*
