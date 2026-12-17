---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 7
lecture: Lec07
date: 待補
video: https://youtu.be/fkButJ8DG64
notes: '講義 `6.pdf`（Section 22: Sums of Independent Random Variables）`22-1` ～ `22-37`；`7.pdf`（Section 25: Convergence of Distributions）`25-1` ～ `25-7`'
---

# 第 7 集 · Lec07：Etemadi 強大數法則、極大不等式、隨機級數與依分布收斂 [▶ 影片](https://youtu.be/fkButJ8DG64)

← 上一集：[06](06-glivenko-cantelli-expected-values-and-moment-inequalities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-convergence-in-distribution-and-characteristic-functions.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 7 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:17:21，whisper large-v3-turbo）＋ 講義 `6.pdf`（Section 22，`22-1`–`22-37`）、`7.pdf`（Section 25，`25-1`–`25-7`）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【Q&A】` 學生主動提問與回答
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Etemadi」聽成「Etimadi / Etymati / Atimati」，「Chebyshev」聽成「財皮學 / 柴比學有 / 彩皮學 / Tributio / Typecial」，「Borel-Cantelli lemma」聽成「Barrell cantilemma / Barrell Kinellema / First Boreal Cantilemma / Beryl Canary Lemma」，「Monotone Convergence Theorem」聽成「Molotone Convergence Theory」，「Cesàro-mean theorem」聽成「The Serial Mean Theorem」，「Poisson」聽成「頗重 / prozone / prozoned / 伯仲 / 破縱 / Pozones」，「Laplace transform」聽成「Lapartian Form / laboration form / Laplacian form」，「Fatou's lemma」聽成「FATUSHLEMA」，「Kolmogorov」聽成「Komagrov / Comagrove / Comargo / Komargrove / Kumaro / Comarcula」，「Rademacher」聽成「Redmature」，「floor function」聽成「flular / flow / forward / Flower function」，「Taylor」聽成「Tiler」，「Lebesgue」聽成「Lebesque / the best」，「Fourier transform」聽成「Fullier / Folation form」，「封包」聽成「風暴」，「zero mean」聽成「Gio mean / GL mean」，「three-series theorem」聽成「three theory」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集完整講完 **Section 22：Sums of Independent Random Variables** 並正式邁入 **Section 25：Convergence of Distributions（依分布收斂）**。五大主線：(1) **Etemadi 強大數法則（Theorem 22.1）完整 10 頁證明**——僅需「兩兩獨立同分布＋一階動差存在（甚至可為 $\infty$）」，透過**比例截尾（proportional truncation）$Y_k = X_k \mathbf{1}_{[X_k \le k]}$**、**幾何子數列 $u_n = \lfloor \alpha^n \rfloor$**、單調收斂定理與 CCDF 面積公式，把無窮二階動差精巧壓回一階動差；(2) **正規化 Poisson 退化與單邊 Laplace 轉換反演**：證明非負隨機變數的分布被其 MGF 在負半軸尾端（$s < -s_0$）唯一決定，並穿插複習 **Fatou 引理**與 **Lebesgue 控制收斂定理**；(3) **兩大極大不等式**：**Kolmogorov 極大不等式（Theorem 22.4）**與 **Etemadi 極大不等式（Theorem 22.5）**，共同核心都是「首次超過門檻的互斥事件切割 $A_k$ ＋ 切開 $S_n - S_k$ 利用獨立性」；(4) **不除以 $n$ 的隨機級數 $\sum_{k=1}^{\infty} X_k$ 收斂理論**：Kolmogorov 0-1 律、有限變異數和定理（Theorem 22.6，Rademacher 級數）、獨立級數「依機率收斂 $\iff$ 幾乎必然收斂」（Theorem 22.7），以及 **Kolmogorov 三級數定理（Theorem 22.8）**；(5) **Section 25 開場**：依分布收斂（$F_n \Rightarrow F$，只看連續點）、模糊收斂（vague convergence）、二項分布之 Poisson 逼近（Theorem 23.2），以及以計數測度定義的 **modulo 1 均勻分布（Theorem 25.1，亂數產生器基礎）**。

---

## 目錄

- [0. 本集導覽與結構](#0-本集導覽與結構)
- [1. Etemadi 兩兩獨立強大數法則（`22-1`–`22-12`）](#1-etemadi-兩兩獨立強大數法則22-122-12)
  - [1.1 有限期望值版 Theorem 22.1 完整推導（`22-1`–`22-10`）](#11-有限期望值版-theorem-221-完整推導22-122-10)
  - [1.2 延伸至無窮期望值（`22-11`–`22-12`）](#12-延伸至無窮期望值22-1122-12)
- [2. 正規化 Poisson 退化與單邊 Laplace 轉換反演（`22-13`–`22-18`）](#2-正規化-poisson-退化與單邊-laplace-轉換反演22-1322-18)
  - [2.1 $Y_\lambda / \lambda \xrightarrow{p} 1$ 與單邊 Laplace 轉換（`22-13`–`22-14`）](#21-y_lambda--lambda-xrightarrowp-1-與單邊-laplace-轉換22-1322-14)
  - [2.2 單邊 Laplace 轉換反演、Fatou 引理與控制收斂定理（`22-15`–`22-18`）](#22-單邊-laplace-轉換反演fatou-引理與控制收斂定理22-1522-18)
- [3. 極大不等式：Kolmogorov 與 Etemadi（`22-19`–`22-24`）](#3-極大不等式kolmogorov-與-etemadi22-1922-24)
  - [3.1 Theorem 22.4：Kolmogorov 極大不等式（`22-19`–`22-21`）](#31-theorem-224kolmogorov-極大不等式22-1922-21)
  - [3.2 Theorem 22.5：Etemadi 極大不等式（`22-22`–`22-24`）](#32-theorem-225etemadi-極大不等式22-2222-24)
- [4. 隨機級數 $\sum_{k=1}^{\infty} X_k$ 的收斂理論（`22-25`–`22-37`）](#4-隨機級數-sum_k1infty-x_k-的收斂理論22-2522-37)
  - [4.1 Kolmogorov 0-1 律與 Theorem 22.6（Rademacher 級數，`22-25`–`22-31`）](#41-kolmogorov-0-1-律與-theorem-226rademacher-級數22-2522-31)
  - [4.2 Theorem 22.7：獨立級數依機率收斂 $\iff$ 幾乎必然收斂（`22-32`–`22-34`）](#42-theorem-227獨立級數依機率收斂-iff-幾乎必然收斂22-3222-34)
  - [4.3 Theorem 22.8：Kolmogorov 三級數定理（`22-35`–`22-37`）](#43-theorem-228kolmogorov-三級數定理22-3522-37)
- [5. Section 25 開場：依分布收斂與模糊收斂（`25-1`–`25-7`）](#5-section-25-開場依分布收斂與模糊收斂25-125-7)
  - [5.1 依分布收斂（$F_n \Rightarrow F$）與為何只看連續點（`25-1`–`25-2`）](#51-依分布收斂f_n-rightarrow-f與為何只看連續點25-125-2)
  - [5.2 模糊收斂（Vague Convergence）與有理數集範例（`25-3`–`25-4`）](#52-模糊收斂vague-convergence與有理數集範例25-325-4)
  - [5.3 Poisson 逼近二項分布（Theorem 23.2）與點質量極限（`25-5`–`25-6`）](#53-poisson-逼近二項分布theorem-232與點質量極限25-525-6)
  - [5.4 模 1 均勻分布與亂數產生器基礎（Theorem 25.1，`25-7`）](#54-模-1-均勻分布與亂數產生器基礎theorem-25125-7)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與前後集數的連結](#7-與前後集數的連結)
- [附：本集一句話總結](#附本集一句話總結)
- [⚠️ 待確認清單](#️-待確認清單)

---

## 0. 本集導覽與結構

| 主題 | 影片 | 講義 |
|---|---|---|
| Theorem 22.1（Etemadi 兩兩獨立 SLLN）：比例截尾、幾何子數列、MCT、Cesàro 平均、CCDF 與缺口夾擠 | [▶ 00:00](https://youtu.be/fkButJ8DG64?t=0) | `22-1`–`22-10` |
| 無窮期望值延伸（均勻截尾 $Y_n(u) = X_n^+ \mathbf{1}_{[X_n \le u]}$） | [▶ 35:21](https://youtu.be/fkButJ8DG64?t=2121) | `22-11`–`22-12` |
| 正規化 Poisson 退化（$G_\lambda(t) \to \mathbf{1}_{t>1}$）、單邊 Laplace 轉換反演、Fatou 與 DCT | [▶ 39:23](https://youtu.be/fkButJ8DG64?t=2363) | `22-13`–`22-18` |
| 極大不等式：Theorem 22.4（Kolmogorov）與 Theorem 22.5（Etemadi） | [▶ 1:03:58](https://youtu.be/fkButJ8DG64?t=3838) | `22-19`–`22-24` |
| 隨機級數收斂：Kolmogorov 0-1 律、Theorem 22.6（Rademacher）、Theorem 22.7、Theorem 22.8（三級數定理） | [▶ 1:25:34](https://youtu.be/fkButJ8DG64?t=5134) | `22-25`–`22-37` |
| Section 25 開場：依分布收斂（Example 14.4）、模糊收斂（Ex. 25.1 / 25.3）、Poisson 逼近（Thm 23.2）、點質量與模 1 均勻分布（Thm 25.1） | [▶ 1:52:22](https://youtu.be/fkButJ8DG64?t=6742) | `25-1`–`25-7` |

---

## 1. Etemadi 兩兩獨立強大數法則（`22-1`–`22-12`）

### 1.1 有限期望值版 Theorem 22.1 完整推導（`22-1`–`22-10`）

[▶ 00:00](https://youtu.be/fkButJ8DG64?t=0)

#### Theorem 22.1（強大數法則進階版，Etemadi 1981，`22-1`）

若 $X_1, X_2, \dots$ 為**兩兩獨立（pairwise independent）**、具相同邊際分布且**一階動差有限（$E\left[\left|X_1\right|\right] < \infty$）**的隨機變數列（不需完全獨立、亦不假設二階或更高階動差有限！），則：

$$
\frac{S_n}{n} = \frac{X_1 + X_2 + \cdots + X_n}{n} \xrightarrow{n \to \infty} E\left[X_1\right] \qquad \text{with probability } 1.
$$

#### 完整證明（五大關鍵步驟）

**Step 0：不失一般性設 $X_i \ge 0$（`22-1`）**
若對非負隨機變數成立，對一般實隨機變數拆成 $X_k = X_k^+ - X_k^-$，因 $X_k^+, X_k^-$ 仍各別兩兩獨立同分布且期望值有限，即有 $\frac{1}{n}\sum X_k^+ - \frac{1}{n}\sum X_k^- \to E[X_1^+] - E[X_1^-] = E[X_1]$ w.p. 1。

**Step 1：比例截尾（Proportional Truncation，`22-1`）**[▶ 02:02](https://youtu.be/fkButJ8DG64?t=122)
因 $E[X_n^2]$ 可能為 $\infty$，定義門檻隨指標 $k$ 線性放大的截尾序列：
$$
Y_k \equiv X_k \mathbf{1}_{\left[X_k \le k\right]}, \qquad S_n^* \equiv \sum_{k=1}^{n} Y_k.
$$
- $\{Y_k\}$ 雖不再同分布，但仍**兩兩獨立**，且每一項有界（$0 \le Y_k \le k$，故二階動差有限！）。
- 對任意 $k \le n$，由同分布性得單調上界：
  $$
  E\left[Y_k^2\right] = E\left[X_k^2 \mathbf{1}_{\left[X_k \le k\right]}\right] = E\left[X_1^2 \mathbf{1}_{\left[X_1 \le k\right]}\right] \le E\left[X_1^2 \mathbf{1}_{\left[X_1 \le n\right]}\right] = E\left[Y_n^2\right].
  $$

**Step 2：沿幾何子數列 $u_n = \left\lfloor \alpha^n \right\rfloor$（$\alpha > 1$）證明 $S_{u_n}^* / u_n \to E[X_1]$ w.p. 1（`22-2`–`22-6`）**[▶ 07:17](https://youtu.be/fkButJ8DG64?t=437)

1. **Chebyshev ＋ 兩兩獨立變異數可加性**：對任意 $\varepsilon > 0$，由兩兩獨立得 $\operatorname{Var}[S_{u_n}^*] = \sum_{k=1}^{u_n} \operatorname{Var}[Y_k] \le \sum_{k=1}^{u_n} E[Y_k^2] \le u_n E[Y_{u_n}^2]$，故：
   $$
   \sum_{n=1}^{\infty} \Pr\left[\left|\frac{S_{u_n}^* - E\left[S_{u_n}^*\right]}{u_n}\right| > \varepsilon\right]
   \le \sum_{n=1}^{\infty} \frac{\operatorname{Var}\left[S_{u_n}^*\right]}{\varepsilon^2 u_n^2}
   \le \frac{1}{\varepsilon^2} \sum_{n=1}^{\infty} \frac{E\left[Y_{u_n}^2\right]}{u_n}
   = \frac{1}{\varepsilon^2} \sum_{n=1}^{\infty} \frac{E\left[X_1^2 \mathbf{1}_{\left[X_1 \le u_n\right]}\right]}{u_n}.
   $$
2. **單調收斂定理（MCT）將無窮和搬進期望值內（`22-3`）**[▶ 11:53](https://youtu.be/fkButJ8DG64?t=713)：
   令非負遞增函數列 $f_m(x) \equiv x^2 \sum_{n=1}^{m} \frac{1}{u_n}\mathbf{1}_{[x \le u_n]}$（$0 \le f_m \le f_{m+1}$），先對有限和交換 $E$ 與 $\sum_{n=1}^m$，再由 **Monotone Convergence Theorem**（`22-3`）[▶ 15:32](https://youtu.be/fkButJ8DG64?t=932) 取 $m \to \infty$：
   $$
   \frac{1}{\varepsilon^2} \lim_{m \to \infty} E\left[X_1^2 \sum_{n=1}^{m} \frac{1}{u_n}\mathbf{1}_{\left[X_1 \le u_n\right]}\right]
   = \frac{1}{\varepsilon^2} E\left[X_1^2 \sum_{n=1}^{\infty} \frac{1}{u_n}\mathbf{1}_{\left[X_1 \le u_n\right]}\right].
   $$
3. **等比級數神來一筆——把 $X_1^2$ 削回 $X_1$（`22-4`）**[▶ 17:34](https://youtu.be/fkButJ8DG64?t=1054)：
   對任意固定 $x > 0$，令 $N \equiv \min\left\{n \in \mathbb{N} : u_n \ge x\right\}$。因 $y \ge 1 \implies \lfloor y \rfloor \ge \frac{y}{2}$（故 $\frac{1}{u_n} \le \frac{2}{\alpha^n}$），內層無窮和化為從 $N$ 開始的收斂等比級數：
   $$
   \sum_{n=1}^{\infty} \frac{1}{u_n}\mathbf{1}_{\left[x \le u_n\right]} = \sum_{n \ge N} \frac{1}{u_n} \le 2\sum_{n \ge N} \frac{1}{\alpha^n} = \frac{2}{\left(1 - \alpha^{-1}\right)\alpha^N} = \frac{2\alpha}{\alpha - 1}\cdot\frac{1}{\alpha^N} \le \frac{2\alpha}{\alpha - 1}\cdot\frac{1}{x},
   $$
   最後一步用到 $\alpha^N \ge \lfloor \alpha^N \rfloor = u_N \ge x$（而 $x = 0$ 時 $x^2 \sum \frac{1}{u_n} = 0$ 亦滿足同界）。代回得：
   $$
   \sum_{n=1}^{\infty} \Pr\left[\left|\frac{S_{u_n}^* - E\left[S_{u_n}^*\right]}{u_n}\right| > \varepsilon\right]
   \le \frac{2\alpha}{\varepsilon^2\left(\alpha - 1\right)} E\left[X_1\right] < \infty!
   $$
4. **第一 Borel-Cantelli ＋ Cesàro 平均定理（`22-5`–`22-6`）**[▶ 23:40](https://youtu.be/fkButJ8DG64?t=1420)：
   - 由第一 Borel-Cantelli 引理，得 $\frac{S_{u_n}^* - E[S_{u_n}^*]}{u_n} \to 0$ w.p. 1。
   - 又由 MCT，$\lim_{k \to \infty} E[Y_k] = \lim_{k\to\infty} E[X_1 \mathbf{1}_{[X_1 \le k]}] = E[X_1]$；由 **Cesàro-mean 定理**（若 $a_k \to a$ 有限，則 $\frac{1}{n}\sum_{k=1}^n a_k \to a$，`22-6`）立得 $\frac{1}{u_n}E[S_{u_n}^*] = \frac{1}{u_n}\sum_{k=1}^{u_n} E[Y_k] \to E[X_1]$。
   - 兩式合併得：
     $$
     \frac{S_{u_n}^*}{u_n} \xrightarrow{n \to \infty} E\left[X_1\right] \qquad \text{w.p. } 1.
     $$

**Step 3：證明截尾前後無差別 $(S_n - S_n^*)/n \to 0$ w.p. 1（`22-7`–`22-8`）**[▶ 26:10](https://youtu.be/fkButJ8DG64?t=1570)
動用上集 §2.2 的 **CCDF 面積公式**：
$$
\sum_{n=1}^{\infty} \Pr\left[X_n \ne Y_n\right] = \sum_{n=1}^{\infty} \Pr\left[X_n > n\right] = \sum_{n=1}^{\infty} \Pr\left[X_1 > n\right] \le \int_{0}^{\infty} \Pr\left[X_1 > t\right] dt = E\left[X_1\right] < \infty.
$$
由第一 Borel-Cantelli 引理，以機率 $1$ 僅有**有限個**下標 $n \in U = \{n_1, \dots, n_M\}$ 滿足 $X_n \ne Y_n$（且因 $E[X_1] < \infty$，每一項 $X_n - Y_n$ 皆有限 w.p. 1）。有限個有限數之和除以 $n$ 必趨近於 $0$，故 $\frac{S_n - S_n^*}{n} \to 0$ w.p. 1，進而得沿子數列：
$$
\frac{S_{u_n}}{u_n} \xrightarrow{n \to \infty} E\left[X_1\right] \qquad \text{w.p. } 1.
$$

**Step 4：以非負單調性填補 $u_n \le k < u_{n+1}$ 之間的缺口（`22-9`–`22-10`）**[▶ 31:44](https://youtu.be/fkButJ8DG64?t=1904)
對任意落於 $u_n \le k < u_{n+1}$ 的整數 $k$，因每項 $X_i \ge 0$，分子單調增、分母夾在 $u_n$ 與 $u_{n+1}$ 之間：
$$
\frac{u_n}{u_{n+1}}\cdot\frac{S_{u_n}}{u_n} = \frac{S_{u_n}}{u_{n+1}} \le \frac{S_k}{k} \le \frac{S_{u_{n+1}}}{u_n} = \frac{u_{n+1}}{u_n}\cdot\frac{S_{u_{n+1}}}{u_{n+1}}.
$$
因 $\lim_{n\to\infty} \frac{u_{n+1}}{u_n} = \alpha$，兩端分別以機率 $1$ 收斂至 $\frac{1}{\alpha}E[X_1]$ 與 $\alpha E[X_1]$，故對任意 $\alpha > 1$：
$$
\frac{1}{\alpha} E\left[X_1\right] \le \liminf_{k \to \infty} \frac{S_k}{k} \le \limsup_{k \to \infty} \frac{S_k}{k} \le \alpha E\left[X_1\right] \qquad \text{w.p. } 1.
$$
沿可數數列 $\alpha = 1 + 1/r \downarrow 1$ 取可數交集，即證得 $\frac{S_k}{k} \to E[X_1]$ w.p. 1！$\blacksquare$

---

### 1.2 延伸至無窮期望值（`22-11`–`22-12`）

[▶ 35:21](https://youtu.be/fkButJ8DG64?t=2121)

#### Theorem（無窮期望值亦成立，`22-11`）

若 $X_1, X_2, \dots$ 兩兩獨立同分布，且期望值**存在**（允許 $E[X_1] = +\infty$ 或 $-\infty$，即正負部至少一者有限），則 $\frac{1}{n}\sum_{k=1}^{n} X_k \to E[X_1]$ w.p. 1 依然成立。

**證明**：不失一般性設 $E[X_1^+] = \infty$、$E[X_1^-] < \infty$。負部由 Theorem 22.1 已有 $\frac{1}{n}\sum X_k^- \to E[X_1^-] < \infty$ w.p. 1。對正部改採簡單的**均勻截尾（uniform truncation）** $Y_k(u) \equiv X_k^+ \mathbf{1}_{[X_k \le u]}$（對固定常數 $u > 0$）：
- 因 $Y_k(u) \le u$ 具有限期望值，由 Theorem 22.1 得 $\frac{1}{n}\sum_{k=1}^n Y_k(u) \to E[Y_1(u)]$ w.p. 1；
- 又 $X_k^+ \ge Y_k(u)$，由 `22-12` 的機率 1 交集比較：$\Pr\left[\liminf_{n\to\infty}\frac{1}{n}\sum_{k=1}^n X_k^+ \ge E[Y_1(u)]\right] = 1$；
- 對任意 $u = 1, 2, \dots$ 成立且 $E[Y_1(u)] \uparrow E[X_1^+] = \infty$，故 $\frac{1}{n}\sum X_k^+ \to \infty$ w.p. 1，進而 $\frac{1}{n}\sum X_k \to \infty$ w.p. 1。$\blacksquare$

---

## 2. 正規化 Poisson 退化與單邊 Laplace 轉換反演（`22-13`–`22-18`）

### 2.1 $Y_\lambda / \lambda \xrightarrow{p} 1$ 與單邊 Laplace 轉換（`22-13`–`22-14`）

[▶ 39:23](https://youtu.be/fkButJ8DG64?t=2363)

#### Lemma（正規化 Poisson 的退化，`22-13`）

設 $Y_\lambda \sim \mathrm{Poisson}\left(\lambda\right)$（均值與變異數皆為 $\lambda$），記 $G_\lambda\left(t\right) \equiv \Pr\left[Y_\lambda / \lambda \le t\right]$。則：

$$
\lim_{\lambda \to \infty} G_\lambda\left(t\right) =
\begin{cases}
1, & t > 1, \\
0, & t < 1.
\end{cases}
$$

**證明**：由 Chebyshev 不等式，對任意 $\varepsilon > 0$，
$$
\Pr\left[\left|\frac{Y_\lambda - \lambda}{\lambda}\right| \ge \varepsilon\right] = \Pr\left[\left|Y_\lambda - \lambda\right| \ge \varepsilon\lambda\right] \le \frac{\operatorname{Var}\left[Y_\lambda\right]}{\lambda^2 \varepsilon^2} = \frac{\lambda}{\lambda^2\varepsilon^2} = \frac{1}{\lambda\varepsilon^2} \xrightarrow{\lambda \to \infty} 0. \qquad \blacksquare
$$

【口頭】直覺意義：電話總機在 $\lambda$ 單位時間內平均收到 $\lambda$ 通來電，把時間拉長後除以 $\lambda$（正規化平均）即依弱大數法則退化至常數 $1$。更妙的是，**Poisson 的 PMF $e^{-\lambda}\frac{\lambda^k}{k!}$ 天生就是 $e^\lambda$ 的 Taylor 展開項**，因此成了反演 Laplace 轉換的絕佳橋梁！

#### 單邊 Laplace 轉換（One-Sided Laplace Transform，`22-14`）[▶ 47:07](https://youtu.be/fkButJ8DG64?t=2827)

對非負隨機變數 $X \ge 0$，定義其分布的單邊 Laplace 轉換（即 MGF 的左半邊 $M_X(-s)$）：

$$
M_X\left(s\right)^+ \equiv \int_{0}^{\infty} e^{-sx}\, dF_X\left(x\right) = M_X\left(-s\right), \qquad s \ge 0.
$$

優點：因 $x \ge 0, s \ge 0 \implies 0 < e^{-sx} \le 1$，故對**所有**非負隨機變數（即使 Cauchy 截正半邊或 Student-$t$ 絕對值！）在整個 $s \ge 0$ 上恆有 $M_X(s)^+ \le 1 < \infty$，**絕不發散**！

---

### 2.2 單邊 Laplace 轉換反演、Fatou 引理與控制收斂定理（`22-15`–`22-18`）

[▶ 51:39](https://youtu.be/fkButJ8DG64?t=3099)

#### Proposition（單邊 Laplace 轉換反演公式，文獻通稱 Post-Widder 公式，非逐字稿用語，`22-15`–`22-18`）

對任意非負隨機變數 $X$ 與 $F_X$ 的無點質量點（連續點）$y > 0$：

$$
\Pr\left[X \le y\right] = \lim_{s \to \infty} \sum_{k=0}^{\left\lfloor sy \right\rfloor} \frac{\left(-1\right)^k}{k!} s^k M_X^{\left(k\right)}\left(s\right)^+.
$$

**證明（Poisson 退化 ＋ 控制收斂定理）**：
1. 對 $s > 0$，由控制收斂定理將微分搬進積分內，得 $M_X^{(k)}(s)^+ = (-1)^k \int_0^\infty x^k e^{-sx} dF_X(x)$。
2. 代入有限和（$(-1)^k(-1)^k = 1$），湊出參數為 $sx$ 的 Poisson PMF $e^{-sx}\frac{(sx)^k}{k!}$：
   $$
   \begin{aligned}
   \sum_{k=0}^{\left\lfloor sy \right\rfloor} \frac{\left(-1\right)^k}{k!} s^k M_X^{\left(k\right)}\left(s\right)^+
   &= \int_{0}^{\infty} \left[\sum_{k=0}^{\left\lfloor sy \right\rfloor} e^{-sx}\frac{\left(sx\right)^k}{k!}\right] dF_X\left(x\right)
   = \int_{0}^{\infty} \Pr\left[Y_{sx} \le \left\lfloor sy \right\rfloor\right] dF_X\left(x\right) \\
   &= \int_{0}^{\infty} \Pr\left[Y_{sx} \le sy\right] dF_X\left(x\right)
   = \int_{0}^{\infty} \Pr\left[\frac{Y_{sx}}{sx} \le \frac{y}{x}\right] dF_X\left(x\right)
   = \int_{0}^{\infty} G_{sx}\left(\frac{y}{x}\right) dF_X\left(x\right).
   \end{aligned}
   $$
   （因 $Y_{sx}$ 只取整數，去掉 $\lfloor \cdot \rfloor$ 值不變；又 $x = 0$ 時括號內 $k = 0$ 項為 $1$，與 $y/0^+ = +\infty$ 對應一致。）
3. 令 $s \to \infty$，因被積函數 $G_{sx}(y/x) \le 1 \equiv g(x)$ 且 $\int_0^\infty 1\,dF_X(x) = 1 < \infty$，由 **Lebesgue 控制收斂定理（DCT）**將極限搬進積分內 [▶ 56:44](https://youtu.be/fkButJ8DG64?t=3404)：
   $$
   \lim_{s \to \infty} \int_{0}^{\infty} G_{sx}\left(\frac{y}{x}\right) dF_X\left(x\right)
   = \int_{0}^{\infty} \lim_{s \to \infty} G_{sx}\left(\frac{y}{x}\right) dF_X\left(x\right)
   = \int_{0}^{y} dF_X\left(x\right) = \Pr\left[X \le y\right].
   $$
   （當 $x < y$ 時 $y/x > 1 \implies G_{sx}(y/x) \to 1$；當 $x > y$ 時 $y/x < 1 \implies G_{sx}(y/x) \to 0$；若 $y$ 處有點質量，則先對連續點求出再由 cdf **右連續性**決定！）$\blacksquare$

#### 同步穿插的實變分析核心工具（`22-17`）

設 $\{f_n\}$ 為非負 $\mu$-可測函數列且 $f_n(x) \to f(x)$ $\mu$-a.e.：
- **Fatou 引理（Fatou's Lemma）**：一般情形下極限與積分**不能**任意互換，只能給出不等式：
  $$
  \int_{\mathcal{X}} \lim_{n \to \infty} f_n\left(x\right)\mu\left(dx\right) \le \liminf_{n \to \infty} \int_{\mathcal{X}} f_n\left(x\right)\mu\left(dx\right).
  $$
- **Lebesgue 控制收斂定理（Dominated Convergence Theorem, DCT）**：若另存在 $\mu$-可積函數 $g$（$\int g\,d\mu < \infty$）使 $f_n(x) \le g(x)$ $\mu$-a.e.，則極限與積分**可以互換**：$\int \lim f_n\,d\mu = \lim \int f_n\,d\mu$。

#### Corollary 與局部還原全貌的唯一性洞察（`22-18`）[▶ 59:52](https://youtu.be/fkButJ8DG64?t=3592)

對非負隨機變數 $X$，只需知道 $M_X(s)$ 在**任意負尾端 $s < -s_0$（對任一 $s_0 > 0$）**的值，即可透過上述極限（$s \to \infty$ 計算 $M_X(-s)$ 各階導數）並配合右連續性（含 $y = 0$ 處的 $\Pr[X = 0]$），**唯一決定整個分布函數 $F_X$**（進而反推回原本未知區間 $[-s_0, 0]$ 上之 $M_X$ 值）。【口頭】老師在 [▶ 1:02:25](https://youtu.be/fkButJ8DG64?t=3745) 強調「只要知道一小段就能把整段修復、恢復所有點」，並於 [▶ 1:02:57](https://youtu.be/fkButJ8DG64?t=3777) 類比後續的 **Fourier Transform**（特徵函數），指出某些條件下轉換域的局部區段同樣能決定整體分布。

---

## 3. 極大不等式：Kolmogorov 與 Etemadi（`22-19`–`22-24`）

[▶ 1:03:58](https://youtu.be/fkButJ8DG64?t=3838)

**極大不等式（maximal inequalities）**研究部分和 $S_k = X_1 + \cdots + X_k$ 在 $1 \le k \le n$ 之間**曾經達到過的最大值** $\max_{1 \le k \le n} \left|S_k\right|$ 的尾端機率。兩大經典定理的證明都有**兩個完全相同的核心架構**：
1. **首次跨越門檻的互斥切割**：定義事件 $A_k$ 為「第 $k$ 步**首度**超過門檻」（$A_1, \dots, A_n$ 兩兩互斥）；
2. **斷開前後利用獨立性**：把 $S_n$ 拆成 $S_k$ 與 $S_n - S_k$，因 $A_k$ 與 $S_k$ 只依賴 $X_1, \dots, X_k$，必與 $S_n - S_k = X_{k+1} + \cdots + X_n$ 獨立！

### 3.1 Theorem 22.4：Kolmogorov 極大不等式（`22-19`–`22-21`）

[▶ 1:05:58](https://youtu.be/fkButJ8DG64?t=3958)

#### Theorem 22.4（Kolmogorov's Maximal Inequality）

設 $X_1, X_2, \dots$ **獨立（不須同分布）**、零均值且變異數有限。則對任意 $\alpha > 0$：

$$
\Pr\left[\max_{1 \le k \le n} \left|S_k\right| \ge \alpha\right] \le \frac{1}{\alpha^2} \operatorname{Var}\left[S_n\right].
$$

【口頭】重大強化：Chebyshev 不等式只壓住第 $n$ 步的 $\Pr[|S_n| \ge \alpha]$，而 Kolmogorov 用**完全相同的右端上界**，竟然壓住了從第 $1$ 步到第 $n$ 步**整個歷史最大值**（彷彿大一到大四曾考過的最高名次，遠大於大四那次，卻被同一個上界蓋住！）。

**證明（`22-19`–`22-21`）**[▶ 1:10:35](https://youtu.be/fkButJ8DG64?t=4235)：
1. 定義互斥首次跨越事件：
   $$
   A_k \equiv \left[\left|S_1\right| < \alpha \wedge \cdots \wedge \left|S_{k-1}\right| < \alpha \wedge \left|S_k\right| \ge \alpha\right], \qquad k = 1, \dots, n.
   $$
   （註：$\bigsqcup_{k=1}^n A_k = \left[\max_{1\le k\le n} |S_k| \ge \alpha\right]$，且 $\sum_{k=1}^n \mathbf{1}_{A_k} \le 1$。）
2. 展開 $S_n^2 = \left(S_k + \left(S_n - S_k\right)\right)^2 = S_k^2 + 2S_k\left(S_n - S_k\right) + \left(S_n - S_k\right)^2$ 並丟掉非負項 $(S_n - S_k)^2$：
   $$
   \begin{aligned}
   \operatorname{Var}\left[S_n\right] = E\left[S_n^2\right]
   &\ge E\left[S_n^2 \sum_{k=1}^{n} \mathbf{1}_{A_k}\right] = \sum_{k=1}^{n} E\left[S_n^2 \mathbf{1}_{A_k}\right] \\
   &\ge \sum_{k=1}^{n} E\left[\left(S_k^2 + 2S_k\left(S_n - S_k\right)\right)\mathbf{1}_{A_k}\right] \\
   &= \sum_{k=1}^{n} \left(E\left[S_k^2 \mathbf{1}_{A_k}\right] + 2E\left[S_k \mathbf{1}_{A_k}\right] E\left[S_n - S_k\right]\right) \qquad \left(S_k \mathbf{1}_{A_k} \perp (S_n - S_k)\right) \\
   &= \sum_{k=1}^{n} E\left[S_k^2 \mathbf{1}_{A_k}\right] \qquad \left(\text{零均值 } E\left[S_n - S_k\right] = 0\right) \\
   &\ge \sum_{k=1}^{n} E\left[\alpha^2 \mathbf{1}_{A_k}\right] = \alpha^2 \sum_{k=1}^{n} \Pr\left[A_k\right] = \alpha^2 \Pr\left[\max_{1 \le k \le n} \left|S_k\right| \ge \alpha\right]. \qquad \blacksquare
   \end{aligned}
   $$

---

### 3.2 Theorem 22.5：Etemadi 極大不等式（`22-22`–`22-24`）

[▶ 1:15:48](https://youtu.be/fkButJ8DG64?t=4548)

#### Theorem 22.5（Etemadi's Maximal Inequality）

設 $X_1, X_2, \dots$ **獨立**（**不需要任何動差存在假設！**）。對任意 $\alpha \ge 0$：

$$
\Pr\left[\max_{1 \le k \le n} \left|S_k\right| \ge 3\alpha\right] \le 3 \max_{1 \le k \le n} \Pr\left[\left|S_k\right| \ge \alpha\right].
$$

（將 $\max$ 從機率符號**裡面**拉到機率符號**外面**，僅付出常數 $3$ 的代價！）

**證明（`22-22`–`22-24`）**[▶ 1:20:25](https://youtu.be/fkButJ8DG64?t=4825)：
1. 定義首次跨越 $3\alpha$ 的互斥事件 $A_k \equiv \left[\left|S_1\right| < 3\alpha \wedge \cdots \wedge \left|S_{k-1}\right| < 3\alpha \wedge \left|S_k\right| \ge 3\alpha\right]$。
2. 以 $[|S_n| \ge \alpha]$ 與 $[|S_n| < \alpha]$ 拆解事件（注意 $A_n \wedge [|S_n| < \alpha] = \emptyset$，故只需加到 $n - 1$）：
   $$
   \begin{aligned}
   \Pr\left[\max_{1 \le k \le n} \left|S_k\right| \ge 3\alpha\right]
   &\le \Pr\left[\left|S_n\right| \ge \alpha\right] + \Pr\left[\left(\max_{1 \le k \le n}\left|S_k\right| \ge 3\alpha\right) \wedge \left(\left|S_n\right| < \alpha\right)\right] \\
   &= \Pr\left[\left|S_n\right| \ge \alpha\right] + \sum_{k=1}^{n-1} \Pr\left[A_k \wedge \left(\left|S_n\right| < \alpha\right)\right].
   \end{aligned}
   $$
3. 在 $A_k$ 上有 $|S_k| \ge 3\alpha$，若同時 $|S_n| < \alpha$，由反三角不等式必有 $|S_n - S_k| \ge |S_k| - |S_n| > 2\alpha$！再利用 $A_k \perp (S_n - S_k)$ 與加權平均 $\sum_{k=1}^{n-1} \Pr[A_k] \le 1$：
   $$
   \begin{aligned}
   \Pr\left[\max_{1 \le k \le n} \left|S_k\right| \ge 3\alpha\right]
   &\le \Pr\left[\left|S_n\right| \ge \alpha\right] + \sum_{k=1}^{n-1} \Pr\left[A_k\right]\Pr\left[\left|S_n - S_k\right| > 2\alpha\right] \\
   &\le \Pr\left[\left|S_n\right| \ge \alpha\right] + \max_{1 \le k \le n} \Pr\left[\left|S_n - S_k\right| \ge 2\alpha\right] \\
   &\le \Pr\left[\left|S_n\right| \ge \alpha\right] + \max_{1 \le k \le n} \Pr\left[\left|S_n\right| \ge \alpha \vee \left|S_k\right| \ge \alpha\right] \\
   &\le \Pr\left[\left|S_n\right| \ge \alpha\right] + \max_{1 \le k \le n} \left(\Pr\left[\left|S_n\right| \ge \alpha\right] + \Pr\left[\left|S_k\right| \ge \alpha\right]\right)
   \le 3\max_{1 \le k \le n} \Pr\left[\left|S_k\right| \ge \alpha\right]. \qquad \blacksquare
   \end{aligned}
   $$

---

## 4. 隨機級數 $\sum_{k=1}^{\infty} X_k$ 的收斂理論（`22-25`–`22-37`）

[▶ 1:25:34](https://youtu.be/fkButJ8DG64?t=5134)

現在討論「**不除以 $n$**」的無窮隨機級數 $\sum_{k=1}^{\infty} X_k$ 究竟會收斂還是爆掉（例如長期累積封包或雜訊是否需要無限大緩衝區）。

### 4.1 Kolmogorov 0-1 律與 Theorem 22.6（Rademacher 級數，`22-25`–`22-31`）

1. **Kolmogorov 0-1 律的推論（`22-25`–`22-26`）**：
   - **0-1 二元獨立版**：設 $X_k \in \{0, 1\}$ 獨立，令 $A_k = [X_k = 1]$。由第一與第二 Borel-Cantelli 引理，$\Pr[A_n \text{ i.o.}]$ 非 $0$ 即 $1$，故 $\Pr\left[\sum_{k=1}^\infty X_k < \infty\right] \in \{0, 1\}$。
   - **一般獨立版**：對任意獨立隨機變數列 $\{X_k\}$，$\sum_{k=1}^\infty X_k$ 收斂（或有限）的機率**非 $0$ 即 $1$**，絕不會是 $0.2$ 或 $0.8$！
   - 【口頭】0-1 律雖然震撼，但沒告訴我們究竟是 $0$ 還是 $1$；工程上我們需要「用**動差**即可檢驗的判準」。

2. **Theorem 22.6（有限變異數總和定理，`22-27`–`22-29`）**[▶ 1:32:08](https://youtu.be/fkButJ8DG64?t=5528)：
   設 $X_1, X_2, \dots$ 為獨立、零均值隨機變數列。若總能量（變異數和）有限：
   $$
   \sum_{k=1}^{\infty} \operatorname{Var}\left[X_k\right] < \infty, \qquad \text{則} \qquad \sum_{k=1}^{\infty} X_k \text{ 以機率 } 1 \text{ 收斂（至某有限隨機變數 } S\text{）}.
   $$
   - **講義證法摘要（`22-27`–`22-29`）**：
     1. 對固定 $n$，由 Chebyshev 得 $\Pr[|S_n| \ge L] \le L^{-2}\sum_{k=1}^n \operatorname{Var}[X_k] \xrightarrow{L\to\infty} 0$，故 $\Pr[|S_n| < \infty] = 1$。
     2. 由 **Theorem 22.4（Kolmogorov 極大不等式）**：$\Pr\left[\max_{1 \le k \le r} |S_{n+k} - S_n| \ge L\right] \le L^{-2} \sum_{k=1}^r \operatorname{Var}[X_{n+k}] \le L^{-2}\sum_{k=1}^\infty \operatorname{Var}[X_{n+k}]$；令 $r \to \infty$（單調極限）再令 $L \to \infty$，得 $\Pr\left[\max_{k\ge 1}|S_{n+k} - S_n| < \infty\right] = 1$。
     3. 兩事件取交集（機率皆 $1 \implies$ 交集機率 $1$），由三角不等式 $\max_{k\ge 1}|S_{n+k}| \le \max_{k\ge 1}|S_{n+k} - S_n| + |S_n|$ 得 $\Pr\left[\max_{k\ge 1}|S_{n+k}| < \infty\right] = 1$。
   - （以下**不是逐字稿內容**，是對講義 `22-27`–`22-29` 的兩點嚴謹註記：1. 講義 `22-27` 敘述寫「pair-wise independent」，但 `22-28` 引用了 Kolmogorov 極大不等式 Theorem 22.4，而 Theorem 22.4 需要**完全獨立**才能保證 $S_k \mathbf{1}_{A_k} \perp (S_n - S_k)$；2. 講義證出的 $\Pr[\sup_{k\ge 1}|S_{n+k}| < \infty] = 1$ 僅是部分和有界而非收斂；要證真正以機率 $1$ 收斂，只需直接把上式中的 $L$ 換成任意 $\varepsilon > 0$ 並取 $n \to \infty$：$\Pr\left[\sup_{k\ge 1} |S_{n+k} - S_n| \ge \varepsilon\right] \le \frac{1}{\varepsilon^2}\sum_{k=n+1}^\infty \operatorname{Var}[X_k] \xrightarrow{n\to\infty} 0$，即得 $\{S_n\}$ 以機率 $1$ 為 Cauchy 數列、故收斂至某有限隨機變數 $S$！已列於 `⚠️ 待確認清單`。）

3. **Example 22.2：Rademacher 級數（`22-30`–`22-31`）**[▶ 1:42:02](https://youtu.be/fkButJ8DG64?t=6122)：
   定義在 $[0, 1)$ 上的 **Rademacher 函數** $r_n(\omega) = +1$（若第 $n$ 個二進位元 $d_n = 1$）或 $-1$（若 $d_n = 0$）。令 $W \sim \mathrm{Uniform}[0, 1)$、$R_n = r_n(W)$（i.i.d. 等機率 $\pm 1$），設 $X_n = a_n R_n$（$\{a_n\}$ 為確定常數列）。則 $\operatorname{Var}[X_n] = a_n^2$，由 Theorem 22.6：
   $$
   \sum_{n=1}^{\infty} a_n^2 < \infty \implies \sum_{n=1}^{\infty} a_n R_n \text{ 以機率 } 1 \text{ 收斂（至某有限隨機變數 } S\text{）}.
   $$

---

### 4.2 Theorem 22.7：獨立級數依機率收斂 $\iff$ 幾乎必然收斂（`22-32`–`22-34`）

[▶ 1:44:07](https://youtu.be/fkButJ8DG64?t=6247)

一般隨機變數列「幾乎必然收斂」嚴格強於「依機率收斂」；但對**獨立隨機變數的部分和級數**，兩者竟然完全等價！

#### Theorem 22.7（獨立級數收斂等價性，文獻通稱 Lévy 等價定理，非逐字稿用語，`22-32`）

對獨立序列 $\{X_n\}$，

$$
\sum_{k=1}^{\infty} X_k \text{ 以機率 } 1 \text{ 收斂} \iff \sum_{k=1}^{\infty} X_k \text{ 依機率收斂}.
$$

**證明（$\Leftarrow$ 方向，核心就是 Etemadi 極大不等式！`22-33`–`22-34`）**：
設 $S_n \xrightarrow{p} S$，即對任意 $\varepsilon > 0$ 有 $\limsup_{n\to\infty} \Pr[|S_n - S| \ge \varepsilon/2] = 0$。對獨立增量 $X_{n+1}, \dots, X_{n+r}$ 套用 **Theorem 22.5（Etemadi 極大不等式）**並用三角不等式 $[|S_{n+k} - S_n| \ge \varepsilon] \subset [|S_{n+k} - S| \ge \varepsilon/2] \cup [|S_n - S| \ge \varepsilon/2]$：

$$
\begin{aligned}
\Pr\left[\max_{1 \le k \le r} \left|S_{n+k} - S_n\right| > 3\varepsilon\right]
&\le 3\max_{1 \le k \le r} \Pr\left[\left|S_{n+k} - S_n\right| \ge \varepsilon\right] \\
&\le 3\max_{k \ge 1} \Pr\left[\left|S_{n+k} - S\right| \ge \frac{\varepsilon}{2}\right] + 3\Pr\left[\left|S_n - S\right| \ge \frac{\varepsilon}{2}\right].
\end{aligned}
$$

先令 $r \to \infty$ 得 $\Pr\left[\sup_{k \ge 1} |S_{n+k} - S_n| > 3\varepsilon\right]$ 之同上界，再對 $n \to \infty$ 取 $\limsup$（右邊兩項皆 $\to 0$），即得 $\lim_{n\to\infty}\Pr\left[\sup_{k\ge 1} |S_{n+k} - S_n| > 3\varepsilon\right] = 0$（Cauchy 準則），故 $S_n$ 以機率 $1$ 收斂！$\blacksquare$

---

### 4.3 Theorem 22.8：Kolmogorov 三級數定理（`22-35`–`22-37`）

[▶ 1:48:12](https://youtu.be/fkButJ8DG64?t=6492)

#### Theorem 22.8（Kolmogorov's Three-Series Theorem，證明略）

設 $\{X_n\}_{n=1}^{\infty}$ 為獨立隨機變數列：
1. **充分性**：若存在**某個** $c > 0$ 使下列三個級數同時收斂：
   $$
   \sum_{n=1}^{\infty} \Pr\left[\left|X_n\right| > c\right] < \infty, \qquad
   \sum_{n=1}^{\infty} E\left[X_n \mathbf{1}_{\left[\left|X_n\right| \le c\right]}\right] \text{ 收斂}, \qquad
   \sum_{n=1}^{\infty} \operatorname{Var}\left[X_n \mathbf{1}_{\left[\left|X_n\right| \le c\right]}\right] < \infty,
   $$
   則 $\sum_{n=1}^{\infty} X_n$ 以機率 $1$ 收斂。
2. **必要性**：若 $\sum_{n=1}^{\infty} X_n$ 以機率 $1$ 收斂，則對**所有** $c > 0$，上述三個級數皆收斂！

#### Example 22.3（回到 Rademacher 級數的充要條件，`22-36`–`22-37`）

對 $X_n = a_n R_n$：
- 若 $\sum a_n R_n$ 以機率 $1$ 收斂，由三級數定理第一個條件，對任意 $c > 0$ 有 $\sum_{n=1}^\infty \Pr[|a_n R_n| > c] = \sum_{n=1}^\infty \mathbf{1}_{[|a_n| > c]} < \infty$，代表只有有限個 $n$ 滿足 $|a_n| > c$，故 $\{a_n\}$ 必有界（存在 $M$ 使 $|a_n| \le M\ \forall n$；註：講義 `22-37` 寫「bounded infinitely often」，實際上更是全體有界）。
- 取 $c > M$，截尾後不丟任何值，再套三級數定理第三個條件即得 $\sum_{n=1}^\infty \operatorname{Var}[a_n R_n] = \sum_{n=1}^\infty a_n^2 < \infty$！
- 結合 Example 22.2，得完整**充要條件**：
  $$
  \sum_{n=1}^{\infty} a_n R_n \text{ 以機率 } 1 \text{ 收斂} \iff \sum_{n=1}^{\infty} a_n^2 < \infty.
  $$

---

## 5. Section 25 開場：依分布收斂與模糊收斂（`25-1`–`25-7`）

[▶ 1:52:22](https://youtu.be/fkButJ8DG64?t=6742)

【口頭】先前談過最強的幾乎必然收斂（w.p. 1 / almost surely）與次強的依機率收斂（in probability）。但回看 Shannon 資訊理論三大定理與中央極限定理，通訊工程真正需要的往往比它們弱得多——只看 **CDF 是否收斂**，即**依分布收斂（convergence in distribution / weak convergence）**！

### 5.1 依分布收斂（$F_n \Rightarrow F$）與為何只看連續點（`25-1`–`25-2`）

#### 定義：依分布收斂／弱收斂（`25-1`）

稱分布函數列 $F_n\left(\cdot\right)$ **弱收斂（converge weakly）**至分布函數 $F\left(\cdot\right)$，記為 $F_n \Rightarrow F$，若對 $F$ 的**每一個連續點 $x$** 皆滿足：

$$
\lim_{n \to \infty} F_n\left(x\right) = F\left(x\right).
$$

**為何不要求在不連續點收斂？** 1. 不連續點至多可數、Lebesgue 測度為 $0$，工程上不在乎；2. 若要求不連續點也收斂，許多最自然該收斂的例子都會失效！

#### Example 14.4（對稱 $\pm 1$ 平均在不連續點 $0$ 失效，`25-2`）[▶ 1:56:56](https://youtu.be/fkButJ8DG64?t=7016)

設 $X_1, X_2, \dots$ i.i.d. 且 $\Pr[X_n = 1] = \Pr[X_n = -1] = \frac{1}{2}$。其樣本平均 $\bar{X}_n = \frac{X_1 + \cdots + X_n}{n}$ 的 cdf 弱收斂至原點單位階躍函數 $\Delta(x) = \mathbf{1}_{[0, \infty)}(x)$（$x < 0$ 為 $0$、$x \ge 0$ 為 $1$）。
但檢驗不連續點 $x = 0$：由對稱性，
- $n$ 為奇數時 $\Pr[\bar{X}_n = 0] = 0 \implies F_{\bar{X}_n}(0) = \frac{1}{2}$；
- $n = 2k$ 為偶數時 $\Pr[\bar{X}_{2k} = 0] = 2^{-2k}\binom{2k}{k} \le \frac{1}{\sqrt{k\pi}}\left(1 + \frac{1}{24k - 1}\right) \to 0$（由 Stirling 上下界），故 $F_{\bar{X}_{2k}}(0) = \frac{1 + 2^{-2k}\binom{2k}{k}}{2} \to \frac{1}{2}$。
因此 $F_{\bar{X}_n}(0) \to \frac{1}{2} \ne 1 = \Delta(0)$！只在連續點（$x \ne 0$）檢驗，就能正確判定 $F_{\bar{X}_n} \Rightarrow \Delta$。

---

### 5.2 模糊收斂（Vague Convergence）與有理數集範例（`25-3`–`25-4`）

[▶ 2:00:01](https://youtu.be/fkButJ8DG64?t=7201)

#### 定義：模糊收斂（Vague Convergence，`25-3`）

測度列 $\{\mu_n\}$ 稱為**模糊收斂（converge vaguely）**至測度 $\mu$（記為 $\mu_n \xrightarrow{v} \mu$），若對每個滿足 $\mu\{a\} = \mu\{b\} = 0$ 的有限區間 $(a, b]$ 皆有 $\mu_n(a, b] \to \mu(a, b]$。
- 當 $\mu_n$ 與 $\mu$ **皆為機率測度**時，$\mu_n \xrightarrow{v} \mu \iff F_n \Rightarrow F$。
- **Example 25.1（模糊收斂 $\not\Rightarrow$ 依分布收斂，`25-3`）**：$F_n(x) = \mathbf{1}_{[n, \infty)}(x)$（質量整個跑向 $+\infty$），則 $F_n \xrightarrow{v} F \equiv 0$，但 $F \equiv 0$ 不是合法 cdf（$\lim_{x\to\infty} F(x) = 0 \ne 1$），故不能寫 $F_n \Rightarrow F$！
- **Example 25.3（只檢驗無點質量有限區間的關鍵性，`25-4`）**[▶ 2:03:03](https://youtu.be/fkButJ8DG64?t=7383)：
  令 $\mu_n$ 在 $k/n$（$k = 0, 1, \dots, n - 1$）各放質量 $1/n$，則 $F_n(x) = \frac{\lfloor nx \rfloor + 1}{n}$ 在 $[0, 1)$ 上弱收斂至均勻分布 $F(x) = x$（即 Lebesgue 測度 $\mu$ 限縮於 $[0, 1)$）。但對全體有理數集 $\mathbb{Q}$，恆有 $\mu_n(\mathbb{Q}) = 1 \not\to 0 = \mu(\mathbb{Q})$——這完全不違反 $\mu_n \Rightarrow \mu$，因為依分布收斂只管區間（連續點）、不在乎可數個點！

---

### 5.3 Poisson 逼近二項分布（Theorem 23.2）與點質量極限（`25-5`–`25-6`）

[▶ 2:05:36](https://youtu.be/fkButJ8DG64?t=7536)

#### Theorem 23.2 與 Example 25.2（Poisson 逼近二項分布，`25-5`–`25-6`）

設獨立 0-1 三角陣列 $Z_{n,1}, \dots, Z_{n, r_n}$ 滿足 $\Pr[Z_{n,k} = 1] = p_{n,k}$。若：
- (i) $\lim_{n\to\infty} \sum_{k=1}^{r_n} p_{n,k} = \lambda > 0$（總平均固定），且
- (ii) $\lim_{n\to\infty} \max_{1 \le k \le r_n} p_{n,k} = 0$（**沒有任何一項主導 dominate！**），

則 $\Pr\left[\sum_{k=1}^{r_n} Z_{n,k} = i\right] \to e^{-\lambda}\frac{\lambda^i}{i!}$（$i = 0, 1, 2, \dots$），即依分布收斂至 $\mathrm{Poisson}(\lambda)$。（若 $\sum p_{n,k} \to 0$ 則退化至點質量 $0$；取 $r_n = n, p_{n,k} = \lambda/n$ 即古典二項逼近。）

【口頭】老師特別提醒條件 (ii)「不能有人獨占一半 $\lambda/2$」——這正是後續 **Section 27（Lindeberg CLT）**與 **Section 28（無窮可分分布：Poisson 與高斯的統一論）**反覆出現的核心靈魂！

#### Example 25.4（單點質量序列，`25-6`）[▶ 2:10:17](https://youtu.be/fkButJ8DG64?t=7817)

若 $\mu_n\{x_n\} = 1$、$\mu\{x\} = 1$，則 $\mu_n \Rightarrow \mu \iff x_n \to x$。（即使 $x_n > x$ 對所有 $n$ 成立導致在不連續點 $F_n(x) = 0 \ne 1 = F(x)$，仍滿足弱收斂！）

---

### 5.4 模 1 均勻分布與亂數產生器基礎（Theorem 25.1，`25-7`）

[▶ 2:11:49](https://youtu.be/fkButJ8DG64?t=7909)

電腦程式呼叫 `rand()` 產生的其實是**確定性數列** $x_1, x_2, \dots$，扣掉整數部分（取小數部分 $x_k - \lfloor x_k \rfloor \in [0, 1)$）來模擬均勻分布：

- **計數機率測度（counting probability measure）**：對 Borel 集 $A \subset [0, 1)$，
  $$
  \mu_n\left(A\right) \equiv \frac{\text{數列 } x_1, \dots, x_n \text{ 中滿足 } \left(x_k - \left\lfloor x_k \right\rfloor\right) \in A \text{ 的個數}}{n}.
  $$
- **定義**：若 $\mu_n \Rightarrow \mu$（$[0, 1)$ 上的均勻 Lebesgue 測度），則稱確定數列 $\{x_n\}$ 為 **uniformly distributed modulo 1**。
- **Theorem 25.1**：對**任意無理數 $\theta$**，等差數列 $\theta, 2\theta, 3\theta, 4\theta, \dots$ 為 uniformly distributed modulo 1！（若 $\theta$ 為有理數則會陷入有限週期、收斂到階梯離散分布；完整證明將於 Section 26 藉傅立葉級數與 **Weyl 準則**給出——見 [第 10 集](10-fourier-series-weyl-criterion-and-lindeberg-clt.md) §3！）

---

## 6. 一頁速查表

### 核心定理與證明核心一步

| 定理 | 敘述 | 證明關鍵一步 |
|---|---|---|
| Theorem 22.1（Etemadi SLLN） | 兩兩獨立同分布、期望值存在（含 $\pm\infty$）$\implies S_n/n \to E[X_1]$ w.p. 1 | 比例截尾 $Y_k = X_k\mathbf{1}_{[X_k\le k]}$；幾何子數列 $u_n = \lfloor\alpha^n\rfloor$；MCT 換序；等比和 $\le \frac{2\alpha}{\alpha-1}\frac{1}{x}$ 削回 $E[X_1]$；CCDF 證 $\sum \Pr[X_n\ne Y_n] \le E[X_1]$；非負夾擠填缺口 |
| 單邊 Laplace 反演（`22-15`–`22-18`） | $X \ge 0$：$F_X(y) = \lim_{s\to\infty}\sum_{k=0}^{\lfloor sy\rfloor}\frac{(-1)^k}{k!}s^k M_X^{(k)}(s)^+$ | 湊出 $G_{sx}(y/x)$＋正規化 Poisson 退化＋DCT；僅靠 $s < -s_0$ 即可唯一決定 cdf |
| Theorem 22.4（Kolmogorov 極大） | 獨立零均值有限變異數：$\Pr[\max_{k\le n}\lvert S_k\rvert \ge \alpha] \le \alpha^{-2}\operatorname{Var}[S_n]$ | 首次跨越互斥集 $A_k$；拆 $S_n = S_k + (S_n - S_k)$ 用獨立與零均值消交叉項 |
| Theorem 22.5（Etemadi 極大） | 獨立（無動差要求）：$\Pr[\max_{k\le n}\lvert S_k\rvert \ge 3\alpha] \le 3\max_{k\le n}\Pr[\lvert S_k\rvert \ge \alpha]$ | 依 $\lvert S_n\rvert \ge \alpha$ 拆解；$A_k \wedge [\lvert S_n\rvert < \alpha] \implies \lvert S_n - S_k\rvert > 2\alpha$；獨立＋加權平均 $\le \max$ |
| Theorem 22.6（`22-27`） | 獨立零均值、$\sum \operatorname{Var}[X_k] < \infty \implies \sum X_k$ a.s. 收斂 | Kolmogorov 極大不等式控尾端 $\sup_{k\ge 1}\lvert S_{n+k} - S_n\rvert$（見 ⚠️ 待確認） |
| Theorem 22.7（`22-32`） | 獨立級數：$\sum X_k$ a.s. 收斂 $\iff$ 依機率收斂 | Etemadi 極大不等式將 $\max$ 拉到機率外 |
| Theorem 22.8（三級數定理） | 獨立 $\sum X_n$ a.s. 收斂 $\iff$ 三個截尾級數收斂（對某／一切 $c>0$） | Rademacher 級數 $\sum a_n R_n$ a.s. 收斂 $\iff \sum a_n^2 < \infty$ |
| 依分布／模糊收斂（`25-1`–`25-7`） | $F_n \Rightarrow F$（連續點收斂）；$\mu_n \xrightarrow{v} \mu$（無點質量有限區間） | Ex. 14.4 不連續點 $0$ 收斂到 $1/2$；Ex. 25.1 質量逃至 $\infty$；Thm 23.2 Poisson 逼近需 $\max p_{n,k}\to 0$；Thm 25.1 無理數種子 mod 1 |

---

## 7. 與前後集數的連結

| 本集觀念 | 前後在哪裡用到 |
|---|---|
| CCDF 面積公式、兩兩獨立變異數可加性 | 直接承接 [第 06 集](06-glivenko-cantelli-expected-values-and-moment-inequalities.md) §2.2 與 §4.1，成為 Etemadi 證明兩大零件 |
| 幾何子數列 $u_n = \lfloor\alpha^n\rfloor$ ＋ 第一 Borel-Cantelli ＋ 極大不等式 | 承接 [第 01 集](01-the-law-of-large-numbers.md) 與 [第 03 集](03-chernoff-theorem-and-law-of-the-iterated-logarithm.md)，並再次出現於 [第 12 集](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md) 的 **Ninness 強大數法則**（Billingsley 12.2 極大不等式） |
| Kolmogorov 0-1 律 | 用於 [第 12 集](12-canonical-measure-ninness-slln-brownian-motion-and-berry-esseen.md) 證明布朗運動 $\sup W_n = \infty, \inf W_n = -\infty$ |
| Section 25 依分布收斂、vague convergence、Theorem 25.1 | 直接銜接 [第 08 集](08-convergence-in-distribution-and-characteristic-functions.md)（Mapping theorem、Skorohod、Helly、特徵函數）與 [第 10 集](10-fourier-series-weyl-criterion-and-lindeberg-clt.md)（Weyl 準則證明 Theorem 25.1） |
| Theorem 23.2（Poisson 逼近與 $\max p_{n,k} \to 0$） | 直接銜接 [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) 的無窮可分分布與 Lindeberg 條件 |

---

## 附：本集一句話總結

> **這堂課把「獨立和」的經典工具推到極致：Etemadi 用比例截尾與幾何子數列把強大數法則降到只需兩兩獨立與一階動差，Kolmogorov 與 Etemadi 兩大極大不等式用首次跨越切割撐起整套隨機級數收斂理論（含三級數充要條件），最後切入通訊真正夠用的「依分布收斂」——只看連續點，既容得下 Poisson 逼近，也替亂數產生器的模 1 均勻分布與後續中央極限定理打開大門。**

---

## ⚠️ 待確認清單

1. **上課日期待補**：逐字稿與講義均未記載實際錄影日期，暫以 `待補` 標註。
2. **講義 `22-27`–`22-29`（Theorem 22.6）之兩處細節**：
   - 講義條件寫「pair-wise independent」，但 `22-28` 證明中套用的 Kolmogorov 極大不等式（Theorem 22.4）需要**完全獨立**（以保 $S_k \mathbf{1}_{A_k} \perp (S_n - S_k)$）；
   - 講義 `22-27`–`22-29` 實際證出的是部分和有界 $\Pr[\max_{k\ge 1}|S_{n+k}| < \infty] = 1$，而非部分和收斂；改將 Kolmogorov 極大不等式套在尾端差 $\Pr[\sup_{k\ge 1}|S_{n+k} - S_n| \ge \varepsilon] \le \varepsilon^{-2}\sum_{k=n+1}^\infty \operatorname{Var}[X_k] \to 0$ 即可補齊 a.s. Cauchy 收斂。
3. **講義 `22-37` 措辭細節**：由 $\sum_{n=1}^\infty \mathbf{1}_{[|a_n| > c]} < \infty$ 推得僅有有限個 $n$ 超過 $c$，即 $\{a_n\}$ 全體有界（講義末行寫作「bounded infinitely often in $n$」，應指對所有夠大的 $n$ 皆有界，亦即整列有界）。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec07 錄影逐字稿（whisper large-v3-turbo，2:17:21）與講義 `6.pdf`（Section 22，`22-1`–`22-37`）、`7.pdf`（Section 25，`25-1`–`25-7`）整理。*
