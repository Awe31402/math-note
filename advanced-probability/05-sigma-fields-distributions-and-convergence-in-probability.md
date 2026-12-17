---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 5
lecture: Lec05
date: 待補
video: https://youtu.be/22HG7chZwQo
notes: '講義 `4.pdf`（Section 20: Random Variables and Distributions）`20-27` ～ `20-63`（另引 `20-69` 範例）'
---

# 第 5 集 · Lec05：$\sigma(X)$、分布與奇異 CDF、高維密度、獨立卷積與依機率收斂 [▶ 影片](https://youtu.be/22HG7chZwQo)

← 上一集：[04](04-random-variables-borel-sets-and-lebesgue-integral.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-glivenko-cantelli-expected-values-and-moment-inequalities.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 5 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:10:19，whisper large-v3-turbo）＋ 講義 `4.pdf` `20-27`–`20-63`（及 `20-69` 範例）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Borel set」常聽成「Barrell / Barreal / Beryl / burial / barray / bril set」，「Lebesgue measure」聽成「The Best / Le Best / labets Major / Manager」，「Borel-Cantelli Lemma」聽成「Barrell Cantalite / First Barrier Kantelema」，「Glivenko-Cantelli Theorem」聽成「Grevenko Cantalize / Gryvenko cantile Theory」，「Fubini's theorem」聽成「Ferbini theorem」，「Berry-Esseen Theorem」聽成「barrier-themed theorem」，「Stieltjes notation」聽成「stealty notation」，「Vitali」聽成「Vitaly」，「Poisson」聽成「prozone」，「bounded rectangle」聽成「body / boundy rectangle」，「floor function」聽成「flower function」，「$\tilde{b}_k$」聽成「b 二 / Bθ」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集承接 Section 20（`4.pdf` `20-27`–`20-63`）：從**隨機變數生成的最小 $\sigma$-體 $\sigma(X)$** 與 **Theorem 20.1**（$Y$ 為 $\sigma(X)$-可測 $\iff Y = f(X)$）出發，依序建立**累積分布函數（cdf）的核心地位（Theorem 14.1）**、**Lebesgue 測度與機率密度函數（pdf）的積分定義**、**連續卻無密度的奇異分布完整構造（$X = \sum B_n 2^{-n}$）**、**函數變換與高維隨機向量分布（Theorem 12.5、Jacobian 變換）**、**獨立性與部分積分（Theorem 20.3）**、**獨立和卷積只要其一有密度即存在密度**，以及**依機率收斂的子序列刻畫（Theorem 20.5）**，最後引出**經驗分布與 Glivenko-Cantelli 定理**（證明留待下一集）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 上週回顧：Borel 集、Lebesgue 測度與可測函數](#1-上週回顧borel-集lebesgue-測度與可測函數)
- [2. 隨機變數生成的 $\sigma$-體 $\sigma(X)$ 與 Theorem 20.1](#2-隨機變數生成的-sigma-體-sigmax-與-theorem-201)
  - [2.1 定義、範例與 CDF 判別法（`20-27`–`20-29`）](#21-定義範例與-cdf-判別法20-2720-29)
  - [2.2 Theorem 20.1 完整證明：Simple Function 逼近（`20-30`–`20-32`）](#22-theorem-201-完整證明simple-function-逼近20-3020-32)
- [3. 分布函數（CDF）、支撐集與機率密度函數（PDF）](#3-分布函數cdf支撐集與機率密度函數pdf)
  - [3.1 CDF 性質、Theorem 14.1 與離散隨機變數（`20-33`–`20-35`）](#31-cdf-性質theorem-141-與離散隨機變數20-3320-35)
  - [3.2 Lebesgue 測度、PDF 定義與「幾乎處處可微」（`20-36`–`20-39`）](#32-lebesgue-測度pdf-定義與幾乎處處可微20-3620-39)
- [4. 連續且嚴格遞增卻沒有 PDF 的奇異分布](#4-連續且嚴格遞增卻沒有-pdf-的奇異分布)
  - [4.1 二進位偏倚展開 $X = \sum_{n=1}^{\infty} B_n 2^{-n}$ 的構造與嚴格遞增性（`20-40`–`20-43`）](#41-二進位偏倚展開-x--sum_n1infty-b_n-2-n-的構造與嚴格遞增性20-4020-43)
  - [4.2 證明導數幾乎處處為 $0$、遞迴式與經驗 CDF 實務啟示（`20-43`–`20-46`）](#42-證明導數幾乎處處為-0遞迴式與經驗-cdf-實務啟示20-4320-46)
- [5. 隨機變數函數、高維分布與 Jacobian 密度變換](#5-隨機變數函數高維分布與-jacobian-密度變換)
  - [5.1 一維函數變換 $g(X)$（`20-47`）](#51-一維函數變換-gx20-47)
  - [5.2 高維 CDF、Theorem 12.5、不連續點與高維 Lebesgue 測度（`20-48`–`20-51`）](#52-高維-cdftheorem-125不連續點與高維-lebesgue-測度20-4820-51)
  - [5.3 高維一對一映射的密度與 Jacobian 行列式（`20-52`）](#53-高維一對一映射的密度與-jacobian-行列式20-52)
- [6. 獨立性、部分積分與卷積密度](#6-獨立性部分積分與卷積密度)
  - [6.1 隨機變數與隨機向量的獨立性（`20-53`–`20-54`）](#61-隨機變數與隨機向量的獨立性20-5320-54)
  - [6.2 Theorem 20.3 部分積分與 $\int g(x)\,dF_X(x)$ 的含義（`20-55`–`20-56`）](#62-theorem-203-部分積分與-int-gxd-f_xx-的含義20-5520-56)
  - [6.3 獨立和的卷積：只要其一有密度，和即有密度（`20-57`–`20-58`）](#63-獨立和的卷積只要其一有密度和即有密度20-5720-58)
- [7. 依機率收斂與子序列刻畫（Theorem 20.5）](#7-依機率收斂與子序列刻畫theorem-205)
- [8. Glivenko-Cantelli 定理導論：經驗 CDF 的一致收斂](#8-glivenko-cantelli-定理導論經驗-cdf-的一致收斂)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 上週回顧：Borel 集、Lebesgue 測度、Borel $\subsetneq$ Lebesgue 可測 | [▶ 00:00](https://youtu.be/22HG7chZwQo?t=0) | 回顧 `4.pdf` `20-1`–`20-26` |
| $\sigma(X)$ 定義、範例與 Theorem 20.1 完整證明 | [▶ 06:10](https://youtu.be/22HG7chZwQo?t=370) | `4.pdf` `20-27`–`20-32` |
| CDF 性質、Theorem 14.1、支撐集、離散分布 | [▶ 35:57](https://youtu.be/22HG7chZwQo?t=2157) | `4.pdf` `20-33`–`20-35` |
| Lebesgue 測度、PDF 定義與等價區間條件、常見連續分布 | [▶ 41:33](https://youtu.be/22HG7chZwQo?t=2493) | `4.pdf` `20-36`–`20-39` |
| 連續嚴格遞增卻無 PDF 之奇異分布與經驗 CDF 實務啟示 | [▶ 51:47](https://youtu.be/22HG7chZwQo?t=3107) | `4.pdf` `20-40`–`20-46` |
| 函數變換 $g(X)$、高維 CDF（Theorem 12.5）與 Jacobian 密度變換 | [▶ 1:14:48](https://youtu.be/22HG7chZwQo?t=4488) | `4.pdf` `20-47`–`20-52` |
| 獨立性、Theorem 20.3 部分積分與獨立和卷積（Fubini） | [▶ 1:30:40](https://youtu.be/22HG7chZwQo?t=5440) | `4.pdf` `20-53`–`20-58` |
| 依機率收斂與子序列幾乎處處收斂（Theorem 20.5、Observations） | [▶ 1:50:08](https://youtu.be/22HG7chZwQo?t=6608) | `4.pdf` `20-59`–`20-61` |
| Glivenko-Cantelli 定理導論（經驗 CDF 與逐點 vs. 一致收斂反例） | [▶ 2:01:57](https://youtu.be/22HG7chZwQo?t=7317) | `4.pdf` `20-62`–`20-63`, `20-69` |

---

## 1. 上週回顧：Borel 集、Lebesgue 測度與可測函數

[▶ 00:00](https://youtu.be/22HG7chZwQo?t=0)

【口頭】先釐清上一集介紹的幾個核心測度論觀念：
1. **Borel 集（Borel set / Borel $\sigma$-algebra）$\mathcal{B}$**：由實數線上的區間出發，透過可數次聯集、交集與補集運算所能生成的所有集合構成的 $\sigma$-體。只要定義好區間的測度（例如 Lebesgue 測度 $\lambda([a, b]) = b - a$，或由非遞減函數 $F$ 定義機率測度 $F(b) - F(a)$），透過可數可加性公設，所有 Borel 集的測度便自然確定。
2. **Borel 集與 Lebesgue 可測集的包含關係** [▶ 03:04](https://youtu.be/22HG7chZwQo?t=184)：每一個 Borel 集都是 Lebesgue 可測的（Lebesgue measurable），但**存在 Lebesgue 可測卻不是 Borel 集的集合**（即 Borel $\sigma$-體嚴格小於 Lebesgue 可測集族）；對工程機率而言，Borel $\sigma$-體已完全足夠。
3. **隨機變數是 $\mathcal{F}/\mathcal{B}$-可測函數（常簡稱 $\mathcal{F}$-measurable）**：$X : \left(\Omega, \mathcal{F}\right) \to \left(\mathbb{R}, \mathcal{B}\right)$ 須滿足對任意 Borel 集 $H \in \mathcal{B}$，逆像 $\left\{\omega \in \Omega : X\left(\omega\right) \in H\right\} \in \mathcal{F}$，保證機率可量測。

---

## 2. 隨機變數生成的 $\sigma$-體 $\sigma(X)$ 與 Theorem 20.1

[▶ 06:10](https://youtu.be/22HG7chZwQo?t=370)（`4.pdf` `20-27`–`20-32`）

### 2.1 定義、範例與 CDF 判別法（`20-27`–`20-29`）

【口頭】若擲骰子（$\Omega = \{1, \dots, 6\}$），事件空間最大可取冪集合（$2^6 = 64$ 個集合）；但若隨機變數 $X$ 只關心點數奇偶（奇數映到 $1$、偶數映到 $-1$），並不需要那麼大的事件空間，只需包含 $\{\emptyset, \{1,3,5\}, \{2,4,6\}, \Omega\}$ 就夠讓 $X$ 成為合法隨機變數。

#### 定義：由 $X$ 生成的 $\sigma$-體 $\sigma\left(X\right)$（`20-27`）

使隨機變數（或隨機向量）$X$ 成為機率可測函數的**最小 $\sigma$-體**，稱為由 $X$ 生成的 $\sigma$-體（$\sigma$-field generated by $X$），記為 $\sigma\left(X\right)$。

#### Theorem 20.1（`20-27`）

設 $\mathbf{X} = \left(X_1, \dots, X_k\right)$ 為 $k$ 維隨機向量：
1. $\sigma\left(\mathbf{X}\right) = \sigma\left(X_1, \dots, X_k\right)$ **恰由所有形如** $\left\{\omega \in \Omega : \mathbf{X}\left(\omega\right) \in H\right\}$（$H \in \mathcal{B}^k$）的集合組成。
2. 隨機變數 $Y$ 是 **$\sigma\left(\mathbf{X}\right)$-可測（$\sigma(\mathbf{X})$-measurable）**，**若且唯若**存在一個 $\mathcal{B}^k/\mathcal{B}$-可測函數 $f : \mathbb{R}^k \to \mathbb{R}$ 使得對所有 $\omega \in \Omega$ 均有
   $$
   Y\left(\omega\right) = f\left(X_1\left(\omega\right), \dots, X_k\left(\omega\right)\right).
   $$

【口頭】實務閱讀論文的關鍵直覺 [▶ 29:17](https://youtu.be/22HG7chZwQo?t=1757)：看到論文寫「$Y$ is $\sigma(X)$-measurable」，直接翻譯就是**「$Y$ 百分之百是 $X$ 的確定性函數 $Y = f(X)$」**——只要告訴你 $X$ 的值，$Y$ 的值就完全確定、沒有剩餘隨機性！

#### 檢驗範例（`20-28`–`20-29`）

設 $\Omega = \{a, b, c\}$，函數 $X(a) = X(b) = 1$、$X(c) = -1$：
1. 若 $\mathcal{F} = \left\{\emptyset, \{a\}, \{b, c\}, \{a, b, c\}\right\}$：$X$ **不是**隨機變數，因為 $\left\{\omega : X(\omega) = 1\right\} = \{a, b\} \notin \mathcal{F}$（無法計算 $\Pr[X = 1]$）。
2. 若 $\mathcal{F} = 2^{\Omega}$（共 $2^3 = 8$ 個子集合）：$X$ **是**隨機變數。
3. **快速檢驗法（`20-29`）**：不需檢查所有 Borel 集 $H$，只需檢查所有左半區間逆像（即 **cdf 是否存在**）$\left\{\omega : X(\omega) \le x\right\} \in \mathcal{F}$：
   $$
   \left\{\omega \in \{a, b, c\} : X\left(\omega\right) \le x\right\} =
   \begin{cases}
   \emptyset, & x < -1, \\
   \{c\}, & -1 \le x < 1, \\
   \{a, b, c\}, & x \ge 1.
   \end{cases}
   $$
   對這些集合取補集、聯集與交集即得最小 $\sigma$-體：$\sigma\left(X\right) = \left\{\emptyset, \{c\}, \{a, b\}, \{a, b, c\}\right\}$。
   （為何檢查 $(-\infty, x]$ 就夠？因所有區間 $(a, b] = (-\infty, b] \setminus (-\infty, a]$，而任何 Borel 集都由區間經可數集合運算生成。）

---

### 2.2 Theorem 20.1 完整證明：Simple Function 逼近（`20-30`–`20-32`）

[▶ 19:58](https://youtu.be/22HG7chZwQo?t=1198)

一般定義：函數 $f : \left(\Omega, \mathcal{F}\right) \to \left(\Theta, \mathcal{G}\right)$ 稱為 **$\mathcal{F}/\mathcal{G}$-可測**，若對所有 $G \in \mathcal{G}$ 有 $\left\{\omega \in \Omega : f\left(\omega\right) \in G\right\} \in \mathcal{F}$。

#### 證明（1）：$\sigma\left(\mathbf{X}\right) = \mathcal{S} \equiv \left\{A_H : H \in \mathcal{B}^k\right\}$（`20-30`）
記 $A_H \equiv \left\{\omega \in \Omega : \mathbf{X}\left(\omega\right) \in H\right\}$。
- 因 $\mathbf{X}$ 必須對 $\sigma(\mathbf{X})$ 可測，每個 $A_H$ 必屬於 $\sigma(\mathbf{X})$，故 $\mathcal{S} \subset \sigma(\mathbf{X})$。
- 又 $\sigma(\mathbf{X})$ 是使 $\mathbf{X}$ 可測的**最小** $\sigma$-體，只要驗證 $\mathcal{S}$ 本身是 $\sigma$-體即證得 $\mathcal{S} = \sigma(\mathbf{X})$：
  1. $H = \emptyset \implies A_\emptyset = \emptyset \in \mathcal{S}$；$H = \mathbb{R}^k \implies A_{\mathbb{R}^k} = \Omega \in \mathcal{S}$。
  2. 補集封閉（由函數單值映射性質）：$A_H^c = A_{H^c} \in \mathcal{S}$。
  3. 可數聯集封閉：$\bigcup_{i=1}^{\infty} A_{H_i} = A_{\bigcup_{i=1}^{\infty} H_i} \in \mathcal{S}$。$\blacksquare$

#### 證明（2）：$Y$ 為 $\sigma\left(\mathbf{X}\right)$-可測 $\iff Y = f\left(\mathbf{X}\right)$（`20-31`–`20-32`）
- **充分性（$\Leftarrow$）**：若存在 $\mathcal{B}^k/\mathcal{B}$-可測函數 $f$ 使 $Y = f(\mathbf{X})$，則對任意 $G \in \mathcal{B}$，令 $H \equiv \left\{\mathbf{x} \in \mathbb{R}^k : f(\mathbf{x}) \in G\right\} \in \mathcal{B}^k$，故
  $$
  \left\{\omega \in \Omega : Y\left(\omega\right) \in G\right\} = \left\{\omega \in \Omega : f\left(\mathbf{X}\left(\omega\right)\right) \in G\right\} = \left\{\omega \in \Omega : \mathbf{X}\left(\omega\right) \in H\right\} \in \sigma\left(\mathbf{X}\right),
  $$
  即 $Y$ 為 $\sigma(\mathbf{X})$-可測（合法隨機變數）。
- **必要性（$\Rightarrow$，分兩步：先簡單隨機變數、再取極限）**：
  1. **設 $Y$ 為簡單隨機變數（simple random variable）**：僅取有限個相異實數值 $y_1, \dots, y_m$。
     由（1），各水平集 $A_i = \left\{\omega : Y(\omega) = y_i\right\} \in \sigma(\mathbf{X}) = \mathcal{S}$，故存在 $H_i \in \mathcal{B}^k$ 使 $A_i = \left\{\omega : \mathbf{X}(\omega) \in H_i\right\}$。
     定義 $f\left(\mathbf{x}\right) \equiv \sum_{i=1}^{m} y_i \mathbf{1}\left(\mathbf{x}; H_i\right)$。
     - 對任意 $G \in \mathcal{B}$，$\left\{\mathbf{x} : f(\mathbf{x}) \in G\right\}$ 為若干 $H_i$（與其補集）的有限運算，故屬於 $\mathcal{B}^k$，$f$ 為 $\mathcal{B}^k/\mathcal{B}$-可測。
     - 因 $A_1, \dots, A_m$ 兩兩互斥，對每個 $\omega \in \Omega$，$\mathbf{X}(\omega)$ 恰落於唯一一個 $H_i$，故 $f\left(\mathbf{X}(\omega)\right) = y_i = Y(\omega)$！
  2. **設 $Y$ 為一般 $\sigma(\mathbf{X})$-可測隨機變數（`20-32`）**：
     由 **Theorem 13.5a**（Lec04 已證：切割值域 $Y$ 軸為 $2^{-n}$ 格點），存在一串 $\sigma(\mathbf{X})$-可測簡單隨機變數 $Y_n$ 使得對每個 $\omega \in \Omega$ 均有 $Y_n\left(\omega\right) \to Y\left(\omega\right)$。
     由步驟 1，對每個 $n$ 存在 $\mathcal{B}^k/\mathcal{B}$-可測函數 $f_n$ 使 $Y_n(\omega) = f_n(\mathbf{X}(\omega))$。
     定義
     $$
     g\left(\mathbf{x}\right) \equiv \limsup_{n \to \infty} f_n\left(\mathbf{x}\right) = \inf_{n \ge 1} \sup_{q \ge n} f_q\left(\mathbf{x}\right).
     $$
     因 $\sigma$-體對可數交聯封閉，可測函數列的上極限仍為可測函數（Theorem 13.4），且對所有 $\omega \in \Omega$，因 $Y_n(\omega) \to Y(\omega) \in \mathbb{R}$，故 $g(\mathbf{X}(\omega)) = Y(\omega)$ 恆為有限實數。若要嚴格確保函數值域為實數 $\mathbb{R}$（防止在值域 $\mathbf{X}(\Omega)$ 之外的 $\mathbf{x}$ 處出現 $\pm\infty$），只需令 $f(\mathbf{x}) \equiv g(\mathbf{x})\mathbf{1}\left(\mathbf{x}; \left\{\mathbf{x}' : |g(\mathbf{x}')| < \infty\right\}\right)$（亦即在 $\pm\infty$ 處改定義為 $0$），則 $f : \mathbb{R}^k \to \mathbb{R}$ 仍為 $\mathcal{B}^k/\mathcal{B}$-可測且對所有 $\omega \in \Omega$ 均有
     $$
     f\left(\mathbf{X}\left(\omega\right)\right) = \limsup_{n \to \infty} f_n\left(\mathbf{X}\left(\omega\right)\right) = \limsup_{n \to \infty} Y_n\left(\omega\right) = Y\left(\omega\right). \qquad \blacksquare
     $$

---

## 3. 分布函數（CDF）、支撐集與機率密度函數（PDF）

[▶ 35:57](https://youtu.be/22HG7chZwQo?t=2157)（`4.pdf` `20-33`–`20-39`）

### 3.1 CDF 性質、Theorem 14.1 與離散隨機變數（`20-33`–`20-35`）

#### 定義：分布函數（Distribution Function / CDF）

$F_X\left(x\right) \equiv \Pr\left[X \le x\right]$，恆具備三條性質：
1. **非遞減（non-decreasing）**；
2. **右連續（right-continuous）**（因定義採用「$\le x$」）；
3. **不連續點至多可數個**：因 $F_X(-\infty) = 0$、$F_X(+\infty) = 1$ 且非遞減，所有跳躍高度總和至多為 $1$。標準證法為：對每個正整數 $m$，跳躍高度 $\ge 1/m$ 的點至多 $m$ 個，對 $m = 1, 2, \dots$ 取可數聯集即得所有不連續點至多可數（【口頭】老師課堂上以分層方式說明：跳躍超過 $1/2$ 的至多 $2$ 個、介於 $(1/3, 1/2]$ 的至多 $3$ 個、介於 $(1/4, 1/3]$ 的至多 $4$ 個……逐層編號即可數）。

#### Theorem 14.1（CDF 的存在性里程碑，`20-33`–`20-34`）

若實函數 $F\left(\cdot\right)$ 滿足非遞減、右連續、$\lim_{x \downarrow -\infty} F(x) = 0$ 與 $\lim_{x \uparrow \infty} F(x) = 1$，則**存在**一個機率空間與其上的隨機變數，使得該隨機變數的 cdf 恰好為 $F\left(\cdot\right)$。

- **意義**：這就是為何大學部機率可以直接用 cdf 定義隨機變數而免去每次明寫 $(\Omega, \mathcal{F}, P)$。但需注意 **Theorem 14.1 只保證「存在性」而不保證「唯一性」**（多個不同機率空間可導出相同 cdf）。

#### 支撐集（Support）與離散隨機變數（`20-34`–`20-35`）
- **支撐集**：滿足 $\Pr\left[X \in H\right] = 1$ 的 **Borel 集 $H$**（必為 Borel 集才可量機率）。
- **離散隨機變數**：支撐集為離散（可數）集合者（例如 $\{-3, -1, 1, 3\} = [-3,-3]\cup[-1,-1]\cup[1,1]\cup[3,3]$ 必為 Borel 集）。講義列舉二項分布（可取 $\Omega = \{0, 1, \dots, n\}, \mathcal{F} = 2^\Omega, X(\omega) = \omega$）與 Poisson 分布。

---

### 3.2 Lebesgue 測度、PDF 定義與「幾乎處處可微」（`20-36`–`20-39`）

[▶ 41:33](https://youtu.be/22HG7chZwQo?t=2493)

#### 定義：一維 Lebesgue 測度 $\lambda$ 與機率密度函數（PDF）（`20-36`）

- **Lebesgue 測度（在 $\mathcal{B}$ 上）**：對任意可表為互斥區間可數聯集的 $A = \bigcup_{i=1}^{\infty} I_i \in \mathcal{B}$，$\lambda\left(A\right) = \sum_{i=1}^{\infty} \lambda\left(I_i\right)$，其中區間長度 $\lambda(I) =$ 右端點減左端點。
- **機率密度函數（pdf）**：若存在非負 $\mathcal{B}$-可測函數 $f$，使對**每一個 Borel 集** $A \in \mathcal{B}$ 滿足
  $$
  \Pr\left[X \in A\right] = \int_{A} f\left(x\right)\lambda\left(dx\right) = \int_{A} f\left(x\right)\, dx,
  $$
  則稱 $X$ 相對於 Lebesgue 測度具有密度 $f$。（**重點**：密度是以「積分還原機率」定義，**不是**以「對 cdf 微分」定義！）
- **唯一性（至多差一個零測度集）**：若 $\lambda\left(\left\{x \in \mathbb{R} : f(x) \ne g(x)\right\}\right) = 0$，則 $f$ 與 $g$ 都是同一個隨機變數的合法密度。

#### 可檢驗的等價條件與微分關係（`20-37`–`20-39`）

驗證所有 Borel 集太困難，幸好只需驗證所有區間即可：

$$
\Pr\left[X \in A\right] = \int_{A} f\left(x\right)\, dx \quad \forall\, A \in \mathcal{B}
\iff
F_X\left(b\right) - F_X\left(a\right) = \int_{a}^{b} f\left(x\right)\, dx \quad \forall\, a, b \in \mathbb{R}.
$$

四條必須分辨清楚的微分事實（`20-37`）：
1. 任何非遞減函數 $F_X(x)$ 都**幾乎處處可微**（differentiable everywhere except on a set of Lebesgue measure zero）。
2. **$F_X$ 幾乎處處可微 $\not\Rightarrow$ 必存在密度 $f$**（微分後再積分未必還原自身——見下一節奇異分布！）。
3. **若密度 $f$ 存在**：則 $F_X'\left(x\right) = f\left(x\right)$ 除了一個 Lebesgue 測度為 $0$ 的集合外處處成立（例如指數分布在 $x=0$、均勻分布在 $x=a, b$ 因密度有跳躍點，該處導數與密度未必一致，但零測度集不影響積分）。
4. **若密度 $f$ 存在且處處連續**（例如常態分布）：則對**每一個** $x \in \mathbb{R}$ 恆有 $F_X'\left(x\right) = f\left(x\right)$，毫無例外！

---

## 4. 連續且嚴格遞增卻沒有 PDF 的奇異分布

[▶ 51:47](https://youtu.be/22HG7chZwQo?t=3107)（`4.pdf` `20-40`–`20-46`）

能否構造一個隨機變數，它的 cdf **處處連續**（沒有任何點質量 jump），甚至在支撐集 $\left[0, 1\right)$ 上**嚴格遞增**（$F(b) - F(a) > 0\ \forall b > a$），卻**不存在任何 pdf**（導數幾乎處處為 $0$）？答案是肯定的！

### 4.1 二進位偏倚展開 $X = \sum_{n=1}^{\infty} B_n 2^{-n}$ 的構造與嚴格遞增性（`20-40`–`20-43`）

設 $\left\{B_i\right\}_{i=1}^{\infty}$ 為 i.i.d. 二元隨機變數，$\Pr\left[B_n = 0\right] = p$、$\Pr\left[B_n = 1\right] = 1 - p$，其中 **$p \in \left(0, \frac{1}{2}\right)$**（關鍵：偏倚，$p \ne 1/2$；若 $p = 1/2$ 則是 $[0, 1)$ 均勻分布，有 pdf $= 1$）。定義

$$
X = \sum_{n=1}^{\infty} B_n 2^{-n} \in \left[0, 1\right).
$$

1. **求閉式 CDF（`20-40`）**：對任意 $x = .b_1 b_2 b_3 \cdots \in \left[0, 1\right)$（$b_j \in \{0, 1\}$），依第一個小於 $b_k$ 的位元做互斥拆解（$B_k < b_k$ 僅當 $b_k = 1$ 且 $B_k = 0$，機率為 $b_k p$；而 $\Pr[B_\ell = b_\ell] = (1 - 2p)b_\ell + p$）：
   $$
   \begin{aligned}
   F_X\left(x\right) = \Pr\left[X \le x\right]
   &= \Pr\left[B_1 < b_1\right] + \Pr\left[B_1 = b_1\right]\Pr\left[B_2 < b_2\right] + \cdots \\
   &= \sum_{k=1}^{\infty} b_k p \prod_{\ell=1}^{k-1} \left[\left(1 - 2p\right)b_\ell + p\right] \qquad \left(\text{約定空積 } \prod_{\ell=1}^{0} = 1\right).
   \end{aligned}
   $$

2. **證明嚴格遞增：$F_X\left(\hat{x}\right) > F_X\left(x\right)$（$\forall \hat{x} > x \in [0, 1)$，`20-41`–`20-43`）**：
   - 取 $\hat{x} - x = .\bar{b}_1 \bar{b}_2 \cdots$ 中第一個出現 $1$ 的位數 $j$，則 $\hat{x} \ge x + 2^{-j} > x$。
   - 在 $\{b_0 = 1, b_1, \dots, b_j\}$ 中取最大的 $i$ 使 $b_i = 0$（因 $x < \hat{x} < 1$，不會全為 $1$，故 $i$ 必存在）。則 $b_i b_{i+1}\cdots b_j = 011\cdots 1$（或 $i=j$ 時為 $0$），而進位後的 $\tilde{x} \equiv x + 2^{-j} = .\tilde{b}_1\tilde{b}_2\cdots$ 恰為 $\tilde{b}_i \tilde{b}_{i+1}\cdots \tilde{b}_j = 100\cdots 0$（或 $1$），其餘 $k < i$ 與 $k > j$ 位元皆與 $x$ 完全相同！
   - 代入 $F_X(\hat{x}) - F_X(x) \ge F_X(x + 2^{-j}) - F_X(x)$：前 $i-1$ 項抵消、提出共同前綴乘積 $\prod_{\ell=1}^{i-1}\left[(1-2p)b_\ell + p\right] > 0$，並把 $k = i \dots j$ 與 $k \ge j+1$ 分開化簡（利用等比和 $p - \sum_{k=0}^{j-i-1} p^2(1-p)^k = p(1-p)^{j-i}$），得（`20-42`）：
     $$
     F_X\left(\hat{x}\right) - F_X\left(x\right)
     \ge \left(\prod_{\ell=1}^{i-1}\left[\left(1 - 2p\right)b_\ell + p\right]\right)
     \left\{ p\left(1 - p\right)^{j-i} + S \cdot \left[\left(1 - p\right)p^{j-i} - p\left(1 - p\right)^{j-i}\right] \right\},
     $$
     其中 $S \equiv \sum_{k=j+1}^{\infty} b_k p \prod_{\ell=j+1}^{k-1}\left[(1-2p)b_\ell + p\right] = F_X(.b_{j+1}b_{j+2}\cdots) \in \left[0, 1\right]$。改寫大括號為
     $$
     \left(1 - S\right) p\left(1 - p\right)^{j-i} + S \left(1 - p\right) p^{j-i} > 0
     $$
     （兩個嚴格正數的凸組合必嚴格為正！），故 $F_X$ 在 $\left[0, 1\right)$ 上嚴格遞增！

3. **證明處處連續（無跳躍點，`20-43`）**：對任意 $x = .b_1 b_2 \cdots \in [0, 1)$，
   $$
   \Pr\left[X = x\right] = \prod_{i=1}^{\infty} \left[\left(1 - 2p\right)b_i + p\right] \le \prod_{i=1}^{\infty} \max\left(p, 1 - p\right) = 0,
   $$
   故 $F_X$ 在 $\left[0, 1\right)$ 上處處連續。

---

### 4.2 證明導數幾乎處處為 $0$、遞迴式與經驗 CDF 實務啟示（`20-43`–`20-46`）

引用實分析兩條定理（`20-43`–`20-44`）：
- **Theorem 31.2**：非遞減函數幾乎處處（almost everywhere，即除零 Lebesgue 測度集外）可微，且導數非負（$F_X'(x) \ge 0$）。
- **Theorem 31.3**：若非負可積函數 $f$ 滿足 $F(x) = \int_{-\infty}^{x} f(t)\,dt$，則 $F'(x) = f(x)$ 幾乎處處成立。

**反證法證明 $F_X'(x) = 0$ 在所有可微點成立（`20-45`）**：
- 假設在某可微點 $x \in [0, 1)$ 有 $F_X'\left(x\right) = c > 0$。取 $k_n = \lfloor x 2^n \rfloor$（使 $k_n 2^{-n} = \sum_{i=1}^{n} u_i 2^{-i} \le x < (k_n + 1)2^{-n}$），定義區間機率
  $$
  a_n \equiv F_X\left(\left(k_n + 1\right)2^{-n}\right) - F_X\left(k_n 2^{-n}\right)
  = \Pr\left[k_n 2^{-n} \le X < \left(k_n + 1\right)2^{-n}\right]
  = \prod_{i=1}^{n} \left[\left(1 - 2p\right)u_i + p\right].
  $$
- 因為 $F_X$ 在 $x$ 可微且 $x \in \left[k_n 2^{-n}, (k_n+1)2^{-n}\right)$，故 $\lim_{n \to \infty} \frac{a_n}{2^{-n}} = F_X'\left(x\right) = c > 0$，兩相鄰項相除必得
  $$
  \lim_{n \to \infty} \frac{a_{n+1}}{a_n} = \frac{1}{2}.
  $$
- 然而直接計算比值卻是 $\frac{a_{n+1}}{a_n} = \left(1 - 2p\right) u_{n+1} + p \in \left\{p,\, 1 - p\right\}$！因 $p \in (0, 1/2)$，$p \ne 1/2$ 且 $1 - p \ne 1/2$，此數列絕不可能收斂到 $1/2$——**矛盾**！
- 因此在所有可微點皆有 $F_X'\left(x\right) = 0$。若存在 pdf $f$，由 Theorem 31.3 必有 $f(x) = 0$ 幾乎處處成立，導致 $\int_{-\infty}^{x} f(y)\,dy = 0 < F_X(x)$，矛盾！故 $F_X$ **不存在 pdf**。$\blacksquare$

**遞迴式（`20-46`）**：依第一位元是 $0$ 或 $1$ 可得自相似遞迴式：
$$
F_X\left(x\right) =
\begin{cases}
p F_X\left(2x\right), & 0 \le x \le \frac{1}{2}, \\
p + \left(1 - p\right) F_X\left(2x - 1\right), & \frac{1}{2} \le x \le 1,
\end{cases}
$$
由此可得 $F_X(1/2) = p$、$F_X(1/4) = p^2$、$F_X(3/4) = p + (1-p)p$ 等值並作圖。

【口頭】**重要實驗啟示：為何實務上應畫經驗 CDF（Empirical CDF）而非直方圖 PDF？** [▶ 1:11:46](https://youtu.be/22HG7chZwQo?t=4306)
做實驗量測分布時，估計 PDF（長條圖）每個區間都需要數百點、總計動輒數千點才準確；但畫經驗 CDF（$n$ 筆樣本按大小排序，每遇到一筆跳高 $1/n$），通常只需 $100$–$200$ 筆樣本就能描出相當準確的曲線，且後續第 6 集將看到可以直接從 CDF 求期望值與動差，完全不需經過 PDF。

---

## 5. 隨機變數函數、高維分布與 Jacobian 密度變換

[▶ 1:14:48](https://youtu.be/22HG7chZwQo?t=4488)（`4.pdf` `20-47`–`20-52`）

### 5.1 一維函數變換 $g(X)$（`20-47`）

- 若 $g\left(\cdot\right)$ 嚴格遞增且反函數 $T = g^{-1}$ 存在，則 $F_{g(X)}\left(x\right) = \Pr\left[X \le T(x)\right] = F_X\left(T(x)\right)$；若 $F_X$ 具連續密度 $f$ 且 $T$ 可微，則 $g(X)$ 的 pdf 為 $f\left(T(x)\right) T'\left(x\right)$。
- 對一般可測函數 $g$（未必可逆）：$F_{g(X)}\left(x\right) = \Pr\left[X \in G_x\right]$，其中 $G_x = \left\{r \in \mathbb{R} : g(r) \le x\right\} \in \mathcal{B}$。**一律先求 CDF**，再檢查其導數是否連續以決定 PDF。

---

### 5.2 高維 CDF、Theorem 12.5、不連續點與高維 Lebesgue 測度（`20-48`–`20-51`）

[▶ 1:16:51](https://youtu.be/22HG7chZwQo?t=4611)

通訊中的多天線（MIMO）系統需要 $k$ 維隨機向量 $\mathbf{X} = \left(X_1, \dots, X_k\right)$，其**聯合 CDF** 定義為

$$
F_{\mathbf{X}}\left(\mathbf{x}\right) = \Pr\left[X_1 \le x_1 \wedge X_2 \le x_2 \wedge \cdots \wedge X_k \le x_k\right].
$$

#### Theorem 12.5（高維版 Theorem 14.1，合法 $k$ 維 CDF 的充要條件，`20-49`）

函數 $F : \mathbb{R}^k \to \mathbb{R}$ 對應唯一機率測度，若滿足：
1. **上方連續（continuous from above）**：對所有 $\mathbf{x} \in \mathbb{R}^k$ 與各分量 $y_i > 0$，$\lim_{h \downarrow 0} F\left(x_1 + h y_1, \dots, x_k + h y_k\right) = F\left(x_1, \dots, x_k\right)$（推廣一維右連續）。
2. **有界長方體（bounded rectangle）增量非負**：對任意 $\mathbf{a} \le \mathbf{b}$（逐分量 $a_i \le b_i$），
   $$
   F\left(\Delta A\right) = \sum_{\forall i,\, x_i \in \{a_i, b_i\}} \left(-1\right)^{s\left(\mathbf{x}\right)} F\left(\mathbf{x}\right) \ge 0,
   $$
   其中 $s(\mathbf{x})$ 為 $\mathbf{x}$ 中取下界 $a_i$ 的分量個數（例如二維即排容原理：$F(b_1, b_2) - F(b_1, a_2) - F(a_1, b_2) + F(a_1, a_2) \ge 0$，推廣一維非遞減性）。
3. **邊界極限**：對任意正方向向量 $\mathbf{y}$（$y_i > 0$），$\lim_{h \downarrow -\infty} F(h\mathbf{y}) = 0$ 且 $\lim_{h \uparrow \infty} F(h\mathbf{y}) = 1$。

#### 一維 vs. 高維 CDF 不連續點的關鍵差異（`20-50`）
- **差異**：一維 CDF 至多有**可數個**不連續點；但二維以上 CDF 可有**不可數個**不連續點！（例如所有機率集中在直線 $X_1 + X_2 = 0$ 上，整條直線都是 CDF 跳躍的牆壁。）
- **共通點**：無論幾維，具有**正點質量（positive probability mass）**的不連續點永遠至多**可數個**（理由同 1D：質量 $> 1/m$ 者至多 $m$ 個）。

#### 高維 Lebesgue 測度、支撐集與密度（`20-51`）
- $k$ 維 Lebesgue 測度定義在互斥有界長方體可數聯集 $A = \bigcup_{i=1}^{\infty} \Delta_i \in \mathcal{B}^k$ 上：$\lambda(A) = \sum_{i=1}^{\infty} \lambda(\Delta_i)$，其中 $\lambda(\Delta) = \prod_{j=1}^{k} (b_j - a_j)$（面積／體積）。
- 支撐集為滿足 $\Pr[\mathbf{X} \in H] = 1$ 的 $H \in \mathcal{B}^k$；離散向量指有可數支撐集；密度 $f$ 滿足 $\Pr[\mathbf{X} \in A] = \int_A f(\mathbf{x})\,d\mathbf{x}\ \forall A \in \mathcal{B}^k$。

---

### 5.3 高維一對一映射的密度與 Jacobian 行列式（`20-52`）

[▶ 1:27:06](https://youtu.be/22HG7chZwQo?t=5226)

設 $\mathbf{X}$ 具密度 $f$ 與開支撐集 $V \subset \mathbb{R}^k$，映射 $\mathbf{g} : V \to U$（$U$ 亦為**開集合**，老師強調取開集是為了保證每點都能做雙側偏微分！）為一對一滿射，且 $\mathbf{g}$ 與反函數 $\mathbf{T} = \mathbf{g}^{-1}$ 均連續可微（$C^1$），其 **Jacobian 行列式**在所有 $\mathbf{x} \in U$ 處不為零：

$$
J\left(\mathbf{x}\right) = \det\left[\frac{\partial T_i}{\partial x_j}\right]_{k \times k} \ne 0 \quad \forall\, \mathbf{x} \in U,
$$

則 $\mathbf{g}\left(\mathbf{X}\right)$ 具有密度 $f\left(\mathbf{T}\left(\mathbf{x}\right)\right)\left|J\left(\mathbf{x}\right)\right|$。

---

## 6. 獨立性、部分積分與卷積密度

[▶ 1:30:40](https://youtu.be/22HG7chZwQo?t=5440)（`4.pdf` `20-53`–`20-58`）

### 6.1 隨機變數與隨機向量的獨立性（`20-53`–`20-54`）

- **隨機變數獨立**：$X_1, \dots, X_k$ 獨立，定義為對**所有一維（linear）Borel 集** $H_j \in \mathcal{B}$ 滿足
  $$
  \Pr\left[X_1 \in H_1 \wedge \cdots \wedge X_k \in H_k\right] = \Pr\left[X_1 \in H_1\right]\cdots\Pr\left[X_k \in H_k\right].
  $$
  **等價判準**（只需驗 CDF！）：若且唯若對所有實數 $x_j$ 滿足 $\Pr\left[X_1 \le x_1 \wedge \cdots \wedge X_k \le x_k\right] = \prod_{j=1}^{k} \Pr\left[X_j \le x_j\right]$。
- **隨機向量獨立（`20-54`）**：推廣至維度未必相同的向量 $\mathbf{X}_1, \dots, \mathbf{X}_u$（對所有相應維度 Borel 集 $H_j$ 乘積分解），同樣等價於對所有實向量 $\mathbf{x}_j$ 的聯合 CDF 乘積分解（其中向量不等式 $\mathbf{X}_j \le \mathbf{x}_j$ 按逐分量定義，對應左下有界長方體區域）。

---

### 6.2 Theorem 20.3 部分積分與 $\int g(x)\,dF_X(x)$ 的含義（`20-55`–`20-56`）

[▶ 1:35:50](https://youtu.be/22HG7chZwQo?t=5750)

#### Theorem 20.3（獨立隨機向量的部分積分）

若 $X$ 與 $Y$ 獨立，對任意二維 Borel 集 $B$：

$$
\Pr\left[\left(X, Y\right) \in B\right] = \int_{\mathcal{X}} \Pr\left[\left(x, Y\right) \in B\right]\, dF_X\left(x\right),
$$

其中 $\mathcal{X}$ 為 $X$ 的支撐集（必為 Borel 集）。

- 【口頭】**深入解釋 $\int_{A} g(x)\,dF_X(x)$ 的嚴格意義** [▶ 1:36:53](https://youtu.be/22HG7chZwQo?t=5813)：$A \in \mathcal{B}$ 可拆為互斥有界長方體聯集 $\bigcup \Delta_i$，可測函數 $g$ 可由簡單函數逼近，每塊長方體 $\Delta_i$ 的測度即以 $F_X(\Delta_i)$（排容增量）量測；若 $X$ 有密度則自然退化為 $\int_A g(x) f_X(x)\,dx$。
- **範例（指數分布比值，`20-55`）**：設 $X \sim \operatorname{Exp}(\alpha)$、$Y \sim \operatorname{Exp}(\beta)$ 獨立，則對 $z > 0$：
  $$
  \Pr\left[\frac{Y}{X} \ge z\right]
  = \int_{0}^{\infty} \Pr\left[Y \ge xz\right] \alpha e^{-\alpha x}\, dx
  = \int_{0}^{\infty} \left(\int_{xz}^{\infty} \beta e^{-\beta y}\, dy\right) \alpha e^{-\alpha x}\, dx
  = \int_{0}^{\infty} \alpha e^{-\left(\alpha + \beta z\right)x}\, dx
  = \frac{\alpha}{\alpha + \beta z}
  $$
  （$z \le 0$ 時恆為 $1$）。
- **相依情形推廣（`20-56`）**：若 $X, Y$ 未必獨立，則積分內換成條件機率：$\Pr\left[(X, Y) \in B\right] = \int_{\mathcal{X}} \Pr\left[(x, Y) \in B \mid X = x\right]\, dF_X(x)$。

---

### 6.3 獨立和的卷積：只要其一有密度，和即有密度（`20-57`–`20-58`）

[▶ 1:41:30](https://youtu.be/22HG7chZwQo?t=6090)

【口頭】通訊系統中，傳送的數位訊號 $X \in \{-1, +1\}$ 是離散的（**沒有密度**），但通道加上獨立的高斯雜訊 $Z$（**有密度**），接收訊號 $X + Z$ 到底有沒有密度？答案是**一定有**！

**證明（`20-57`）**：設 $X$ 與 $Y$ 獨立。由 Theorem 20.3，最一般的和分布 CDF 恆為

$$
F_{X+Y}\left(z\right) = \Pr\left[X + Y \le z\right] = \int_{-\infty}^{\infty} \Pr\left[Y \le z - x\right]\, dF_X\left(x\right) = \int_{-\infty}^{\infty} F_Y\left(z - x\right)\, dF_X\left(x\right).
$$

現在**只假設 $Y$ 有密度 $f_Y$**（完全不假設 $X$ 有密度！）：對固定 $x$，作變數變換 $s = t - x$ 得 $F_Y\left(z - x\right) = \int_{-\infty}^{z - x} f_Y(s)\,ds = \int_{-\infty}^{z} f_Y(t - x)\,dt$。代入後由 **Fubini 定理**（被積函數非負且積分有限，可交換積分順序）：

$$
F_{X+Y}\left(z\right)
= \int_{-\infty}^{\infty} \left(\int_{-\infty}^{z} f_Y\left(t - x\right)\, dt\right) dF_X\left(x\right)
= \int_{-\infty}^{z} \left(\int_{-\infty}^{\infty} f_Y\left(t - x\right)\, dF_X\left(x\right)\right) dt.
$$

對照密度的定義（「存在一個函數，對 $dt$ 從 $-\infty$ 積到 $z$ 還原 $F_{X+Y}(z)$」），括號內函數正是 $Z = X + Y$ 的合法密度：

$$
f_{X+Y}\left(z\right) = \int_{-\infty}^{\infty} f_Y\left(z - x\right)\, dF_X\left(x\right). \qquad \blacksquare
$$

- **若 $X$ 也具有密度 $f_X$（`20-58`）**：上式即為標準**卷積（convolution）**
  $$
  f_{X+Y}\left(z\right) = \int_{-\infty}^{\infty} f_Y\left(z - x\right) f_X\left(x\right)\, dx = \left(f_X * f_Y\right)\left(z\right).
  $$
  （【口頭】老師預告：後面將用卷積與傅立葉轉換／濾波器觀點來證明 Berry-Esseen 定理！）
- **Example 20.5（`20-58`）**：$k$ 個獨立 $\operatorname{Exp}(\alpha)$ 之和，由數學歸納法經卷積得 Erlang 密度 $f_{X_1+\cdots+X_k}(z) = \alpha \frac{(\alpha z)^{k-1}}{(k-1)!} e^{-\alpha z}$（$z \ge 0$）。

---

## 7. 依機率收斂與子序列刻畫（Theorem 20.5）

[▶ 1:50:08](https://youtu.be/22HG7chZwQo?t=6608)（`4.pdf` `20-59`–`20-61`）

回顧：依機率收斂（常記為 $\operatorname{p-lim}_{n \to \infty} X_n = X$）比以機率 $1$ 收斂弱得多，但兩者透過「子序列」有著極為優雅的充要關係：

#### Theorem 20.5（`20-59`–`20-60`）

1. 若 $X_n \to X$ with probability 1，則 $X_n \to X$ in probability。
2. $X_n \to X$ **in probability**，**若且唯若**對 $\left\{X_n\right\}$ 的**每一個子序列** $\left\{X_{n_k}\right\}_{k=1}^{\infty}$，都存在一個**更進一步的子序列** $\left\{X_{n_{k_i}}\right\}_{i=1}^{\infty}$ 使得 $X_{n_{k_i}} \to X$ **with probability 1**（$i \to \infty$）。

**證明（2）**：
- **必要性（$\Rightarrow$，`20-59`–`20-60`）**：設 $X_n \xrightarrow{p} X$，故對任意子序列 $\left\{X_{n_k}\right\}$ 與任意固定 $\varepsilon > 0$，仍有 $\lim_{k \to \infty} \Pr\left[\left|X_{n_k} - X\right| \ge \varepsilon\right] = 0$。
  設 $k_0 = 0$，遞迴挑選嚴格遞增下標 $k_1 < k_2 < \cdots$：
  $$
  k_i \equiv \min\left\{k > k_{i-1} : \Pr\left[\left|X_{n_k} - X\right| \ge \varepsilon\right] < \frac{1}{2^i}\right\}
  $$
  （因機率趨近 $0$，每個 $k_i$ 必存在）。於是 $\sum_{i=1}^{\infty} \Pr\left[\left|X_{n_{k_i}} - X\right| \ge \varepsilon\right] < \sum_{i=1}^{\infty} \frac{1}{2^i} = 1 < \infty$。
  （註：以下**不是逐字稿內容**，為讓與 $\varepsilon$ 無關的單一子序列對所有 $\varepsilon > 0$ 同時成立，嚴格取法可在第 $i$ 步取 $\Pr[|X_{n_k} - X| \ge 2^{-i}] < 2^{-i}$，則對任何 $\varepsilon > 0$ 當 $2^{-i} < \varepsilon$ 時同樣可加和。）由第一 Borel-Cantelli 引理即得 $X_{n_{k_i}} \to X$ with probability 1！
- **充分性（$\Leftarrow$，反證法／逆否命題，`20-60`）**：設 $X_n \not\xrightarrow{p} X$，則存在 $\varepsilon > 0$ 使 $\limsup_{n \to \infty} \Pr\left[\left|X_n - X\right| \ge \varepsilon\right] > 0$，亦即存在子序列 $\left\{n_k\right\}$ 使 $\lim_{k \to \infty} \Pr\left[\left|X_{n_k} - X\right| \ge \varepsilon\right] > 0$。因此 $\left\{X_{n_k}\right\}$ 的任何子序列都不可能依機率收斂到 $X$，更不可能以機率 $1$ 收斂到 $X$（矛盾）！$\blacksquare$

#### 兩條實用性質（Observations，`20-61`）
1. **極限幾乎處處唯一**：若 $X_n \xrightarrow{p} X$ 且 $X_n \xrightarrow{p} Y$，則 $\Pr\left[X = Y\right] = 1$（英文口頭唸作 "$X$ is equal to $Y$ with probability 1"）。
2. **連續映射保依機率收斂**：若 $X_n \xrightarrow{p} X$，則對**任何連續函數** $f$，有 $f\left(X_n\right) \xrightarrow{p} f\left(X\right)$（不連續函數則有反例）。

---

## 8. Glivenko-Cantelli 定理導論：經驗 CDF 的一致收斂

[▶ 2:01:57](https://youtu.be/22HG7chZwQo?t=7317)（`4.pdf` `20-62`–`20-63`, `20-69`）

在工程量測中，如何從 i.i.d. 觀測樣本 $X_1, X_2, \dots, X_n$ 估計未知真實分布 $F(x)$？對每個實數 $x$，定義**經驗分布函數（empirical cdf）**（本身為隨機變數）：

$$
F_n\left(x\right) = \frac{1}{n} \sum_{k=1}^{n} I_{\left(-\infty, x\right]}\left(X_k\right), \qquad
I_{\left(-\infty, x\right]}\left(u\right) =
\begin{cases}
1, & u \le x, \\
0, & u > x.
\end{cases}
$$

- **由強大數法則可得「逐點」收斂**：對每個**固定**的 $x \in \mathbb{R}$，指示變數 $I_{(-\infty, x]}(X_k)$ 為 i.i.d.，期望值即為 $F(x)$，故
  $$
  \Pr\left[\lim_{n \to \infty} \left|F_n\left(x\right) - F\left(x\right)\right| = 0\right] = 1 \qquad \forall\, x \in \mathbb{R}.
  $$
- **更強的整體均勻收斂——Glivenko-Cantelli 定理（`20-63`）**：若先對**所有** $x \in \mathbb{R}$ 取最大誤差 $D_n \equiv \sup_{x \in \mathbb{R}} \left|F_n\left(x\right) - F\left(x\right)\right|$，居然仍有
  $$
  \Pr\left[\lim_{n \to \infty} \sup_{x \in \mathbb{R}} \left|F_n\left(x\right) - F\left(x\right)\right| = 0\right] = 1!
  $$
- **為何這個定理絕非平凡（反例，`20-69`）**：逐點收斂並**不能**推出先取 $\sup$ 再取極限為 $0$！令確定性函數 $f_n(x) = 0$（$x < n$）、$1$（$x \ge n$），則對每個固定 $x \in \mathbb{R}$ 都有 $\lim_{n \to \infty} f_n(x) = 0$，但 $\lim_{n \to \infty} \sup_{x \in \mathbb{R}} f_n(x) = 1 \ne 0$。

Glivenko-Cantelli 定理的完整證明（利用切分 $Y$ 軸的分位數函數）將於下一集（Lec06）講授；其收斂速率則會在 Berry-Esseen 定理之後回頭探討。

---

## 9. 一頁速查表

| 概念／定理 | 敘述／公式 | 關鍵一步與重點 |
|---|---|---|
| **$\sigma(\mathbf{X})$ 與 Theorem 20.1** | $\sigma(\mathbf{X}) = \{\mathbf{X}^{-1}(H) : H \in \mathcal{B}^k\}$；$Y$ 為 $\sigma(\mathbf{X})$-可測 $\iff Y = f(\mathbf{X})$ | 必要性先證簡單函數 $f = \sum y_i \mathbf{1}_{H_i}$，再由 Theorem 13.5a 與 $f = \limsup f_n$ 推至一般函數 |
| **Theorem 14.1 / 12.5** | 合法 1D/高維 CDF 必存在對應機率空間與隨機變數 | 1D：非遞減、右連續、兩端 $0,1$；高維：上方連續、有界長方體排容增量 $F(\Delta A)\ge 0$、邊界 $0,1$ |
| **PDF 定義與微分** | $\Pr[X\in A] = \int_A f\,dx\ \forall A\in\mathcal{B} \iff F_X(b)-F_X(a) = \int_a^b f\,dx$ | 密度由積分定義；$f$ 存在 $\Rightarrow F_X'=f$ a.e.；$f$ 連續 $\Rightarrow F_X'=f$ 處處成立 |
| **奇異分布（無 PDF）** | $X = \sum B_n 2^{-n}$，$p \in (0, \frac{1}{2})$：連續、嚴格遞增但無密度 | $F_X'(x)=c>0 \Rightarrow a_{n+1}/a_n \to 1/2$，但實為 $\{p, 1-p\}$ 矛盾，故 $F_X'=0$ a.e. |
| **高維 Jacobian 變換** | $\mathbf{g}:V\to U$（開集 1-1 $C^1$、$J(\mathbf{x})\ne 0$）$\implies f_{\mathbf{g}(\mathbf{X})}(\mathbf{x}) = f(\mathbf{T}(\mathbf{x}))\lvert J(\mathbf{x})\rvert$ | 開集保證雙側偏微分存在 |
| **獨立性＆部分積分（Thm 20.3）** | Borel 集乘積分解 $\iff$ CDF 乘積分解；$\Pr[(X,Y)\in B] = \int \Pr[(x,Y)\in B]\,dF_X(x)$ | 相依情形將被積項改為條件機率 $\Pr[(x,Y)\in B \mid X=x]$ |
| **獨立和卷積密度** | $X\perp Y$ 且**只要 $Y$ 有密度** $\implies X+Y$ 有密度 $\int f_Y(z-x)\,dF_X(x)$ | $F_Y(z-x)=\int_{-\infty}^z f_Y(t-x)\,dt$＋Fubini 交換積分順序；兩者皆有密度則為 $f_X * f_Y$ |
| **Theorem 20.5（依機率收斂）** | $X_n \xrightarrow{p} X \iff$ 每條子序列都有子子序列 $X_{n_{k_i}} \xrightarrow{\text{a.s.}} X$ | 挑機率 $< 2^{-i}$ 套第一 Borel-Cantelli；反方向用反證法；極限 a.s. 唯一且連續函數保收斂 |
| **Glivenko-Cantelli** | $D_n = \sup_{x\in\mathbb{R}}\lvert F_n(x)-F(x)\rvert \xrightarrow{\text{a.s.}} 0$ | 比逐點 SLLN 更強（反例 $f_n(x)=I_{[n,\infty)}(x)$），證明見下一集 |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Glivenko-Cantelli 定理完整證明與 CDF 三分解（離散／絕對連續／奇異） | **Lec06**（`4.pdf` `20-64`–`20-71` 與 Section 21 `5.pdf`） |
| 經驗 CDF 直接求期望值（不需經過 PDF） | **Lec06**（`5.pdf` `21-5`–`21-6`：互補 CDF 面積等於非負隨機變數期望值） |
| 獨立和卷積與傅立葉轉換觀點 | **Lec08–Lec10**（Section 26 特徵函數）與 **Lec12–Lec13**（Berry-Esseen 濾波器證明） |
| Glivenko-Cantelli 最大偏差 $D_n$ 的收斂速率 | **Lec13–Lec14**（Berry-Esseen 定理與順序統計量） |

---

## 附：本集一句話總結

> **$\sigma(X)$ 刻畫了隨機變數攜帶的全部可測資訊（$Y$ 為 $\sigma(X)$-可測即 $Y=f(X)$），CDF 才是分布的真正核心（涵蓋離散、絕對連續乃至連續無密度的奇異分布），而 Fubini 卷積、Theorem 20.5 的子序列橋樑與 Glivenko-Cantelli 的均勻收斂則把測度論基礎直接連向統計與通訊系統分析。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿與講義皆未記載實際錄影日期。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec05 錄影逐字稿（whisper large-v3-turbo，2:10:19）與講義 `4.pdf`（Section 20，`20-27`–`20-63`, `20-69`）整理。*
