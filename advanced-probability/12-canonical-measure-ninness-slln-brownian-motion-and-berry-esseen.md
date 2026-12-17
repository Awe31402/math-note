---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 12
lecture: Lec12
date: 待補
video: https://youtu.be/qBecd6V5lUw
notes: '講義 `10.pdf`（Section 28）`28-20` ～ `28-25`；`11.pdf`（Ninness''s SLLN）`N-1` ～ `N-12`；`12.pdf`（Section 37: Brownian Motion）`37-1` ～ `37-29`；`13.pdf`（Berry-Esseen Theorem）`BE-2` ～ `BE-8`'
---

# 第 12 集 · Lec12：無窮可分分布收尾、Ninness 強大數法則、布朗運動、Berry-Esseen 定理 [▶ 影片](https://youtu.be/qBecd6V5lUw)

← 上一集：[11](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[13](13-berry-esseen-proof-and-basic-order-statistics.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 12 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:08:11，whisper large-v3-turbo）＋ 講義 `10.pdf` `28-20`–`28-25`、`11.pdf` `N-1`–`N-12`、`12.pdf` `37-1`–`37-29`、`13.pdf` `BE-2`–`BE-8`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：逐字稿第一行（`[00:00]`）開頭是一串亂碼（「plume議,經濟和…ボト轢雷承、Fraer Law Simpscios Reكم」），應是錄影開頭的雜音，略過。whisper 將「Poisson」聽成「波以松」，「point mass」聽成「Point Max」，「Cauchy」聽成「culture / cultry / Koch」，「Helly's theorem」聽成「Haley Theorem / Helitheum / Helithyr / 黑力線」，「lemma」聽成「lama」，「Taylor」聽成「Tiler / tether / 態度 / 胎勒」，「Riemann integrable」聽成「Reimann-Integrable / 李曼可基」，「canonical measure」聽成「Canonical Major」，「measure」常聽成「major」，「Ninness」聽成「Ninnis / Ninus / Nenum」，「autocorrelation」聽成「autochrome / coallation」，「uncorrelated」聽成「unquellated / uncoated」，「wide-sense stationary」聽成「Y-Sense / Wisen Stationary」，「Borel-Cantelli lemma」聽成「Barrell cantilemma / beryl kinellium / Boreal Cantilemma / Beryl Canolema」，「Chebyshev」聽成「財皮學 / Trevyshevnikradi」，「Kolmogorov」聽成「Komagroff / Komagorov / comagraph / Comagro / Comargrum」，「Brownian motion」聽成「Bronnier Motion / Brownia Motion / Bronny Emotion / Browning motion / Branding Motion / Brown Emotion」，「Wiener process」聽成「Winer process」，「Einstein」大致正確，「probability space」聽成「propriet space / privile space」，「Borel set」聽成「barray set / barrill set / Barreal set / baryal」，「Vitali」聽成「Vatelli」，「Jacobian」聽成「Jacobean」，「irregularity」聽成「irregulality / Irregulity」，「white noise」聽成「why noise」，「stopping time」大致正確，「Markov」大致正確，「reflection principle」大致正確，「Skorohod embedding theorem」聽成「scorehole / Scalholt / scrollhole embedding theorem」，「Noah effect」聽成「noir effect / Nah 方舟」，「order statistics」聽成「Older 實體 / Alder City」，「Berry-Esseen theorem」聽成「Berry Asynthere / Berrylson Theorem / 比爾森 / barrows 寄人」，「Esseen」聽成「Assim」，「Feller」聽成「Feather」，「Beek」聽成「必可」，「Lyapunov」聽成「Liapunov / Leopold」，「Gaussian（高斯）」聽成「高選 / 高宣 / 高尋 / 高濕 / 高師」，「zero mean」聽成「GeoMin」，「approximation」聽成「apprasmation / Aplosimate」，「convolution」聽成「commolution」，「bandlimited」聽成「Benelibit」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集把整門課的「極限定理」主線收尾。(1) **Theorem 28.3 證完**：把 $\sum_k(\varphi_{X_{n,k}} - 1)$ 寫成對新測度 $\mu_n$ 的積分，用**有限測度版的 Helly 定理**取出 vaguely 收斂的子序列，得到 canonical measure $\mu$；老師也解釋了 canonical form 其實就是 $\log\varphi$ 的一階 Taylor 展開。再看雙邊指數、中心化指數、中心化 Gamma 的 canonical measure，以及**變異數無限的 Cauchy** 要用另一種形式。(2) **Ninness 強大數法則**（IEEE Trans. Automatic Control, 2000）：不要獨立、不要不相關、不要 stationary，只要「任意視窗內的二階動差總和 $\le C(j - i)^\beta$」，就有 $\frac{1}{n^\alpha}\sum X_k \to 0$ a.s.；例子：雜訊的功率頻譜密度有界，樣本平均就是一致估計。(3) **布朗運動**（Section 37）：泛函中央極限定理（Functional CLT）、歷史、三個公設、動差與聯合密度、路徑連續、尺度變換 $\frac{1}{c}W_{c^2t}$ 與時間反轉 $tW_{1/t}$、**$\sup W_n = \infty$、$\inf W_n = -\infty$ ⇒ 原點不可微**、strong Markov、反射原理、Skorohod embedding。(4) **Berry-Esseen 定理**：CLT 收斂多快？$\sup_x|F_n(x) - \Phi(x)| \le C\frac{\beta_3}{\sigma^3\sqrt{n}}$，只靠前三階動差；老師用**濾波器**的觀點改寫證明，這集只講到證明的想法。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Theorem 28.3 的證明收尾（`28-20`–`28-22`）](#1-theorem-283-的證明收尾28-2028-22)
  - [1.1 canonical form 從哪裡來：$\log\varphi$ 的一階 Taylor 展開](#11-canonical-form-從哪裡來logvarphi-的一階-taylor-展開)
  - [1.2 定義 $\mu_n$ 並用 Helly 取極限（`28-20`–`28-22`）](#12-定義-mu_n-並用-helly-取極限28-2028-22)
- [2. 極限律的例子與 Cauchy（`28-23`–`28-25`）](#2-極限律的例子與-cauchy28-2328-25)
- [3. Ninness 強大數法則（`N-1`–`N-12`）](#3-ninness-強大數法則n-1n-12)
  - [3.1 動機與定理（`N-1`–`N-2`）](#31-動機與定理n-1n-2)
  - [3.2 例子 1：慢慢衰減的相關性（`N-7`–`N-10`）](#32-例子-1慢慢衰減的相關性n-7n-10)
  - [3.3 例子 2：功率頻譜密度有界（`N-11`–`N-12`）](#33-例子-2功率頻譜密度有界n-11n-12)
  - [3.4 證明（`N-2`–`N-6`）](#34-證明n-2n-6)
- [4. 布朗運動（Section 37，`37-1`–`37-29`）](#4-布朗運動section-3737-137-29)
  - [4.1 泛函中央極限定理（Theorem 37.8，`37-29`）](#41-泛函中央極限定理theorem-37837-29)
  - [4.2 歷史（`37-1`–`37-2`）](#42-歷史37-137-2)
  - [4.3 定義：三個公設（`37-3`–`37-4`）](#43-定義三個公設37-337-4)
  - [4.4 動差與聯合密度（`37-5`–`37-8`）](#44-動差與聯合密度37-537-8)
  - [4.5 第四個公設：路徑連續；可測性（`37-9`–`37-10`）](#45-第四個公設路徑連續可測性37-937-10)
  - [4.6 不規則性：尺度變換與時間反轉（`37-11`–`37-18`）](#46-不規則性尺度變換與時間反轉37-1137-18)
  - [4.7 $\sup W_n = \infty$、$\inf W_n = -\infty$ ⇒ 不可微（`37-19`–`37-25`）](#47-sup-w_n--infty-inf-w_n---infty--不可微37-1937-25)
  - [4.8 其他變換與 Skorohod embedding（`37-26`–`37-28`）](#48-其他變換與-skorohod-embedding37-2637-28)
- [5. Berry-Esseen 定理（`BE-2`–`BE-8`）](#5-berry-esseen-定理be-2be-8)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場：這門課的目的；canonical form 統合 Poisson 與高斯 | [▶ 00:00](https://youtu.be/qBecd6V5lUw?t=0) | `28-4`（回顧） |
| Theorem 28.3 證明收尾：$\mu_n$、Helly、子序列極限唯一 | [▶ 03:06](https://youtu.be/qBecd6V5lUw?t=186) | `28-20`–`28-22` |
| 雙邊指數、中心化指數、中心化 Gamma、Cauchy | [▶ 17:00](https://youtu.be/qBecd6V5lUw?t=1020) | `28-23`–`28-25` |
| Ninness 強大數法則：定理、兩個例子、證明 | [▶ 22:41](https://youtu.be/qBecd6V5lUw?t=1361) | `N-1`–`N-12` |
| 布朗運動：泛函 CLT、歷史、三個公設、動差與密度 | [▶ 47:15](https://youtu.be/qBecd6V5lUw?t=2835) | `37-1`–`37-8`、`37-29` |
| 路徑連續、可測、尺度變換、時間反轉 | [▶ 1:07:50](https://youtu.be/qBecd6V5lUw?t=4070) | `37-9`–`37-18` |
| $\sup\lvert W_n\rvert = \infty$、Kolmogorov 0-1 律、不可微 | [▶ 1:27:24](https://youtu.be/qBecd6V5lUw?t=5244) | `37-19`–`37-25` |
| strong Markov、反射原理、Skorohod embedding、回到泛函 CLT | [▶ 1:44:28](https://youtu.be/qBecd6V5lUw?t=6268) | `37-26`–`37-29` |
| Berry-Esseen 定理與濾波器的證明想法 | [▶ 1:51:11](https://youtu.be/qBecd6V5lUw?t=6671) | `BE-2`–`BE-8` |

---

## 1. Theorem 28.3 的證明收尾（`28-20`–`28-22`）

[▶ 00:00](https://youtu.be/qBecd6V5lUw?t=0)

【口頭】這門課一開始就說是介紹性的課：做理論需要背景知識，但常常沒有課程做系統性的基礎介紹，這門課就補這個部分，讓大家對大數法則、中央極限定理有更完整的認識。

【口頭】[▶ 00:32](https://youtu.be/qBecd6V5lUw?t=32) 第 28 章用一個公式統合了「獨立小現象的所有可能極限」：

$$
\varphi(t) = \exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\}.
$$

- 這個式子**不是唯一的寫法**，只是找到了一種。
- 過去沒想過 Poisson 和高斯可以統合在一個公式裡。上週習題請大家代了三個點質量（$0$、$+1$、$-1$）練習。很多 $\mu$ 都可以用點質量逼近，所以大部分分布很可能是 Poisson 和高斯的組合。
- [▶ 02:06](https://youtu.be/qBecd6V5lUw?t=126) 前提：封閉體系、總能量（二階動差）固定、不停細分、個別獨立、個別份量（比例）不能太大。Lindeberg 條件成立就收斂到高斯。上次習題：儀器只能看到 $-1000$ 到 $1000$ 時，Lindeberg 條件成立，看到的就是高斯；除非有更好的儀器，才可能看到 Cauchy。

### 1.1 canonical form 從哪裡來：$\log\varphi$ 的一階 Taylor 展開

[▶ 03:36](https://youtu.be/qBecd6V5lUw?t=216)

上次證到（第 11 集 §8）：

$$
\varphi(t) = \lim_{n \to \infty}\varphi_{S_n}(t) = \lim_{n \to \infty}\exp\left\{\sum_{k=1}^{r_n}\left(\varphi_{X_{n,k}}(t) - 1\right)\right\}.
$$

【口頭】這個形式不是空穴來風。把特徵函數寫成 $\exp\{\log\varphi\}$，而 $\log a$ 不能在原點展開，要寫成 $\log\left(1 + (a - 1)\right)$ 再展開：

$$
\log\varphi_{X_{n,k}}(t) = \log\left(1 + \left(\varphi_{X_{n,k}}(t) - 1\right)\right) = \sum_{v=1}^{\infty}\frac{(-1)^{v-1}}{v}\left(\varphi_{X_{n,k}}(t) - 1\right)^v.
$$

只取 $v = 1$ 那一項，就是 $\varphi_{X_{n,k}} - 1$。[▶ 05:41](https://youtu.be/qBecd6V5lUw?t=341) 要這個近似準，$v \ge 2$ 的項要非常小——這就是三個條件（零均值、個別比例最大的趨近 $0$、總和有限）讓二階項變小的原因。不要去背數學式子，要理解它的出發點還是 **Taylor 展開**。

### 1.2 定義 $\mu_n$ 並用 Helly 取極限（`28-20`–`28-22`）

[▶ 07:14](https://youtu.be/qBecd6V5lUw?t=434)

**Step 1：加上一次項，換成對 $\mu_n$ 的積分**（`28-20`）。令 $F_{n,k}$ 是 $X_{n,k}$ 的 cdf。

$$
\begin{aligned}
\sum_{k=1}^{r_n}\left(\varphi_{X_{n,k}}(t) - 1\right)
&= \sum_{k=1}^{r_n}\int\left(e^{itx} - 1\right)dF_{n,k}(x)
= \sum_{k=1}^{r_n}\int\left(e^{itx} - 1 - itx\right)dF_{n,k}(x) \qquad \left(E\left[X_{n,k}\right] = 0\right) \\
&= \int\left(e^{itx} - 1 - itx\right)\sum_{k=1}^{r_n}dF_{n,k}(x)
= \int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu_n(dx),
\end{aligned}
$$

其中

$$
\mu_n(-\infty, x] = \int_{-\infty}^{x}\mu_n(dy) = \int_{-\infty}^{x}\sum_{k=1}^{r_n}y^2\,dF_{n,k}(y).
$$

- 【口頭】$\varphi - 1$ 相當於 $e^{itx}$ 的 Taylor 展開只展到零次項；要用二次項去 bound，必須展到一次項，所以**加上 $-itx$**。因為 $E[X_{n,k}] = 0$（Property 1），加上去不改變值。這是第一個條件的用途。
- 再把 summation 和積分互換，得到新的測度 $\mu_n$。
- $\mu_n(\mathbb{R}) = \sum_k E[X_{n,k}^2] = s_n^2$，由 Property 3 **一致有界**，所以 $\mu_n$ 是有限測度。【口頭】[▶ 08:45](https://youtu.be/qBecd6V5lUw?t=525) 能量如果爆到無限大（例如 Cauchy），就不是這個形式。

**Step 2：Helly 定理**（`28-21`）[▶ 09:15](https://youtu.be/qBecd6V5lUw?t=555)

**Theorem 25.9（Helly）**：任何 cdf 序列 $\{F_n\}$ 都有子序列 $\{F_{n_k}\}$ 和一個非遞減、右連續的函數 $F$（**不一定是 cdf**），使 $F_{n_k}(x) \to F(x)$ 對 $F$ 的每個連續點成立。

【口頭】[▶ 09:46](https://youtu.be/qBecd6V5lUw?t=586) 在很混沌、沒有任何規律的世界裡，Helly 說你一定可以選一小群人，他們會產生規律（一個收斂的子序列）。但它沒告訴你這個規律一定是 distribution（兩端不一定趨近 $0$ 與 $1$），可能只是 vague 的極限。只在極限的**連續點**談收斂，不連續點分不出來。

**Helly 定理（有限測度版）**：對任何有限測度序列 $\{\mu_n\}$，存在子序列 $\{\mu_{n_k}\}$ 與測度 $\mu$，使 $\mu_{n_k}(-\infty, x] \to \mu(-\infty, x]$ 對 $\mu(-\infty, x]$ 的每個連續點成立（vague 收斂）。

**Lemma**（`28-21`，第 11 集 `28-8` 用過）：若 $\mu_n \xrightarrow{v} \mu$ 且 $\sup_n\mu_n(\mathbb{R}) < \infty$，則對每個連續、且 $\lim_{|x| \to \infty}f(x) = 0$ 的實函數 $f$，$\int f\,d\mu_n \to \int f\,d\mu$。

【口頭】[▶ 11:22](https://youtu.be/qBecd6V5lUw?t=682) 兩個條件的意義：總量有限、不衝到無限大（所以可以用有界收斂定理）；$f$ 在無限遠要趨近 $0$，否則例如在外面一直趨近 $0.2$，積到無限大總積分可能爆掉。要連續，是因為做極限時希望是 Riemann 可積、討論的是區間。

**Step 3：驗證條件**（`28-22`）[▶ 13:56](https://youtu.be/qBecd6V5lUw?t=836)

- $\sup_j\mu_{n_j}(\mathbb{R}) = \sup_js_{n_j}^2 \le \sup_ns_n^2 < \infty$（Property 3）。
- $f(x) = \left(e^{itx} - 1 - itx\right)\frac{1}{x^2}$ 在無限遠趨近 $0$：由三顆星不等式（$n = 1$），
  $$
  \lim_{|x| \to \infty}\left|e^{itx} - 1 - itx\right|\frac{1}{x^2} \le \lim_{|x| \to \infty}\frac{1}{x^2}\min\left\{\frac{|tx|^2}{2!},\ \frac{2|tx|}{1!}\right\} \le \lim_{|x| \to \infty}\frac{2|t|}{|x|} = 0.
  $$
  【口頭】這就解釋了為什麼要選 $\frac{1}{x^2}$：用 Taylor 展開帶餘項 bound 之後，乘上 $\frac{1}{x^2}$ 就剩 $\frac{1}{|x|}$，趨近 $0$。（在原點附近則用二次的那個 bound，$f$ 有界。）

所以對 vague 極限 $\mu$：

$$
\lim_{j \to \infty}\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu_{n_j}(dx) = \int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx).
$$

**Step 4：子序列極限 = 整個序列的極限**[▶ 14:56](https://youtu.be/qBecd6V5lUw?t=896)。由 Step 1，整個序列 $\exp\left\{\int(\cdots)\frac{1}{x^2}\mu_n(dx)\right\} \to \varphi(t)$；子序列的極限一定和整個序列的極限相同（$a_n \to a$ 且 $a_{n_j} \to b$ ⇒ $a = b$）。所以

$$
\varphi(t) = \exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\,\mu(dx)\right\},
$$

而 $\mu(\mathbb{R}) \le \sup_n\mu_n(\mathbb{R}) < \infty$ 是有限測度。$\blacksquare$

【口頭】[▶ 15:29](https://youtu.be/qBecd6V5lUw?t=929) 一開始根本不知道 $\mu$ 在哪裡，只定義了 $\mu_n$；這個證明就是要證 $\mu$ **存在**——用子序列（例如 $1, 3, 5, 7$ 或 $2, 4, 6, 8$）把它找出來。這是很 technical 的部分，重點是用嚴謹的想法看 CLT，了解 CLT 其實很廣。

（以下**不是逐字稿內容**，是補一個細節：Step 4 是在指數裡面比較。嚴格來說，由 $\exp\{a_n\} \to \varphi(t)$ 和 $a_{n_j} \to b$ 可得 $\exp\{b\} = \varphi(t)$，這就是要的結論，不需要對 $\log$ 取分支。）

---

## 2. 極限律的例子與 Cauchy（`28-23`–`28-25`）

[▶ 17:00](https://youtu.be/qBecd6V5lUw?t=1020)

【口頭】舉幾個例子，讓大家知道廣義的極限分布長什麼樣子，看到就不會太驚訝。

#### 雙邊指數（`28-23`）[▶ 17:30](https://youtu.be/qBecd6V5lUw?t=1050)

pdf $\frac{1}{2}e^{-|x|}$，特徵函數 $\frac{1}{1 + t^2}$。定義 canonical measure

$$
\mu(-\infty, x] = \int_{-\infty}^{x}|y|e^{-|y|}\,dy,\qquad \mu(\mathbb{R}) = \int_{-\infty}^{\infty}|y|e^{-|y|}\,dy = 2 < \infty.
$$

代入（$x < 0$ 的部分代 $x \to -x$）：

$$
\begin{aligned}
\exp\left\{\int_{-\infty}^{\infty}\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}|x|e^{-|x|}\,dx\right\}
&= \exp\left\{\int_0^\infty\left(e^{-itx} - 1 + itx\right)\frac{1}{x}e^{-x}\,dx + \int_0^\infty\left(e^{itx} - 1 - itx\right)\frac{1}{x}e^{-x}\,dx\right\} \\
&= \exp\left\{\int_0^\infty\frac{2\left[\cos(tx) - 1\right]}{x}e^{-x}\,dx\right\}
= \exp\left\{-\log(1 + t^2)\right\} = \frac{1}{1 + t^2}.
\end{aligned}
$$

（以下**不是逐字稿內容**，是補最後一個等號的理由：令 $g(t) = \int_0^\infty\frac{\cos(tx) - 1}{x}e^{-x}dx$，$g(0) = 0$，對 $t$ 微分得 $g'(t) = -\int_0^\infty\sin(tx)e^{-x}dx = -\frac{t}{1 + t^2}$，所以 $g(t) = -\frac{1}{2}\log(1 + t^2)$，乘以 $2$ 得 $-\log(1 + t^2)$。）

【口頭】[▶ 18:01](https://youtu.be/qBecd6V5lUw?t=1081) 所以小現象、密閉空間、有限能量，**確實可能**看到不是高斯的極限（雙邊指數，變異數 $2 = \mu(\mathbb{R})$）。平常看不到，是因為大部分裝置觀察時 Lindeberg 條件成立；要刻意製造才看得到。

#### 中心化指數（`28-24`）[▶ 19:02](https://youtu.be/qBecd6V5lUw?t=1142)

$Y$ 的 pdf 是 $e^{-y}$（$y \ge 0$），$E[e^{itY}] = \frac{1}{1 - it}$。因為要零均值（Property 1），令 $X = Y - 1$（centered），$E[e^{itX}] = \frac{e^{-it}}{1 - it}$。取 $\mu(dx) = xe^{-x}\,dx$（$x \ge 0$），$\mu(\mathbb{R}) = 1 < \infty$：

$$
\exp\left\{\int_0^\infty\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}xe^{-x}\,dx\right\}
= \exp\left\{\int_0^\infty\left(e^{itx} - 1\right)\frac{e^{-x}}{x}\,dx\right\}\exp\left\{-it\int_0^\infty e^{-x}\,dx\right\}
= \frac{1}{1 - it}\cdot e^{-it}.
$$

（以下**不是逐字稿內容**，是補中間一步：同上用對 $t$ 微分的方法，$\frac{d}{dt}\int_0^\infty(e^{itx} - 1)\frac{e^{-x}}{x}dx = i\int_0^\infty e^{(it - 1)x}dx = \frac{i}{1 - it}$，積分得 $-\log(1 - it)$。）

#### 中心化 Gamma 與 Cauchy（`28-25`）[▶ 20:04](https://youtu.be/qBecd6V5lUw?t=1204)

- **中心化 Gamma** 也是無窮可分的，$\mu(dx) = uxe^{-x}\,dx$（$x > 0$）。【口頭】通訊上的 Gamma fading，背後也可以解釋成小現象形成的。
- **Cauchy** [▶ 20:35](https://youtu.be/qBecd6V5lUw?t=1235) 是無窮可分的，但**二階動差無限**（一階動差也不存在，所以不能有 $-itx$），不在 Theorem 28.1–28.3 的範圍內，canonical form 要換一種：
  $$
  \exp\left\{\int\left(e^{itx} - 1\right)\mu(dx)\right\}\exp\left\{\int\left(e^{itx} - 1 - itx\right)\frac{1}{x^2}\mu(dx)\right\}
  = \exp\left\{\int\left(e^{itx} - 1 - \frac{itx}{1 + x^2}\right)\frac{1 + x^2}{x^2}\,\mu(dx)\right\} = e^{-|t|},
  \qquad \mu(dx) = \frac{dx}{\pi(1 + x^2)}.
  $$
- **無窮可分特徵函數的乘積還是無窮可分**。

【口頭】[▶ 21:06](https://youtu.be/qBecd6V5lUw?t=1266) 特徵函數相乘就是 time domain 相加：$X_1 + \cdots + X_n$ 加上 $Z_1 + \cdots + Z_n$，就是 $(X_1 + Z_1) + \cdots + (X_n + Z_n)$（都獨立時）。所以高斯加 Poisson 可以慢慢逼近很多分布。[▶ 21:38](https://youtu.be/qBecd6V5lUw?t=1298) Cauchy 的形式拆開來看，就是**兩個 Taylor 展開形式相乘**：一個是原來高斯、Poisson 的 family，另一個是沒有一階動差、所以不能有 $-itx$ 的新 family（只到 $e^{itx} - 1$）。也可以證明所有沒有二階動差的都能用這種形式表示——又是一個統一論。所以 canonical form 不唯一。

（以下**不是逐字稿內容**，是補 $e^{-|t|}$ 的驗算：$\frac{1 + x^2}{x^2}\cdot\frac{1}{\pi(1 + x^2)} = \frac{1}{\pi x^2}$；被積函數的虛部 $\frac{\sin(tx)}{\pi x^2} - \frac{t}{\pi x(1 + x^2)}$ 是奇函數，積分為 $0$；實部 $\int\frac{\cos(tx) - 1}{\pi x^2}dx = -\frac{1}{\pi}\cdot\pi|t| = -|t|$。）

---

## 3. Ninness 強大數法則（`N-1`–`N-12`）

### 3.1 動機與定理（`N-1`–`N-2`）

[▶ 22:41](https://youtu.be/qBecd6V5lUw?t=1361)

【口頭】這是老師看到覺得有趣的論文，做了一些修改：B. Ninness, "Strong laws of large numbers under weak assumptions with applications," *IEEE Trans. Automatic Control*, vol. 45, no. 11, pp. 2117–2122, 2000（控制領域相當好的期刊，單一作者）。

**動機（`N-1`）**：

- 強大數法則是系統估計、識別策略分析的重要工具（instrumental）。
- 但獨立、甚至不相關的條件，從工程角度看**限制太強**。【口頭】[▶ 24:43](https://youtu.be/qBecd6V5lUw?t=1483) 控制上很多因素彼此都有關聯，觀察明明是 dependent，怎麼能硬套 i.i.d. 的結果？
- Ninness 證明：即使**非 stationary**、相依結構很一般，SLLN 仍然成立。【口頭】通訊上我們不了解雜訊，但通常知道它的**功率頻譜密度**；只要告訴我這個，就能判斷大數法則成不成立。

#### Theorem（Ninness，`N-2`）[▶ 25:14](https://youtu.be/qBecd6V5lUw?t=1514)

$\{X_n\}$ 是隨機變數序列，**不一定零均值**，相關結構任意（**不一定 stationary**），只要存在 $C < \infty$ 與 $\beta > 1$ 使

$$
\sum_{k=i+1}^{j}\sum_{\ell=i+1}^{j}E\left[X_kX_\ell\right] \le C(j - i)^\beta,\qquad \forall\,0 \le i \le j.
$$

則對任何 $\alpha > \frac{\beta}{2}$，

$$
\frac{1}{n^\alpha}\sum_{k=1}^{n}X_k \xrightarrow{\text{a.s.}} 0,\qquad n \to \infty.
$$

【口頭】[▶ 26:19](https://youtu.be/qBecd6V5lUw?t=1579)
- 大數法則真正需要的是**二階動差**——能量的關係，兩兩之間的相關（通訊上叫 autocorrelation）。$E[X_kX_\ell]$ 是「我影響你的能量」。
- 左邊是在一個**視窗** $(i, j]$ 裡把所有兩兩相關加起來；要求它的成長被 $(j - i)^\beta$ 控制。$\beta = 1$ 是線性成長，$\beta = 2$ 是二次成長。例如視窗 $3$ 到 $6$，就是 $3^\beta$；$3$ 到 $8$ 就是 $5^\beta$。
- 結論是 almost surely（with probability 1）收斂。
- [▶ 27:53](https://youtu.be/qBecd6V5lUw?t=1673) 要證強大數法則，只有兩個工具：**第一、第二 Borel-Cantelli 引理**。

### 3.2 例子 1：慢慢衰減的相關性（`N-7`–`N-10`）

[▶ 28:24](https://youtu.be/qBecd6V5lUw?t=1704)

觀察 $y_n = \theta + v_n$，$\theta$ 是要估計的未知常數，$v_n$ 是雜訊，

$$
E\left[v_nv_m\right] = \frac{1 + |n - m|^p}{1 + |n - m|^q},\qquad q > 1,\ 0 \le p < 1.
$$

【口頭】[▶ 28:54](https://youtu.be/qBecd6V5lUw?t=1734)
- 雜訊**不需要獨立、不需要不相關、不需要零均值**。老師把條件改得簡單一點（講義版本可能和原論文不同）。
- 只和 $n - m$ 有關，有點像 wide-sense stationary。例如 $p = \frac{1}{2}$、$q = 2$。
- 兩個雜訊距離越遠，能量影響越小，但**衰減可以非常慢**（$q = 1.01$、$p = 0.99$）。合理的前提只是：距離越遠影響越小（$n = 1$ 和 $m = 1000$ 應該很小）。

用 $\hat{\theta} = \frac{1}{n}\sum_{k=1}^{n}y_k$ 估計，誤差 $\theta_e = \hat{\theta} - \theta = \frac{1}{n}\sum_{k=1}^{n}v_k$。令 $S_j = v_1 + \cdots + v_j$、$m = j - i$（$j > i$）：

$$
\begin{aligned}
E\left[|S_j - S_i|^2\right]
&= \sum_{k=i+1}^{j}\sum_{\ell=i+1}^{j}E\left[v_kv_\ell\right]
= \sum_{k=1}^{m}\sum_{\ell=1}^{m}\frac{1 + |k - \ell|^p}{1 + |k - \ell|^q}
\qquad\text{（只和差有關，視窗平移到 } 1..m\text{）} \\
&= m + 2\sum_{k=1}^{m}\sum_{\ell=1}^{k-1}\frac{1 + (k - \ell)^p}{1 + (k - \ell)^q}
\qquad\text{（對角線 } k = \ell \text{ 每項是 } 1\text{；上下對稱）} \\
&\le m + 2\sum_{k=1}^{m}\sum_{\ell=1}^{k-1}\frac{2(k - \ell)^p}{1 + (k - \ell)^q}
\qquad\left(k - \ell \ge 1,\ p \ge 0 \Rightarrow 1 \le (k - \ell)^p\right) \\
&\le m + 4m^p\sum_{k=1}^{m}\sum_{\ell=1}^{k-1}\frac{1}{1 + (k - \ell)^q}
\qquad\left((k - \ell)^p \le m^p\right) \\
&= m + 4m^p\sum_{u=1}^{m}(m - u)\frac{1}{1 + u^q}
\le m + 4m^{p+1}\sum_{u=1}^{m}\frac{1}{1 + u^q}
\le m + 4m^{p+1}\int_0^m\frac{du}{1 + u^q} \\
&\le m + 4m^{p+1}\left(1 + \int_1^m\frac{du}{u^q}\right)
= m + 4m^{p+1}\cdot\frac{q - m^{1-q}}{q - 1}
\le m^{p+1} + \frac{4q}{q - 1}m^{p+1} = \frac{5q - 1}{q - 1}m^{p+1}.
\end{aligned}
$$

- 換成 $u = k - \ell$ 的單和：差為 $u$ 的 $(k, \ell)$ 有 $m - u$ 對。
- 和換成積分：$\frac{1}{1 + u^q}$ 在 $u \ge 0$ 遞減，所以 $\sum_{u=1}^{m} \le \int_0^m$。
- $\int_0^1\frac{du}{1 + u^q} \le 1$；$\int_1^m\frac{du}{1 + u^q} \le \int_1^m u^{-q}du = \frac{m^{1-q} - 1}{1 - q}$。
- 最後 $m \le m^{p+1}$，且 $q > 1$ 時 $-\frac{4}{q - 1}m^{p-q+2} \le 0$ 可以丟掉。

所以 $\beta = p + 1 \in [1, 2)$、$C = \frac{5q - 1}{q - 1}$。取 $\alpha = 1 > \frac{p + 1}{2} = \frac{\beta}{2}$，由 Ninness 定理（`N-10`）：

$$
\theta_e = \hat{\theta} - \theta = \frac{1}{n}\sum_{k=1}^{n}v_k \to 0\qquad\text{with probability } 1.
$$

【口頭】[▶ 30:56](https://youtu.be/qBecd6V5lUw?t=1856) 雜訊很強（$q = 1.01$、$p = 0.99$），但觀察到 1 萬、2 萬、3 萬筆時，雜訊的影響會被削弱。[▶ 33:01](https://youtu.be/qBecd6V5lUw?t=1981) 推導都只是變形和簡化，細節講義寫得很清楚；**原論文最後一步有一點錯誤**，所以老師改了，改的步驟在投影片上用紅色標出。大數法則的要求其實沒有書上傳統介紹的那麼強。

（以下**不是逐字稿內容**，是補一個細節：$p = 0$ 時 $\beta = 1$，不滿足定理要求的 $\beta > 1$；但 $m^{p+1} = m \le m^{\beta'}$ 對任何 $\beta' \in (1, 2)$ 都成立，所以改用 $\beta'$（例如 $1.5$），$\alpha = 1 > \frac{\beta'}{2}$ 仍然成立，結論不變。）

### 3.3 例子 2：功率頻譜密度有界（`N-11`–`N-12`）

[▶ 34:04](https://youtu.be/qBecd6V5lUw?t=2044)

設 $\{v_n\}$ **wide-sense stationary**（期望值不隨時間改變、自相關函數只和時間差有關），**功率頻譜密度有界**：$S_v(f) \le P$。【口頭】能量有限的雜訊，控制、通訊上碰到的雜訊大多如此。

$$
\begin{aligned}
E\left[|S_j - S_i|^2\right]
&= \sum_{k=1}^{m}\sum_{\ell=1}^{m}R_v(k - \ell)
= \sum_{k=1}^{m}\sum_{\ell=1}^{m}\int_{-1/2}^{1/2}S_v(f)e^{i2\pi(k - \ell)f}\,df
= \int_{-1/2}^{1/2}S_v(f)\left|\sum_{k=1}^{m}e^{i2\pi kf}\right|^2df \\
&\le P\int_{-1/2}^{1/2}\sum_{k=1}^{m}\sum_{\ell=1}^{m}e^{i2\pi(k - \ell)f}\,df = Pm.
\end{aligned}
$$

（自相關是功率頻譜密度的逆傅立葉轉換，`N-12`：$R_v[k] = \int_{-1/2}^{1/2}S_v(f)e^{i2\pi kf}df$；$\int_{-1/2}^{1/2}e^{i2\pi(k-\ell)f}df$ 只有 $k = \ell$ 時是 $1$。）

所以 $\alpha = 1$，$\theta_e = \frac{1}{n}\sum v_k \to 0$ w.p. 1。

【口頭】[▶ 35:37](https://youtu.be/qBecd6V5lUw?t=2137) 只要雜訊的功率頻譜密度有界（不爆到無限大），估計在 $n \to \infty$ 時就很準。大數法則不需要很強的條件，在一般通訊的世界也成立。

（以下**不是逐字稿內容**，是補一個細節：講義這裡寫「$\alpha = 1 > \frac{1}{2} = \frac{\beta}{2}$」，即取 $\beta = 1$，但定理要求 $\beta > 1$。修正方法同例子 1：$Pm \le Pm^{\beta'}$（$m \ge 1$，$\beta' \in (1, 2)$），取 $\beta' = 1.5$、$\alpha = 1 > 0.75$ 即可。$\beta = 1$ 本身不能直接套 Billingsley 的極大不等式，見 ⚠️ 待確認清單。）

### 3.4 證明（`N-2`–`N-6`）

[▶ 36:37](https://youtu.be/qBecd6V5lUw?t=2197)

【口頭】2000 年的論文，用的技巧還是很傳統：**Borel-Cantelli + 幾何子序列**。

**Step 1：切成 $2^m$ 段**（`N-2`）。令 $S_n = \sum_{k=1}^{n}X_k$，對每個 $n$ 取整數 $m = \lfloor\log_2 n\rfloor$，使 $2^m \le n < 2^{m+1}$。則

$$
\frac{1}{n^\alpha}|S_n| \le \frac{1}{2^{m\alpha}}\max_{0 \le k \le 2^{m+1}}|S_k|.
$$

【口頭】[▶ 37:08](https://youtu.be/qBecd6V5lUw?t=2228) 這個技巧非常常見（$1, 10, 100, 1000$ 或 $1, 2, 4, 8, 16$）：找一個**拉得越來越遠的子序列**，讓它收斂得夠快，快到機率的**總和有限**，才能用第一 Borel-Cantelli 引理。分母取小的（$n^\alpha \ge 2^{m\alpha}$）、分子取最大值，就是很簡單的 bound。

**Step 2：極大不等式**（`N-3`）[▶ 39:08](https://youtu.be/qBecd6V5lUw?t=2348)。**Billingsley《Convergence of Probability Measures》（1968）Theorem 12.2 的精煉版**：對任意隨機變數 $\{X_n\}$，若存在 $\beta > 1$ 與非負數 $\{u_n\}$ 使

$$
E\left[|S_j - S_i|^2\right] \le \left(\sum_{k=i}^{j}u_k\right)^\beta,\qquad \forall\,0 \le i \le j \le N\quad(S_0 = 0),
$$

則存在與 $N$ 無關的 $K < \infty$，對任何 $\lambda > 0$：

$$
\Pr\left[\max_{0 \le \ell \le N}|S_\ell| \ge \lambda\right] \le \frac{K}{\lambda^2}\left(\sum_{k=1}^{N}u_k\right)^\beta,
\qquad K = 4\left(1 + \frac{2^{(\beta-1)/3}}{\left(2^{(\beta-1)/3} - 1\right)^3}\right).
$$

【口頭】[▶ 40:09](https://youtu.be/qBecd6V5lUw?t=2409) 對照：**Chebyshev 不等式** $\Pr[|X| \ge \alpha] \le \frac{\operatorname{Var}}{\alpha^2}$；第 22 章 **Theorem 22.4（Kolmogorov 極大不等式）** 加了一個 max（曾經發生過的最大值 $\ge \alpha$），upper bound 一模一樣。這裡是再推廣：不要獨立，只要二階動差（能量）條件被一個 $\beta$ 次多項式壓住，曾經發生的最大值超過 $\lambda$ 的機率就被 $\frac{1}{\lambda^2}$ 衰減控制，常數 $K$ 也有公式。

**Step 3：套用**（`N-4`）[▶ 42:40](https://youtu.be/qBecd6V5lUw?t=2560)。取 $u_n = C^{1/\beta}$：條件變成 $E[|S_j - S_i|^2] \le C(j - i)^\beta$，這正是 Ninness 定理的假設（$E[|S_j - S_i|^2] = \sum_{k=i+1}^{j}\sum_{\ell=i+1}^{j}E[X_kX_\ell]$），結論變成 $\Pr\left[\max_{0 \le \ell \le N}|S_\ell| \ge \lambda\right] \le \frac{KC}{\lambda^2}N^\beta$。再取 $\lambda = \varepsilon 2^{m\alpha}$、$N = 2^{m+1}$：

$$
\Pr\left[\max_{0 \le k \le 2^{m+1}}|S_k| \ge \varepsilon 2^{m\alpha}\right] \le \frac{KC}{\varepsilon^2 2^{2m\alpha}}\left(2^{m+1}\right)^\beta = \frac{KC2^\beta}{\varepsilon^2}2^{-(2\alpha - \beta)m}.
$$

**Step 4：第一 Borel-Cantelli**（`N-5`）[▶ 44:42](https://youtu.be/qBecd6V5lUw?t=2682)。$\alpha > \frac{\beta}{2}$ 時是收斂的幾何級數：

$$
\sum_{m=1}^{\infty}\Pr\left[\max_{0 \le k \le 2^{m+1}}|S_k| \ge \varepsilon 2^{m\alpha}\right] \le \frac{KC2^\beta}{\varepsilon^2}\sum_{m=1}^{\infty}2^{-(2\alpha - \beta)m} = \frac{KC2^\beta}{\varepsilon^2\left(2^{2\alpha - \beta} - 1\right)} < \infty.
$$

由**第一 Borel-Cantelli 引理**（Theorem 4.3：$\sum P(A_n) < \infty$ ⇒ $P(A_n \text{ i.o.}) = 0$），以機率 $1$，$\frac{1}{2^{m\alpha}}\max_{0 \le k \le 2^{m+1}}|S_k| \ge \varepsilon$ 只對有限多個 $m$ 成立。

【口頭】[▶ 45:44](https://youtu.be/qBecd6V5lUw?t=2744) 「只發生有限次」：也許 2000 次、2200 次，但不會無限多次。觀察 20 萬次、200 萬次，超過 $\varepsilon$ 的還是那 2000 次，其他都小於 $\varepsilon$；做平均時那些有限次就不見了。

**Step 5：收尾**（`N-6`）。$\varepsilon$ 任意小（取 $\varepsilon = \frac{1}{r}$，$r = 1, 2, \dots$ 可數個交集），所以 $\limsup_{m}\frac{1}{2^{m\alpha}}\max_{0 \le k \le 2^{m+1}}|S_k| = 0$ w.p. 1，而

$$
\limsup_{n \to \infty}\frac{1}{n^\alpha}|S_n| \le \limsup_{n \to \infty}\frac{1}{2^{\lfloor\log_2 n\rfloor\alpha}}\max_{0 \le k \le 2^{\lfloor\log_2 n\rfloor + 1}}|S_k| = \limsup_{m \to \infty}\frac{1}{2^{m\alpha}}\max_{0 \le k \le 2^{m+1}}|S_k| = 0.\qquad\blacksquare
$$

【口頭】[▶ 46:44](https://youtu.be/qBecd6V5lUw?t=2804) CLT、大數法則大多是 19 世紀、1900 年代（例如 Lyapunov）的人做完的；2000 年還有人提出新結果，還不錯。這裡也用到了傅立葉級數的關係（功率頻譜密度）。

---

## 4. 布朗運動（Section 37，`37-1`–`37-29`）

[▶ 47:15](https://youtu.be/qBecd6V5lUw?t=2835)

【口頭】老師原本整理這門課到這裡就結束了，後來還是加了 Section 37。工程上接觸布朗運動比較少，但老師在美國念博士時，前一個畢業的博士（做通訊）就用布朗運動當**工具**——就像用高斯當工具估計通道、雜訊。CLT 最早是用高斯估計丟銅板正面出現的次數；高斯在工程上非常好用（之後 order statistics 會看到），而**高斯的極致就是布朗運動**：離散時間的和，到連續時間的極限。

### 4.1 泛函中央極限定理（Theorem 37.8，`37-29`）

[▶ 48:15](https://youtu.be/qBecd6V5lUw?t=2895)

$X_1, X_2, \dots$ i.i.d.，$S_k = X_1 + \cdots + X_k$。對每個整數 $n$ 定義 $[0, 1]$ 上的隨機過程

$$
Y_t^{(n)} = \frac{S_k}{\sigma\sqrt{n}},\qquad \frac{k - 1}{n} < t \le \frac{k}{n},\quad k = 1, 2, \dots, n.
$$

**Theorem 37.8（functional central limit theorem）**：若 $E[X_1^4] < \infty$，則存在 $\{Z_t^{(n)}, 0 \le t \le 1\}$ 與 $\{W_t^{(n)}, 0 \le t \le 1\}$ 使得

1. $\{Z_t^{(n)}\}$ 與 $\{Y_t^{(n)}\}$ 有**相同的有限維分布**；
2. $\{W_t^{(n)}\}$ 是布朗運動；
3. $\lim_{n \to \infty}\Pr\left[\sup_{0 \le t \le 1}\left|Z_t^{(n)} - W_t^{(n)}\right| \ge \varepsilon\right] = 0$。

【口頭】
- [▶ 48:47](https://youtu.be/qBecd6V5lUw?t=2927) 一般 CLT 說 $\frac{S_n}{\sigma\sqrt{n}}$ 趨近高斯；這裡要的是**連續時間**的版本。$0$ 到 $\frac{1}{n}$ 之間都指定成 $\frac{S_1}{\sigma\sqrt{n}}$，$\frac{1}{n}$ 到 $\frac{2}{n}$ 指定成 $\frac{S_2}{\sigma\sqrt{n}}$……工程上：第一個時間觀察到 $X_1$，第二個時間 $X_2$ 進來就加上去（latch 住）……$X$ 可正可負，形成一條曲線，這條曲線趨近**布朗運動**。正規化都用同一個 $\sigma\sqrt{n}$，因為事先知道要觀察幾個值。
- [▶ 50:21](https://youtu.be/qBecd6V5lUw?t=3021) 有人不喜歡這種會跳的階梯形式，改用直線把點連起來（piecewise linear）；答案完全一樣，用一階一階的、直接相連的、或 interpolation，最後都趨近布朗運動。
- [▶ 51:23](https://youtu.be/qBecd6V5lUw?t=3083) 這是最簡單的版本（i.i.d.，不是 Ninness 那種廣義的）。CLT 都是條件問題，這個版本用四階動差有限。$W_t^{(n)}$ 會隨 $n$ 改變。第 1 點是說三個三個、四個四個取樣的聯合分布都一模一樣。
- [▶ 52:24](https://youtu.be/qBecd6V5lUw?t=3144) 用途：控制、通訊上資料一個一個進來累加，就可以用**布朗運動當系統的 input** 去分析 output——就像把雜訊當高斯去分析、設計系統一樣。

### 4.2 歷史（`37-1`–`37-2`）

[▶ 53:24](https://youtu.be/qBecd6V5lUw?t=3204)

- **1827 年**，英國植物學家 **Robert Brown** 在顯微鏡下看到懸浮在水中的花粉顆粒不停抖動；存放了一個世紀的花粉也一樣。【口頭】一定要是自由的（灑在水面上）。他只有觀察和描述，沒有數學分析（當時還不了解 CLT）。
- **1889 年**，G.L. Gouy 發現顆粒越小，運動越快。【口頭】粒子小的時候互相碰撞——無限切割、總能量一樣，切到無限多個小分子時布朗運動才明顯。
- **1900 年**，F.M. Exner 第一個做定量研究：運動和溫度、顆粒大小的關係。
- **1877 年**，Desaulx 提出第一個好的解釋：液體分子的**熱運動**。懸浮顆粒不斷被四面八方的液體分子隨機撞擊；顆粒很小時，一邊的撞擊會比另一邊強，造成跳動，這些小跳動就構成布朗運動。【口頭】溫度越高越明顯；每次碰撞彼此獨立。
- **1905 年**（`37-2`），**愛因斯坦**提出布朗運動的第一個數學理論，可以預測布朗運動的行為。講義與老師都說他因此得了諾貝爾獎。（⚠️ 待確認：這是講義 `37-2` 的說法，筆記只照錄。）

【口頭】[▶ 55:26](https://youtu.be/qBecd6V5lUw?t=3326) 布朗運動在數學上有點怪，有點像通訊上的 delta function，好像是硬設定的；後面會看到它不合理的地方。

### 4.3 定義：三個公設（`37-3`–`37-4`）

[▶ 55:56](https://youtu.be/qBecd6V5lUw?t=3356)

**Definition**：**布朗運動**（Brownian motion），又稱 **Wiener 過程**（Wiener process），是（定義在某個機率空間 $(\Omega, \mathcal{F}, P)$ 上的）隨機過程 $\{W_t, t \ge 0\}$，滿足三個性質：

1. **Start at 0**：$\Pr[W_0 = 0] = 1$；
2. **Independent increment（獨立增量）**：若 $0 \le t_0 \le t_1 \le \cdots \le t_k$，則
   $$
   \Pr\left[W_{t_i} - W_{t_{i-1}} \in H_i,\ i \le k\right] = \prod_{i \le k}\Pr\left[W_{t_i} - W_{t_{i-1}} \in H_i\right];
   $$
3. **Gaussian increment（高斯增量）**：對 $0 \le s < t$，$W_t - W_s \sim N(0, t - s)$。

名字來自 19 世紀的植物學家 Robert Brown（第一個描述這種運動的人），以及為它奠定數學基礎的 Norbert Wiener。

**三個性質的意義（`37-4`）**[▶ 56:26](https://youtu.be/qBecd6V5lUw?t=3386)：

1. **從 $0$ 出發**：慣例。【口頭】看的是一個小分子，把它出發的點當原點；座標是你定的。
2. **獨立增量**：位移**沒有記憶**（lack of memory）——粒子在 $[t_0, t_{k-1}]$ 的經歷，不影響 $W_{t_k} - W_{t_{k-1}}$。【口頭】[▶ 57:27](https://youtu.be/qBecd6V5lUw?t=3447) 今天到明天的移動和昨天到今天的移動在統計上完全獨立，每一次都重新開始，完全由前後左右的分子撞擊決定。這個假設 turn out 非常有用，很聰明。
3. **高斯增量**：均值 $0$ 表示往上、往下的機率一樣（被撞一下又彈回來）；**變異數隨區間長度線性成長**（今天到後天的變異是今天到明天的兩倍）。

【口頭】[▶ 1:00:34](https://youtu.be/qBecd6V5lUw?t=3634) 變形：老師以前研究過 **Noah effect**（挪亞方舟效應：要嘛連續七年不下雨，要嘛一下就連下七天）。網路封包流量後來發現不遵循布朗運動：晚上大家都不用，某個時段大家拼命上網，塞車很嚴重。這時增量不再獨立（改成 stationary increment），增量也可能不是高斯，而是某個**無窮可分分布**。但大部分情況用高斯的布朗運動就好。

### 4.4 動差與聯合密度（`37-5`–`37-8`）

[▶ 1:01:37](https://youtu.be/qBecd6V5lUw?t=3697)

【口頭】只有三個公設可以用，所以一切都要用公設算；**一定要做出「差距」**，因為公設只講差距。

**動差（`37-5`）**：

$$
E\left[W_t\right] = E\left[W_t - W_0\right] = 0,\qquad
E\left[W_t^2\right] = E\left[(W_t - W_0)^2\right] = t,
$$

對 $0 \le s < t$ [▶ 1:03:10](https://youtu.be/qBecd6V5lUw?t=3790)：

$$
\begin{aligned}
E\left[W_sW_t\right] &= E\left[W_s(W_t - W_s) + W_s^2\right] = E\left[(W_s - W_0)(W_t - W_s)\right] + E\left[W_s^2\right] \\
&= E\left[W_s - W_0\right]E\left[W_t - W_s\right] + E\left[W_s^2\right] = 0 + s = \min\{s, t\}.
\end{aligned}
$$

（第二行用公設 2：$[0, s]$ 和 $[s, t]$ 不重疊，增量獨立，相乘的期望 = 期望相乘；再用公設 3：均值 $0$。）

【口頭】[▶ 1:03:10](https://youtu.be/qBecd6V5lUw?t=3790) 因為格式簡單，假設 input traffic 是布朗運動就很好分析，這是它的應用性。

**有限維聯合密度（`37-6`–`37-7`）**[▶ 1:04:44](https://youtu.be/qBecd6V5lUw?t=3884)：$0 < t_1 < \cdots < t_k$，$t_0 = w_0 = 0$，

$$
f_{t_1, \dots, t_k}(w_1, \dots, w_k) = \prod_{i=1}^{k}\frac{1}{\sqrt{2\pi(t_i - t_{i-1})}}\exp\left\{-\frac{(w_i - w_{i-1})^2}{2(t_i - t_{i-1})}\right\}.
$$

**證明**：$\mathbf{I} = \left(W_{t_1}, W_{t_2} - W_{t_1}, \dots, W_{t_k} - W_{t_{k-1}}\right)^T$ 的分量獨立、各自是 $N(0, t_i - t_{i-1})$（公設 2、3），所以 $f_{\mathbf{I}}$ 是乘積。又 $\mathbf{I} = \mathbf{T}\mathbf{W}$，$\mathbf{T}$ 是對角線為 $1$、次對角線為 $-1$ 的下三角矩陣：

$$
\mathbf{T} = \begin{bmatrix}
1 & 0 & 0 & \cdots & 0 \\
-1 & 1 & 0 & \cdots & 0 \\
0 & -1 & 1 & \cdots & 0 \\
\vdots & & \ddots & \ddots & \vdots \\
0 & \cdots & 0 & -1 & 1
\end{bmatrix},
$$

由 Jacobian 變數變換，$f_{\mathbf{W}}(\mathbf{w}) = f_{\mathbf{I}}(\mathbf{T}\mathbf{w})\,|\det\mathbf{T}| = f_{\mathbf{I}}(\mathbf{T}\mathbf{w})$（下三角、對角線全是 $1$，行列式是 $1$）。$\blacksquare$

【口頭】[▶ 1:05:46](https://youtu.be/qBecd6V5lUw?t=3946) 愛因斯坦很聰明：提出這個 model，就能用三個公設預測觀察到的花粉現象，理論貢獻很大。

**和大數法則的關係（`37-8`）**：若 $X_1, \dots, X_k$ 獨立、$X_i \sim N(0, t_i - t_{i-1})$，$S_i = X_1 + \cdots + X_i$，則 $(S_1, \dots, S_k)$ 和 $(W_{t_1}, \dots, W_{t_k})$ 同分布。【口頭】[▶ 1:06:48](https://youtu.be/qBecd6V5lUw?t=4008) 工程上一直累加（例如 router 上某個時間進來 8 個封包加 8、又進來 2 個加 2……），這種累加行為就用布朗運動當統計模型來設計系統。

### 4.5 第四個公設：路徑連續；可測性（`37-9`–`37-10`）

[▶ 1:07:50](https://youtu.be/qBecd6V5lUw?t=4070)

【口頭】前三個公設都沒用到底層的機率空間 $(\Omega, \mathcal{F}, P)$。有時為了證明方便，加第四個公設（`37-9`）：

4. **路徑連續**：對每個 $\omega \in \Omega$，$W_t(\omega)$ 對 $t$ 連續，且 $W_0(\omega) = 0$。

- $X$ 是隨機變數，但 $X(\omega)$ 對每個固定的 $\omega$ 是**確定的值**，一點都不隨機。$W_t(\omega)$ 是 $t$ 的確定函數——一個粒子的**路徑**（path trace），所以這個性質叫路徑連續。
- 【口頭】[▶ 1:08:20](https://youtu.be/qBecd6V5lUw?t=4100) 抽中 $\omega_1$（例如機率 $0.02$），粒子未來就走那條路徑；抽中 $\omega_2$ 就走另一條。真正的粒子不可能跳躍，所以路徑連續；機率是因為空間裡有幾千幾萬個粒子，每次看的不一定是同一個（就像手機通話不是只打一次，錯誤率是幾千幾萬次的統計）。

**Theorem 37.2（`37-10`）**：布朗運動是**可測的**。$\{W_t, t \in T\}$ 定義在 $(\Omega, \mathcal{F}, P)$ 上，$T$ 是實數線的 Borel 子集；$W_t(\omega)$ 是從 $T \times \Omega$ 到 $\mathbb{R}$ 的確定函數；令 $\mathcal{B}(T)$ 是 $T$ 的 Borel $\sigma$-體，則 $W_t(\omega)$ 是 $\left(\mathcal{B}(T) \times \mathcal{F}\right)/\mathcal{B}$-可測的。

【口頭】[▶ 1:10:22](https://youtu.be/qBecd6V5lUw?t=4222) 看到連續就聯想到 Riemann 可積：區間可以積分，Borel 集就都進來了。$t$ 落在區間、區間的聯集或交集上；Vitali 那種非 Borel 集我們連量度都還要再想。

### 4.6 不規則性：尺度變換與時間反轉（`37-11`–`37-18`）

[▶ 1:11:26](https://youtu.be/qBecd6V5lUw?t=4286)

【口頭】小分子的行為非常不規則（irregularity），最後只能用機率描述——量子變成電子雲。Irregular 的意思：regular meeting 是每個禮拜一開會；這週禮拜一、下週禮拜三、再下週禮拜五就是 irregular meeting。

#### 尺度變換（`37-11`–`37-12`）[▶ 1:12:28](https://youtu.be/qBecd6V5lUw?t=4348)

對正常數 $c$，定義

$$
\tilde{W}_t(\omega) = \frac{1}{c}W_{c^2t}(\omega).
$$

則 $\{\tilde{W}_t, t \ge 0\}$ 也是布朗運動，和 $\{W_t\}$ 同分布。逐條驗證：

1. **Start at 0**：$\Pr[\tilde{W}_0 = 0] = \Pr\left[\frac{1}{c}W_0 = 0\right] = 1$。
2. **獨立增量**：
   $$
   \Pr\left[\tilde{W}_{t_i} - \tilde{W}_{t_{i-1}} \in H_i,\ i \le k\right]
   = \Pr\left[W_{c^2t_i} - W_{c^2t_{i-1}} \in cH_i,\ i \le k\right]
   = \prod_{i \le k}\Pr\left[W_{c^2t_i} - W_{c^2t_{i-1}} \in cH_i\right]
   = \prod_{i \le k}\Pr\left[\tilde{W}_{t_i} - \tilde{W}_{t_{i-1}} \in H_i\right].
   $$
   【口頭】時間拉長或縮短，區間還是不重疊；Borel 集 $H_i$ 放大 $c$ 倍 $cH_i$ 還是 Borel 集。
3. **高斯增量**（`37-12`）[▶ 1:15:03](https://youtu.be/qBecd6V5lUw?t=4503)：$\tilde{W}_t - \tilde{W}_s = \frac{1}{c}\left(W_{c^2t} - W_{c^2s}\right)$ 是常態，均值 $0$，變異數 $\frac{1}{c^2}(c^2t - c^2s) = t - s$。
4. **連續**：$\tilde{W}_t(\omega) = \frac{1}{c}W_{c^2t}(\omega)$ 對 $t$ 連續，$\tilde{W}_0(\omega) = 0$。

【口頭】[▶ 1:13:30](https://youtu.be/qBecd6V5lUw?t=4410) 第三個公設很嚴格：變異數**一定**等於位移的時間（$0$ 到 $2$ 秒變異是 $2$，$2$ 到 $4$ 秒是 $2$，不可以是 $3$ 或 $6$）。所以時間乘 $c^2$ 時，空間只能乘 $\frac{1}{c}$。

**意義（`37-13`）**：時間尺度壓縮 $c^2$ 倍、空間尺度只壓縮 $c$ 倍，「分布」（其實只有三個統計性質）不變。這表示 $W_t(\omega)$ 雖然連續，一定**非常不規則**。

【口頭】[▶ 1:16:04](https://youtu.be/qBecd6V5lUw?t=4564) 圖：同一個 $\omega_1$（機率例如 $0.02$），$W_t(\omega_1)$ 是虛線，$\frac{1}{2}W_{4t}(\omega_1)$ 把它往原點擠；兩個都是布朗運動，描述同一個空間的粒子，機率一樣。$c$ 取 $3$、$4$ 再往原點擠……粒子好像**瞬間可以跳躍、瞬間走到無限遠**——正好符合觀察粒子時的行為。[▶ 1:17:34](https://youtu.be/qBecd6V5lUw?t=4654) 這個 model 好像不合理，但就像 Dirac delta、white noise 一樣，它是描述實際現象的好 model，預測還真的很準。

#### 不規則是什麼意思（`37-14`–`37-15`）[▶ 1:18:35](https://youtu.be/qBecd6V5lUw?t=4715)

- 設路徑 $W_t(\omega)$ 在某個區間 $[0, c]$ 上斜率超過 $1$。
- 則 $\tilde{W}_t(\omega)$ 在 $\left[0, \frac{1}{c}\right]$ 上斜率超過 $c$：
  $$
  \frac{\tilde{W}_{t+h}(\omega) - \tilde{W}_t(\omega)}{h} = \frac{\frac{1}{c}\left(W_{c^2t + c^2h}(\omega) - W_{c^2t}(\omega)\right)}{h} = c\times\frac{W_{t'+h'}(\omega) - W_{t'}(\omega)}{h'},\qquad h' = c^2h,\ t' = c^2t,
  $$
  且 $t' \in [0, c] \iff t \in \left[0, \frac{1}{c}\right]$。
- $\tilde{W}$ 和 $W$ 在統計上一樣亂，所以 $W_t$ 以很大的機率在任意小的區間 $[0, \delta]$ 內有任意大的斜率 $\frac{1}{\delta}$ ⇒ $W_t$ 在 $t = 0$ 不可微。
- 事實上 $W_t$ **以機率 $1$ 處處不可微**（nowhere differentiable）。
- （`37-15`）這也可以從**獨立增量**預期：下一個瞬間可能突然改變。

【口頭】[▶ 1:20:06](https://youtu.be/qBecd6V5lUw?t=4806)
- 斜率代表粒子瞬間移動的量；最大斜率是 $3$ 表示單位時間最多移動 $3$。
- 講義問：若 $f = g$，$\frac{f(x + h) - f(x)}{h} = c\cdot\frac{g(x + h) - g(x)}{h}$ 會怎樣？$W$ 和 $\tilde{W}$ **不是同一個函數**（$f \ne g$），只是對應到同一個 $\omega$、機率一樣，所以斜率超過多少一定有機率。
- [▶ 1:21:41](https://youtu.be/qBecd6V5lUw?t=4901) 老師更正自己：說「微分是無限大」其實不對——微分無限大表示每個時間一定跳；實際上是機率上偶爾跳、偶爾不跳，微分可能是任何值，所以是 **not differentiable**（沒有微分），nowhere differentiable with probability 1。
- [▶ 1:22:42](https://youtu.be/qBecd6V5lUw?t=4962) 不可微來自**獨立增量**：真實粒子其實不是獨立增量（還有動能往某個方向），就像 white noise——兩個 sample 不管多近都無關——在通訊越傳越快時也越來越不合理。Noah effect 那種情況用 stationary increment 比較合理。不要把數學 model 和真實綁得那麼緊。

#### 時間反轉（`37-16`–`37-18`）[▶ 1:24:18](https://youtu.be/qBecd6V5lUw?t=5058)

在 $\frac{1}{c}W_{c^2t}$ 裡取**和 $t$ 有關**的 $c = \frac{1}{t}$：$\frac{1}{c} = t$、$c^2t = \frac{1}{t}$，於是定義

$$
\hat{W}_t(\omega) = \begin{cases} tW_{1/t}(\omega), & t > 0, \\ 0, & t = 0. \end{cases}
$$

它把 $[1, \infty)$ 和 $(0, 1]$ 的函數值對調（$t = 3$ 對應 $\frac{1}{3}$），所以**用 $0$ 到 $1$ 就能了解 $1$ 到無限大的行為**。$\{\hat{W}_t\}$ 和 $\{W_t\}$ 有相同的三個統計性質：

1. **Start at 0**：依定義。
2. **獨立增量**（`37-17`–`37-18`）[▶ 1:25:18](https://youtu.be/qBecd6V5lUw?t=5118)：對 $0 < t_1 \le t_2 \le t_3$，把兩個增量寫成獨立增量 $W_{1/t_3}$、$W_{1/t_2} - W_{1/t_3}$、$W_{1/t_1} - W_{1/t_2}$ 的線性組合：
   $$
   \begin{bmatrix}\hat{W}_{t_2} - \hat{W}_{t_1} \\ \hat{W}_{t_3} - \hat{W}_{t_2}\end{bmatrix}
   = \begin{bmatrix} t_2 - t_1 & t_2 - t_1 & -t_1 \\ t_3 - t_2 & -t_2 & 0 \end{bmatrix}
   \begin{bmatrix} W_{1/t_3} \\ W_{1/t_2} - W_{1/t_3} \\ W_{1/t_1} - W_{1/t_2} \end{bmatrix}.
   $$
   兩者是零均值的聯合高斯，所以只要證**不相關**：
   $$
   E\left[(\hat{W}_{t_2} - \hat{W}_{t_1})(\hat{W}_{t_3} - \hat{W}_{t_2})\right]
   = (t_3 - t_2)(t_2 - t_1)\frac{1}{t_3} - t_2(t_2 - t_1)\left(\frac{1}{t_2} - \frac{1}{t_3}\right) = 0.
   $$
   【口頭】[▶ 1:26:21](https://youtu.be/qBecd6V5lUw?t=5181) 高斯的組合還是高斯；兩個聯合高斯要證獨立，只要證 uncorrelated。
3. **高斯增量**：對 $0 \le s < t$，
   $$
   \hat{W}_t - \hat{W}_s = tW_{1/t} - sW_{1/s} = s\left(W_{1/t} - W_{1/s}\right) + (t - s)\left(W_{1/t} - W_0\right),
   $$
   兩個增量的區間 $[0, \frac{1}{t}]$、$[\frac{1}{t}, \frac{1}{s}]$ 不重疊，是獨立常態的組合，均值 $0$，變異數 $s^2\left(\frac{1}{s} - \frac{1}{t}\right) + (t - s)^2\frac{1}{t} = t - s$。
4. **連續**：$\hat{W}_t(\omega) = tW_{1/t}(\omega)$ 對 $t > 0$ 連續，$\hat{W}_0(\omega) = 0$。

（以下**不是逐字稿內容**，是補一個細節：講義只驗了兩個增量的獨立；$k$ 個增量時一樣寫成獨立增量的線性組合，聯合高斯、兩兩不相關 ⇒ 互相獨立，算法相同。$\hat{W}_t$ 在 $t = 0$ 的連續性其實需要 $\lim_{t \to 0}tW_{1/t} = 0$，也就是 $\frac{W_s}{s} \to 0$（$s \to \infty$），這是布朗運動的強大數法則，講義沒有證。）

【口頭】[▶ 1:27:24](https://youtu.be/qBecd6V5lUw?t=5244) 不管怎麼變，都回到自己——這就是高斯的樣子；不是高斯增量就沒有這種行為。所以高斯版的 CLT 非常重要。

### 4.7 $\sup W_n = \infty$、$\inf W_n = -\infty$ ⇒ 不可微（`37-19`–`37-25`）

[▶ 1:27:56](https://youtu.be/qBecd6V5lUw?t=5276)

【口頭】這一章到目前都只有概念，現在給**唯一的證明**：布朗運動可以衝到正無限大、也可以衝到負無限大。透過證明的理解會更深。

**原點附近 = 無限遠（`37-19`）**：$W_t$ 在 $0$ 附近的行為可以透過 $\hat{W}_t$ 在 $\infty$ 附近的行為研究。因為

$$
\frac{\hat{W}_h(\omega) - \hat{W}_0(\omega)}{h} = W_{1/h}(\omega),
$$

若 $W_t(\omega)$ 在 $t \to \infty$ 沒有極限，$\hat{W}_t(\omega)$ 在 $t = 0$ 就不可能有導數。而以機率 $1$：

$$
\liminf_{h \to 0}\frac{\hat{W}_h - \hat{W}_0}{h} \le \liminf_{n \to \infty}\frac{\hat{W}_{1/n} - \hat{W}_0}{1/n} = \liminf_{n \to \infty}W_n = \sup_{n \ge 1}\inf_{m \ge n}W_m = -\infty,
$$

因為對任何固定的 $n$，$\inf_{m \ge n}W_m = -\infty$ w.p. 1。同理（`37-20`）$\limsup_{h \to 0}\frac{\hat{W}_h - \hat{W}_0}{h} = \infty$，因為 $\sup_n W_n = \infty$ w.p. 1。

（以下**不是逐字稿內容**，是補兩個細節：(1) 講義第一個關係寫成等號，嚴格來說「沿著子序列 $h = \frac{1}{n}$」的 liminf 只是上界，寫 $\le$ 就夠了，因為右邊已經是 $-\infty$。(2)「對任何固定的 $n$，$\inf_{m \ge n}W_m = -\infty$」可以由下面的引理推出：$\{W_{m+n} - W_n\}_{m \ge 0}$ 也是布朗運動在整數點的值（獨立高斯增量），所以 $\inf_m(W_{m+n} - W_n) = -\infty$ w.p. 1，再加上有限的 $W_n$。）

【口頭】[▶ 1:28:57](https://youtu.be/qBecd6V5lUw?t=5337) 也很合理：粒子經過無限長的時間，在數線上每一點都有可能、機率還差不多，所以最大可能是正無限大、最小可能是負無限大。這個 model 能得諾貝爾獎，因為它真的很吻合小分子行為。

#### Lemma 1（`37-21`）：$\Pr\left[\sup_{n \ge 1}|W_n| = \infty\right] = 1$ [▶ 1:32:03](https://youtu.be/qBecd6V5lUw?t=5523)

**證明**：對任何 $x > 0$、任何 $n$，

$$
\Pr\left[\sup_{n' \ge 1}|W_{n'}| < x\right] \le \Pr\left[|W_n| < x\right] = \Pr\left[|W_1| < \frac{x}{\sqrt{n}}\right] = 1 - 2\Phi\left(-\frac{x}{\sqrt{n}}\right).
$$

（$W_n = W_n - W_0 \sim N(0, n)$，除以 $\sqrt{n}$ 就是 $W_1 \sim N(0, 1)$。）上界對任何 $n$ 都成立，令 $n \to \infty$，$\Phi(0) = \frac{1}{2}$，上界 $\to 0$。所以 $\Pr\left[\sup|W_n| < x\right] = 0$ 對所有 $x > 0$，即 $\sup_n|W_n| = \infty$ w.p. 1。$\blacksquare$

【口頭】[▶ 1:32:03](https://youtu.be/qBecd6V5lUw?t=5523) 「最高的人低於 190 公分」的機率，一定比「隨便抓一個人低於 190 公分」的機率小。隨便抓的那一個（$n$）可以任意選，選 $n \to \infty$ 就得 $0$。三個公設就足以證明。

#### Lemma 2（`37-22`–`37-23`）：$\Pr\left[\inf_n W_n = -\infty\right] = \Pr\left[\sup_n W_n = \infty\right] = 1$ [▶ 1:34:36](https://youtu.be/qBecd6V5lUw?t=5676)

**證明**：

1. $W_n = X_1 + \cdots + X_n$，$X_k = W_k - W_{k-1}$ i.i.d. $N(0, 1)$（公設 2、3）。
2. 令 $A = \left\{\omega : \sup_{n \ge 1}W_n(\omega) < \infty\right\}$。對每個 $k$，
   $$
   A = \left\{\omega : \sup_{n \ge 1}\left(W_{n+k}(\omega) - W_k(\omega)\right) < \infty\right\}
   $$
   （前 $k$ 個值是有限的，加減一個有限數不改變 sup 是否有限）。右邊只由 $X_{k+1}, X_{k+2}, \dots$ 決定。【口頭】布朗運動和起點無關。
3. **0-1 律**：講義用 $A \subset A_k$、$A_k$ 只由 $X_1, \dots, X_k$ 決定，得 $P(A) = P(A \cap A) \le P(A \cap A_k) = P(A)P(A_k)$；若 $P(A) > 0$ 則每個 $P(A_k) = 1$，所以 $P(A) = P\left(\bigcap_kA_k\right) = 1$。結論：$P(A)$ 不是 $1$ 就是 $0$。
   【口頭】[▶ 1:38:47](https://youtu.be/qBecd6V5lUw?t=5927) 課本的證明只有一句話：這就是 **Kolmogorov 0-1 律**。獨立的 $X_1, X_2, \dots$ 連續加上去，「不爆掉」這件事的機率只能是 $1$ 或 $0$，沒有中間的可能。我們把細節寫出來。
4. **對稱**：$-X_n$ 和 $X_n$ 同分布（零均值、變異數 $1$ 的獨立高斯），所以
   $$
   \Pr\left[\sup_nW_n < \infty\right] = \Pr\left[\sup_n(-W_n) < \infty\right] = \Pr\left[\inf_nW_n > -\infty\right].
   $$
5. **反證**：若兩者都是 $1$，則
   $$
   1 = \Pr\left[\sup_nW_n < \infty \text{ 且 } \inf_nW_n > -\infty\right] = \Pr\left[\sup_n|W_n| < \infty\right] = 0
   $$
   （Lemma 1），矛盾。所以兩者都是 $0$：$\sup_nW_n = \infty$、$\inf_nW_n = -\infty$ w.p. 1。$\blacksquare$

（以下**不是逐字稿內容**，是依集合運算推論的：講義第 3 步定義 $A_k = \bigcap_{j=1}^{k}\left\{\max_{1 \le n \le j}W_n < \infty\right\}$，並寫 $A = \bigcap_{j=1}^{\infty}\left\{\max_{1 \le n \le j}W_n < \infty\right\}$。但有限個實數的 max 一定有限，所以每個 $\left\{\max_{1 \le n \le j}W_n < \infty\right\}$ 都是整個 $\Omega$，$A_k = \Omega$，「$A = \bigcap_kA_k$」並不成立（$\sup$ 有限不等於「每一段有限 max 都有限」），這一步證不出 0-1 律。正確的路線是第 2 步：$A$ 對每個 $k$ 都只由 $X_{k+1}, X_{k+2}, \dots$ 決定，所以 $A$ 是 **tail event**，由 **Kolmogorov 0-1 律**（第 07 集，Section 22），$P(A) \in \{0, 1\}$——也就是老師說的「課本只講一句話」。⚠️ 待確認）

**結論（`37-23`–`37-24`）**：$W_t$ 以機率 $1$ 在 $t = 0$ 不可微。又 $W_t$ 可以看成從 $t = t_0$ 開始、以 $W_{t_0}$ 為新原點，所以在任何 $t$ 都以機率 $1$ 不可微——這就是 **Theorem 37.3**（課本 37.3 有細節）。

（以下**不是逐字稿內容**，是補一個細節：「對每個固定的 $t$，以機率 $1$ 在 $t$ 不可微」和「以機率 $1$，對所有 $t$ 都不可微」（nowhere differentiable）不一樣：後者是不可數個 $t$ 同時成立，不能直接從前者取交集得到，Theorem 37.3 的證明需要另外的論證。）

**解讀（`37-25`）**[▶ 1:42:24](https://youtu.be/qBecd6V5lUw?t=6144)：

- 處處不可微的路徑表示**任何時刻都沒有「速度」**（速度 = 挪移的距離除以挪移的時間）。
- 粒子可能在**有限時間內走無限遠的距離**。
- 所以布朗運動和 white noise 一樣，它的細部結構（fine structure）不代表物理實際，但描述巨觀行為很準。
- 另一個有趣結果：$W_t = 0$ 無限多次（$W_t$ 無限多次改變正負號）；事實上對任何 $a \in \mathbb{R}$，$W_t = a$ 無限多次。【口頭】[▶ 1:43:26](https://youtu.be/qBecd6V5lUw?t=6206) 粒子會經過 $-1$ 無限多次、經過 $-2$ 無限多次、經過 $3.2$ 無限多次，機率都是 $100\%$，一直來回。

【口頭】[▶ 1:41:53](https://youtu.be/qBecd6V5lUw?t=6113) 老師個人覺得：可能是粒子動得太快、儀器觀察的時間太慢，追不上才會有這個現象；細節物理學家會講得更清楚。

### 4.8 其他變換與 Skorohod embedding（`37-26`–`37-28`）

[▶ 1:44:28](https://youtu.be/qBecd6V5lUw?t=6268)

【口頭】布朗運動有很多變換（transformation），都回到三大公設，所以三個公設完全解釋這些現象。

**平移起點（`37-26`）**：對任何固定的 $t_0 \ge 0$，$W_t^* = W_{t+t_0} - W_{t_0}$ 是布朗運動。

**隨機起點（stopping time）**[▶ 1:44:59](https://youtu.be/qBecd6V5lUw?t=6299)：$\tau$ 是非負隨機變數，$W_t^{**} = W_{t+\tau} - W_\tau$ 是布朗運動。$\tau$ 常稱為 **stopping time**。這就是 **Theorem 37.5（strong Markov property）**。

【口頭】例如起點是 $1$、$2$、$3$ 各機率 $\frac{1}{3}$。Stopping time：停下來看要往哪走，再重新開始。偵測（detection）時會用到。

（以下**不是逐字稿內容**，是補一個細節：講義寫「$\tau$ 是非負隨機變數」就可以，但 strong Markov property 一般要求 $\tau$ 是真正的 stopping time（$\{\tau \le t\}$ 只由到時間 $t$ 為止的路徑決定）；任意的隨機時間（例如「最後一次碰到 $0$ 的時間」）不一定成立。）

**反射原理（`37-27`）**[▶ 1:46:03](https://youtu.be/qBecd6V5lUw?t=6363)：對 stopping time $\tau$，定義

$$
W_t' = \begin{cases} W_t, & t \le \tau, \\ W_\tau - (W_t - W_\tau), & t \ge \tau. \end{cases}
$$

則 $W_t'$ 也是布朗運動。【口頭】粒子在時間 $\tau$ 撞到障礙物（或一面鏡子），入射角等於反射角，原本往上走變成往下走，路徑對 $W_\tau$ 那條線對稱。不管怎麼反射，都回到布朗運動——粒子在裡面不停亂撞，永遠是布朗運動。

#### Theorem 37.6（Skorohod embedding theorem，`37-28`）[▶ 1:47:37](https://youtu.be/qBecd6V5lUw?t=6457)

$X$ 是均值 $0$、變異數有限的隨機變數。則存在 stopping time $\tau$ 使 $W_\tau$ 和 $X$ 同分布，且

$$
E[\tau] = E\left[X^2\right],\qquad E\left[\tau^2\right] \le 4E\left[X^4\right].
$$

【口頭】$X$ 不一定是高斯，可以是雙邊指數、Poisson……任何隨機變數都可以「附」（embed）在布朗運動上，只要隨機地選對 stopping time。布朗運動好像變成萬能的東西，因為它就是粒子的原始現象。

#### Theorem 37.7（`37-28`）[▶ 1:49:07](https://youtu.be/qBecd6V5lUw?t=6547)

$X_1, X_2, \dots$ i.i.d.，均值 $0$、變異數有限，$S_n = X_1 + \cdots + X_n$。則存在**非遞減**的 stopping time 序列 $\tau_1, \tau_2, \dots$ 使

1. $W_{\tau_n}$ 和 $S_n$ 同分布；
2. $\tau_1, \tau_2 - \tau_1, \tau_3 - \tau_2, \dots$ i.i.d.，$E[\tau_n - \tau_{n-1}] = E[X_1^2]$，$E\left[(\tau_n - \tau_{n-1})^2\right] \le 4E\left[X_1^4\right]$。

【口頭】[▶ 1:49:38](https://youtu.be/qBecd6V5lUw?t=6578) stopping time 的分布不知道怎麼找，證明是用 inherited probability space、mapping 和布朗運動的基本公設。它給我們的感覺：**只要選對 stopping time，布朗運動可以描述一般序列的累加現象**。[▶ 1:50:08](https://youtu.be/qBecd6V5lUw?t=6608) 最後就回到泛函中央極限定理：工程上要了解累加值的變化（例如封包累加量），就用布朗運動當輸入去送；想分得更細、看連續的變化時，就可以用布朗運動 model。這是布朗運動在工程上很漂亮的應用。

（以下**不是逐字稿內容**，是依 `37-28` 與 `37-29` 的條件推論的連結：Theorem 37.8 要求 $E[X_1^4] < \infty$，正好是 Theorem 37.7 裡 $E\left[(\tau_n - \tau_{n-1})^2\right] \le 4E[X_1^4] < \infty$ 需要的條件——stopping time 的增量有有限變異數，才能對 $\tau_n$ 用大數法則，讓 $\tau_n \approx n\sigma^2$。）

---

## 5. Berry-Esseen 定理（`BE-2`–`BE-8`）

[▶ 1:51:11](https://youtu.be/qBecd6V5lUw?t=6671)

【口頭】在 order statistics 之前，先上一個很有名的定理。老師用**工程的方法（濾波器）**改寫了證明：有輸入、有輸出、有濾波器；原始證明在 Feller 的書上，比較複雜。可以這樣做，是因為證明用的是傅立葉轉換（特徵函數）——通訊喜歡在頻譜上設計，機率的厲害證明也都在特徵函數上做。

#### 問題（`BE-2`）[▶ 1:52:11](https://youtu.be/qBecd6V5lUw?t=6731)

對 i.i.d. 零均值序列，$\frac{X_1 + \cdots + X_n}{\sqrt{nE[X_1^2]}} \Rightarrow N$。**收斂到標準常態的速度有多快？**

【口頭】Lindeberg 條件成立就趨近高斯，但如果 $n$ 要 2000 萬才夠接近，對工程應用就沒什麼用——拿到 2000 萬筆 sample 很困難。所以要有量化的依據。工程上比較少人用 Berry-Esseen，大家很自由地說「趨近高斯就用高斯近似」，比較少關心到底差多少。

#### 歷史與定理（`BE-3`）[▶ 1:53:13](https://youtu.be/qBecd6V5lUw?t=6793)

- 第一個 CLT 收斂速度估計：**A. M. Lyapunov，1900–1901**。
- 1940 年代初，**Berry-Esseen 估計**：
  $$
  \sup_{x \in \mathbb{R}}\left|F_n(x) - \Phi(x)\right| \le C\frac{\beta_3}{\sigma^3\sqrt{n}},
  $$
  $F_n$ 是 $\frac{X_1 + \cdots + X_n}{\sqrt{nE[X_1^2]}}$ 的 cdf，$\Phi$ 是標準常態 cdf，$\beta_3 = E\left[|X - E[X]|^3\right]$，$\sigma^2 = E\left[|X - E[X]|^2\right]$，$C$ 是和 $n$ 無關的**絕對常數**。
- Lyapunov 其實已經證了：$(2+\delta)$ 階絕對動差有限（$0 < \delta < 1$）保證 $\sup_x|F_n(x) - \Phi(x)| = O(n^{-\delta/2})$。

【口頭】[▶ 1:53:46](https://youtu.be/qBecd6V5lUw?t=6826)
- 例子：$X$ 取 $0$ 或 $1$（中心化後），$n = 1$ 時 $F_1$ 是一個跳兩階的階梯 cdf，和高斯的 S 形曲線差距很大。
- 差距以 $\frac{1}{\sqrt{n}}$ 衰減，目前知道**不能改善**。$\sup_x$ 是差距最大的地方。$n = 100$ 時 upper bound 是常數的 $\frac{1}{10}$，$n = 1$ 萬時是 $\frac{1}{100}$。
- [▶ 1:56:23](https://youtu.be/qBecd6V5lUw?t=6983) big-O 不知道常數多大，所以沒有 Berry-Esseen 準；現在常數知道得非常準確。老師曾有論文用這個量很準確地估計系統的複雜度。

#### 一般形式（`BE-4`）[▶ 1:56:54](https://youtu.be/qBecd6V5lUw?t=7014)

**獨立**（不必同分布）零均值的 $\{X_i\}_{i=1}^n$：

$$
\sup_{a \in \mathbb{R}}\left|\Pr\left[\frac{1}{s_n}(X_1 + \cdots + X_n) \le a\right] - \Phi(a)\right| \le C\frac{r_n}{s_n^3},
$$

$s_n^2$ = 各個變異數的和，$r_n$ = 各個三階**絕對**中心動差的和，$C$ 是絕對常數。

- **只用到前三階動差**（`BE-4`、`BE-6`）：它可以只用前三階動差給出很好的機率估計。
- 【口頭】i.i.d. 時 $s_n^3 = n^{3/2}\sigma^3$、$r_n = n\beta_3$，所以 $\frac{r_n}{s_n^3} = \frac{\beta_3}{\sigma^3\sqrt{n}}$，就是 `BE-3` 的形式。
- 【口頭】[▶ 1:57:55](https://youtu.be/qBecd6V5lUw?t=7075) **離散的通常比較不準、連續的比較準**：100 個來自 Gamma 分布的加起來已經很像高斯；100 個 $0$/$1$ 加起來看起來真的不像。

#### 常數 $C$（`BE-5`）[▶ 1:58:25](https://youtu.be/qBecd6V5lUw?t=7105)

| 來源 | 獨立 | i.i.d. |
|---|---|---|
| Feller 的書（1979） | $C = 6$ | $C = 3$ |
| Beek（1972） | $C = 0.7975$ | — |
| Shiganov（1986） | $C = 0.7915$ | $C = 0.7655$ |

【口頭】老師之後要講的證明版本，$C$ 可以證到 $0.8$ 多（換一個好一點的濾波器；老師一開始證到 $0.8$ 多還很高興，後來發現已經有人做到 $0.7915$）。這些數字看起來奇怪，因為和 $\sqrt{\pi}$、高斯的 $2\pi$ 有關。
（⚠️ 逐字稿缺字：逐字稿作「1986年又降了一點 7915、7955」；依講義 Shiganov 的 i.i.d. 常數是 $0.7655$。逐字稿另有一句「我們將來證明的版本 C證出來是5點多」，和前後文「$0.8$ 多」不一致，可能是聽錯。）

【口頭】[▶ 1:59:30](https://youtu.be/qBecd6V5lUw?t=7170) 大數法則收斂到期望值有多快，我們有 large deviation（第 02–03 集）；收斂到高斯有多快，就是 Berry-Esseen。它是 sup，所以把每一點都放進來找最差的那一點。**只要二階和三階動差就決定收斂速度**，是非常 remarkable 的地方。整份投影片只講一個證明，這次講不完，先講概念。

#### 證明背後的技巧：把差距通過帶限濾波器（`BE-7`）[▶ 2:00:31](https://youtu.be/qBecd6V5lUw?t=7231)

**Lemma（`BE-7`）**：固定對稱、帶限（bandlimited）的濾波函數

$$
v_T(x) = \frac{1 - \cos(Tx)}{\pi Tx^2} = \frac{2\sin^2(Tx/2)}{\pi Tx^2},
$$

它的特徵函數（傅立葉轉換）是**三角波**：

$$
\omega_T(\zeta) = \int_{-\infty}^{\infty}v_T(x)e^{-j\zeta x}\,dx = \begin{cases} 1 - \frac{|\zeta|}{T}, & |\zeta| \le T, \\ 0, & \text{otherwise}. \end{cases}
$$

對實數線上任何 cdf $H(\cdot)$：

$$
\sup_{x \in \mathbb{R}}\left|\Delta_T(x)\right| \ge \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}\,h\left(\frac{T\sqrt{2\pi}}{2}\eta\right),
$$

其中

$$
\eta = \sup_{x \in \mathbb{R}}\left|H(x) - \Phi(x)\right|,\qquad
\Delta_T(t) = \int_{-\infty}^{\infty}\left[H(t - x) - \Phi(t - x)\right]v_T(x)\,dx,
\qquad
h(u) = \pi u\int_u^\infty v_T\left(\frac{t}{T}\right)\frac{dt}{T}.
$$

（講義也給了 $h(u)$ 的閉式，PDF 文字層抽出來不完整。以下**不是逐字稿內容**，是依 $v_T$ 的定義推論的閉式：$v_T\left(\frac{t}{T}\right)\frac{1}{T} = \frac{1 - \cos t}{\pi t^2}$，所以 $h(u) = u\int_u^\infty\frac{1 - \cos t}{t^2}dt = 1 - \cos u + u\int_u^\infty\frac{\sin x}{x}dx = 1 - \cos u + u\left(\frac{\pi}{2} - \int_0^u\frac{\sin x}{x}dx\right)$，最後一步分部積分。）

【口頭】[▶ 2:01:01](https://youtu.be/qBecd6V5lUw?t=7261)
- 線性非時變濾波器：輸入和輸出在時域是**摺積**，在頻域（特徵函數）是**相乘**。
- 這個濾波器 $\frac{1 - \cos Tx}{\pi Tx^2}$ 可以寫成 $\frac{2\sin^2(Tx/2)}{\pi Tx^2}$，它的傅立葉轉換是從 $-T$ 到 $T$、高度 $1$ 的三角波，截掉了（band-limited）。
- [▶ 2:02:03](https://youtu.be/qBecd6V5lUw?t=7323) 濾波器越接近方波越好，但不能完全是方波。選更好的濾波器可以比 Beek 好，但可能沒辦法比 Shiganov 好（他用完全不同的新技巧）；工程上已經很夠了。
- [▶ 2:02:36](https://youtu.be/qBecd6V5lUw?t=7356) $H$ 就是我們的 $F_n$，$\eta$ 是 $H$ 和高斯之間的最大差距。兩個訊號（標準訊號 $\Phi$ 和訊號 $H$）各自通過濾波器 $v_T$，輸出是 $H * v_T$ 和 $\Phi * v_T$（摺積就是 $\int(\cdot)(t - x)v_T(x)dx$），相減就是 $\Delta_T$。

#### Summary（`BE-8`）[▶ 2:05:43](https://youtu.be/qBecd6V5lUw?t=7543)

$\eta$ 是任何 cdf $H$ 和標準常態 cdf $\Phi$ 之間想要的差距。代入 $h$ 的定義：

$$
\begin{aligned}
\sup_{x \in \mathbb{R}}\left|\left[H(x) - \Phi(x)\right] * v_T(x)\right|
&\ge \frac{1}{2}\eta - \frac{6}{T\pi\sqrt{2\pi}}\cdot\pi\cdot\frac{T\sqrt{2\pi}}{2}\eta\int_{T\sqrt{2\pi}\eta/2}^{\infty}v_T\left(\frac{t}{T}\right)\frac{dt}{T}
= \frac{1}{2}\eta - 3\eta\int_{\sqrt{2\pi}\eta/2}^{\infty}v_T(y)\,dy \\
&= \sup_{x \in \mathbb{R}}\left|H(x) - \Phi(x)\right|\left(\frac{1}{2} - 3\int_{\sqrt{2\pi}\eta/2}^{\infty}v_T(y)\,dy\right).
\end{aligned}
$$

（第二個等號代 $y = \frac{t}{T}$。）

**Observation**：**濾波器輸出的最大絕對值，可以 bound 住輸入的最大絕對值**（輸出 $\ge$ 某個常數 × 輸入）。

【口頭】[▶ 2:04:10](https://youtu.be/qBecd6V5lUw?t=7450)
- 經過濾波器再估差距，濾波器選得好就很好估、估得很準。
- 這是單向的關係：**輸入的差距大，輸出的差距一定大**；但輸入的差距小，輸出的差距還是可能很大，因為輸入可能在某些點被濾波器累積、放大。所以是 lower bound。
- [▶ 2:05:13](https://youtu.be/qBecd6V5lUw?t=7513) 後面的補償項用到 sinc 函數，因為濾波器在頻域是截斷的。
- [▶ 2:07:13](https://youtu.be/qBecd6V5lUw?t=7633) 例如輸入 $A$、輸出 $B$：$A$ 大 $B$ 才會大；$A$ 小 $B$ 還是可能大。我們看的都是 worst case（sup）。

【口頭】[▶ 2:07:43](https://youtu.be/qBecd6V5lUw?t=7663) 證明下次再講（`BE-9` 起：分三種情況 $\eta = H(x_0) - \Phi(x_0)$、$\eta = \Phi(x_0) - H(x_0)$、$\eta$ 是左極限）。

---

## 6. 一頁速查表

### 無窮可分分布

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| Theorem 28.3 收尾（`28-20`–`28-22`） | 滿足三條件的陣列，極限律是 canonical representation | $\sum_k(\varphi_{X_{n,k}} - 1) = \int(e^{itx} - 1 - itx)\frac{1}{x^2}\mu_n(dx)$，$\mu_n(-\infty, x] = \sum_k\int_{-\infty}^{x}y^2dF_{n,k}$；Helly（有限測度版）取子序列 $\mu_{n_j} \xrightarrow{v} \mu$；$f \to 0$ 在 $\infty$ 用 $\frac{2\lvert t\rvert}{\lvert x\rvert}$ |
| canonical form 的來源 | $\log\varphi = \log(1 + (\varphi - 1))$ 的一階 Taylor | 二階以上的項由三條件變小 |
| 雙邊指數（`28-23`） | $\mu(dx) = \lvert x\rvert e^{-\lvert x\rvert}dx$，$\mu(\mathbb{R}) = 2$ | $\exp\{2\int_0^\infty\frac{\cos tx - 1}{x}e^{-x}dx\} = \frac{1}{1 + t^2}$ |
| 中心化指數（`28-24`） | $\mu(dx) = xe^{-x}dx$，$\mu(\mathbb{R}) = 1$ | $\frac{e^{-it}}{1 - it}$ |
| Cauchy（`28-25`） | 變異數無限，形式改成 $\exp\{\int(e^{itx} - 1 - \frac{itx}{1 + x^2})\frac{1 + x^2}{x^2}\mu(dx)\}$ | $\mu(dx) = \frac{dx}{\pi(1 + x^2)}$ 得 $e^{-\lvert t\rvert}$ |

### Ninness 強大數法則

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| Ninness 定理（`N-2`） | $\sum_{k,\ell=i+1}^{j}E[X_kX_\ell] \le C(j - i)^\beta$，$\beta > 1$ ⇒ $\frac{1}{n^\alpha}S_n \to 0$ a.s.，$\forall\alpha > \frac{\beta}{2}$ | $2^m \le n < 2^{m+1}$；Billingsley 12.2 極大不等式 $\Pr[\max_{\ell\le N}\lvert S_\ell\rvert \ge \lambda] \le \frac{KC}{\lambda^2}N^\beta$；$\lambda = \varepsilon2^{m\alpha}$，$\sum_m 2^{-(2\alpha - \beta)m} < \infty$；第一 Borel-Cantelli |
| 例子 1（`N-7`） | $E[v_nv_m] = \frac{1 + \lvert n - m\rvert^p}{1 + \lvert n - m\rvert^q}$ ⇒ $E\lvert S_j - S_i\rvert^2 \le \frac{5q - 1}{q - 1}m^{p+1}$ | 單和 $\sum_u(m - u)f(u)$、和換積分 |
| 例子 2（`N-11`） | WSS 且 $S_v(f) \le P$ ⇒ $E\lvert S_j - S_i\rvert^2 \le Pm$ | $\sum\sum R_v(k - \ell) = \int S_v\lvert\sum e^{i2\pi kf}\rvert^2df$ |

### 布朗運動

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 三個公設（`37-3`） | $W_0 = 0$；獨立增量；$W_t - W_s \sim N(0, t - s)$ | （+ 公設 4：路徑連續） |
| 動差（`37-5`） | $EW_t = 0$，$EW_t^2 = t$，$E[W_sW_t] = \min\{s, t\}$ | 一定要做出差距：$W_s(W_t - W_s) + W_s^2$ |
| 聯合密度（`37-6`） | $\prod_i\frac{1}{\sqrt{2\pi(t_i - t_{i-1})}}e^{-(w_i - w_{i-1})^2/(2(t_i - t_{i-1}))}$ | 增量獨立；$\mathbf{I} = \mathbf{T}\mathbf{W}$，$\lvert\det\mathbf{T}\rvert = 1$ |
| 尺度變換（`37-11`） | $\frac{1}{c}W_{c^2t}$ 是布朗運動 | 變異數 $\frac{1}{c^2}(c^2t - c^2s)$；斜率放大 $c$ 倍 ⇒ 不規則 |
| 時間反轉（`37-16`） | $tW_{1/t}$ 是布朗運動 | 增量寫成獨立增量的組合，聯合高斯 + 不相關 |
| $\sup\lvert W_n\rvert = \infty$（`37-21`） | w.p. 1 | $\Pr[\sup < x] \le \Pr[\lvert W_1\rvert < x/\sqrt{n}] \to 0$ |
| $\sup W_n = \infty$、$\inf W_n = -\infty$（`37-22`） | w.p. 1 ⇒ 原點不可微 | $\{\sup W_n < \infty\}$ 是 tail event（0-1 律）+ 對稱 + 上一條 |
| Theorem 37.3 | 處處不可微 w.p. 1 | 任何 $t_0$ 都可當新原點（+ 額外論證） |
| strong Markov（37.5）、反射 | $W_{t+\tau} - W_\tau$、$W_\tau - (W_t - W_\tau)$ 都是布朗運動 | 都回到三個公設 |
| Skorohod embedding（37.6、37.7） | 均值 $0$、變異數有限的 $X$：$W_\tau \overset{d}{=} X$，$E\tau = EX^2$，$E\tau^2 \le 4EX^4$；序列版 $W_{\tau_n} \overset{d}{=} S_n$ | （不證） |
| 泛函 CLT（37.8） | $E X^4 < \infty$：階梯過程 $\frac{S_k}{\sigma\sqrt{n}}$ 在 sup 距離下接近布朗運動 | （不證） |

### Berry-Esseen

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| Berry-Esseen（`BE-3`–`BE-4`） | $\sup_x\lvert F_n(x) - \Phi(x)\rvert \le C\frac{\beta_3}{\sigma^3\sqrt{n}}$；獨立版 $\le C\frac{r_n}{s_n^3}$ | 只用前三階動差；$\frac{1}{\sqrt{n}}$ 不能改善 |
| 常數（`BE-5`） | Feller 6／3；Beek 0.7975；Shiganov 0.7915／0.7655 | |
| 濾波器 Lemma（`BE-7`–`BE-8`） | $v_T(x) = \frac{1 - \cos Tx}{\pi Tx^2}$（頻域三角波）；$\sup\lvert\Delta_T\rvert \ge \eta\left(\frac{1}{2} - 3\int_{\sqrt{2\pi}\eta/2}^\infty v_T\right)$ | 輸出最大值 bound 住輸入最大值（下界） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Berry-Esseen 濾波器 Lemma 的完整證明（三種情況）與定理的證明 | [第 13 集](13-berry-esseen-proof-and-basic-order-statistics.md)（`13.pdf` `BE-9` 起） |
| 高斯近似的準確度 | Order statistics（`14.pdf`–`17.pdf`，預計第 13–14 集）：老師說高斯近似在工程上非常好用 |
| Kolmogorov 0-1 律、Kolmogorov 極大不等式（Theorem 22.4） | 回顧第 07 集（Section 22） |
| Skorohod 定理（Theorem 25.6，第 10 集）與 Skorohod embedding（37.6、37.7） | 同一個人的兩個不同定理：前者造共同機率空間，後者把隨機變數嵌進布朗運動 |
| 第一 Borel-Cantelli + 幾何子序列 | 回顧第 01、07 集的強大數法則證明 |

---

## 附：本集一句話總結

> **Theorem 28.3 用「$\mu_n(dx) = \sum_k x^2dF_{n,k}$ + 有限測度版 Helly」證完，canonical form 其實就是 $\log\varphi$ 的一階 Taylor 展開（Cauchy 這種變異數無限的要換形式）；Ninness 證明強大數法則只要「視窗內二階動差總和 $\le C(j - i)^\beta$」——雜訊功率頻譜有界，樣本平均就是一致估計；布朗運動由三個公設（從 0 出發、獨立增量、高斯增量）決定，尺度與時間反轉都不變，所以 $\sup W_n = \infty$、$\inf W_n = -\infty$、路徑處處不可微，而泛函 CLT 說累加過程會趨近布朗運動；最後 Berry-Esseen 告訴我們 CLT 的誤差是 $C\frac{\beta_3}{\sigma^3\sqrt{n}}$，只靠前三階動差，老師用帶限濾波器的觀點來證。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. 講義 `N-11` 例子 2 取 $\beta = 1$，但 `N-2` 定理與 `N-3` 極大不等式都要求 $\beta > 1$。筆記改用 $\beta' \in (1, 2)$ 繞過（結論不變）；講義是否另有 $\beta = 1$ 的版本，待確認。
3. 講義 `37-22` 的 0-1 律論證：$A_k = \bigcap_{j \le k}\{\max_{n \le j}W_n < \infty\}$ 其實是整個 $\Omega$，「$A = \bigcap_kA_k$」不成立。筆記改用 tail event + Kolmogorov 0-1 律（老師口頭說課本就是這樣一句話帶過）。講義原意待確認。
4. `37-2` 講義與老師都說愛因斯坦因布朗運動得諾貝爾獎；講義與逐字稿之外無法查證，照錄。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec12 錄影逐字稿（whisper large-v3-turbo，2:08:11）與講義 `10.pdf`（`28-20`–`28-25`）、`11.pdf`（`N-1`–`N-12`）、`12.pdf`（Section 37，`37-1`–`37-29`）、`13.pdf`（`BE-2`–`BE-8`）整理。*
