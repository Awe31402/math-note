---
course: 通訊高等機率（陽明交大電機系，109學年度，陳伯寧）
episode: 10
lecture: Lec10
date: 待補
video: https://youtu.be/Z01lemAdDlE
notes: '講義 `8.pdf`（Section 26: Characteristic Functions）`26-55` ～ `26-66`；`9.pdf`（Section 27: The Central Limit Theorem）`27-1` ～ `27-22`'
---

# 第 10 集 · Lec10：傅立葉級數與 Weyl 準則、中央極限定理與 Lindeberg 定理 [▶ 影片](https://youtu.be/Z01lemAdDlE)

← 上一集：[09](09-characteristic-functions-uniqueness-and-continuity-theorems.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) →

> **課程**：通訊高等機率（Advanced Probability for Communications，課號 `ECM9028`），陽明交大電機系 109 學年度 — 第 10 集
> **講者**：陳伯寧教授（Po-Ning Chen）
> **來源**：YouTube 錄影逐字稿（2:06:12，whisper large-v3-turbo）＋ 講義 `8.pdf` `26-55`–`26-66`、`9.pdf` `27-1`–`27-22`
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【講義補充】` 講義有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Taylor（泰勒）」聽成「Tether / Tiler / Tyler / 胎的 / 態度」，「傅立葉轉換／傅立葉級數」聽成「負列轉換 / 負率的轉換 / 負列極數 / 負列急速 / 複裂轉換 / 複利的極速」，「特性函數（characteristic function）」聽成「特型函數」，「uniqueness theorem」聽成「unique theorem / Unity Theorem / United theorem / Uniquity Theorem」，「point mass／probability mass」聽成「Point Math / Properity Math / point max / Provetic Mass」，「amplitude」聽成「amperature」，「sinc」聽成「sync」，「interpolation」聽成「Interpellation」，「dominated convergence theorem」聽成「Dominion Confusion Theory / Dominicompressor」，「monotone」聽成「Molotone」，「Fubini」聽成「負比尼」，「bounded support」聽成「bonding support / bounty support」，「Helly」聽成「Helithere」，「seed（種子）」聽成「C的 / SEED / 細節」，「Weyl's criterion」聽成「Wells Criterion」，「modulo」聽成「modular / moduAL / 抹9」，「floor function」聽成「flower function」，「Gaussian（高斯）」聽成「高選 / 高4 / 高10 / 高時 / 高死 / 高公司」，「趨近於」聽成「去那個 / 齊均於 / 均勁的 / 區距離 / 拒絕你 / 去距離 / 均衡於」，「中央極限定理」聽成「中環經驗定理 / 中下經濟定理 / 中央天經理 / 中環基金定理 / 中央間定理 / centralimithere」，「i.i.d.」聽成「RID / ID」，「L'Hôpital's rule」聽成「L-Hospital's Rule / L-hardt-Rule」，「Skorohod's theorem」聽成「score hole theory / scorehold theorem / Score-Holt theorem」，「probability space」聽成「Profit Space / public space / publish space / privile space」，「Lindeberg」聽成「Lindberg / Linderberg / Lindenburg」，「Lyapunov」聽成「Liapunov / Leopneau / Liapunov / Lea-Ponov / The Abnorm of」，「de Moivre」聽成「Demoris」，「triangular array」大致正確，「uniformly integrable」聽成「Uniformly Integrability / Uniform Intergrouping」，「supremum」聽成「Supplement / Supremant」，「truncation」聽成「tuncation」，「lemma」聽成「lama / LEMA」，「modulus at most 1」聽成「modular at most 1 / modulate as more 1」，「Goncharov」聽成「Guntural / Control of / Country of / Gounter of」，「coupon collector」大致正確，「distributed storage」聽成「distribute storage」，「asymptotically negligible」大致正確。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集把 Section 26（特徵函數）收尾，再正式進入 Section 27（中央極限定理）。前半段：(1) 再講一次上集最後的「傅立葉級數版唯一性定理」——支撐在 $[0, 2\pi]$ 時，只要特徵函數在**整數點**的取樣 $c_m = \varphi_X(m)$（就是傅立葉係數）就能決定分布，老師把它連到通訊的**取樣定理**；代價是**兩個端點 $0$ 與 $2\pi$ 的質量怎麼分，分不出來**。(2) 用它證明 **Weyl 準則**：亂數產生器用 $k\theta$ 取小數部分時，$\theta$ 是**無理數**才會趨近均勻分布，有理數一定有週期。(3) 傅立葉轉換的連續性、Taylor 展開、可微性三個問題（$\frac{\sin x}{x}$ 的轉換不連續）。後半段：(4) **Lindeberg-Lévy 定理**（i.i.d. 的 CLT）用 L'Hôpital 兩頁證完；(5) 不同分布時改用「Taylor 展開到二階 + 乘積差 $\le$ 差的和」的證法；(6) Example 27.2：用 CLT 與 **Skorohod 定理**得到 $\frac{1}{\bar{X}_n}$ 也近似高斯；(7) **Lindeberg 條件與 Lindeberg 定理**的完整證明、它和 uniform integrability 的相似處、逆定理需要「沒有人 dominate」的前提與反例；(8) 有界 ⇒ Lindeberg 成立，以及 **Goncharov 定理**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場複習：三顆星不等式、唯一性定理、連續性定理](#1-開場複習三顆星不等式唯一性定理連續性定理)
- [2. 傅立葉級數決定有界支撐的分布（`26-55`–`26-61`）](#2-傅立葉級數決定有界支撐的分布26-5526-61)
  - [2.1 為什麼只要整數點：取樣定理的觀點](#21-為什麼只要整數點取樣定理的觀點)
  - [2.2 再看一次證明（`26-55`–`26-57`）](#22-再看一次證明26-5526-57)
  - [2.3 傅立葉係數就是特徵函數的取樣（`26-58`–`26-59`）](#23-傅立葉係數就是特徵函數的取樣26-5826-59)
  - [2.4 缺點：端點 $0$ 與 $2\pi$ 的質量分不出來（`26-59`–`26-61`）](#24-缺點端點-0-與-2pi-的質量分不出來26-5926-61)
  - [2.5 傅立葉級數版的連續性定理（`26-61`）](#25-傅立葉級數版的連續性定理26-61)
- [3. Uniformly distributed modulo 1 與 Weyl 準則（`26-62`–`26-63`）](#3-uniformly-distributed-modulo-1-與-weyl-準則26-6226-63)
- [4. 傅立葉轉換的三個問題（`26-64`–`26-66`）](#4-傅立葉轉換的三個問題26-6426-66)
- [5. 中央極限定理：Lindeberg-Lévy 定理（Theorem 27.1，`27-1`–`27-3`）](#5-中央極限定理lindeberg-lévy-定理theorem-27127-127-3)
- [6. 不同分布時的證明想法（`27-4`–`27-7`）](#6-不同分布時的證明想法27-427-7)
- [7. 應用：估計指數分布的參數（Example 27.2，`27-8`–`27-10`）](#7-應用估計指數分布的參數example-27227-827-10)
- [8. Lindeberg 定理（Theorem 27.2，`27-11`–`27-17`）](#8-lindeberg-定理theorem-27227-1127-17)
  - [8.1 三角陣列與 Lindeberg 條件（`27-11`）](#81-三角陣列與-lindeberg-條件27-11)
  - [8.2 定理與 i.i.d. 是特例（`27-12`）](#82-定理與-iid-是特例27-12)
  - [8.3 證明（`27-13`–`27-17`）](#83-證明27-1327-17)
- [9. 逆定理與反例（`27-17`–`27-19`）](#9-逆定理與反例27-1727-19)
- [10. 有界 ⇒ Lindeberg 成立；Goncharov 定理（`27-20`–`27-22`）](#10-有界--lindeberg-成立goncharov-定理27-2027-22)
- [11. 預告：Lyapunov 條件](#11-預告lyapunov-條件)
- [12. 一頁速查表](#12-一頁速查表)
- [13. 與後續集數的連結](#13-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場複習：三顆星不等式、唯一性定理、連續性定理 | [▶ 00:00](https://youtu.be/Z01lemAdDlE?t=0) | `26-9`、`26-25`、`26-45`（回顧） |
| 傅立葉級數版唯一性定理：取樣定理的觀點與證明 | [▶ 06:10](https://youtu.be/Z01lemAdDlE?t=370) | `26-55`–`26-57` |
| 傅立葉係數 = 特徵函數的整數點取樣；端點質量分不出來 | [▶ 24:09](https://youtu.be/Z01lemAdDlE?t=1449) | `26-58`–`26-61` |
| Weyl 準則：亂數種子要選無理數 | [▶ 35:57](https://youtu.be/Z01lemAdDlE?t=2157) | `26-62`–`26-63` |
| 傅立葉轉換：連續性、Taylor 展開、可微性 | [▶ 43:42](https://youtu.be/Z01lemAdDlE?t=2622) | `26-64`–`26-66` |
| 中央極限定理與 Lindeberg-Lévy 定理的證明 | [▶ 46:47](https://youtu.be/Z01lemAdDlE?t=2807) | `27-1`–`27-3` |
| 不同分布時的證明想法 | [▶ 59:31](https://youtu.be/Z01lemAdDlE?t=3571) | `27-4`–`27-7` |
| Example 27.2 與 Skorohod 定理 | [▶ 1:11:17](https://youtu.be/Z01lemAdDlE?t=4277) | `27-8`–`27-10` |
| Lindeberg 條件、Lindeberg 定理與證明 | [▶ 1:21:31](https://youtu.be/Z01lemAdDlE?t=4891) | `27-11`–`27-17` |
| 逆定理與反例 | [▶ 1:48:42](https://youtu.be/Z01lemAdDlE?t=6522) | `27-17`–`27-19` |
| 有界 ⇒ Lindeberg；Goncharov 定理；預告 Lyapunov | [▶ 1:57:54](https://youtu.be/Z01lemAdDlE?t=7074) | `27-20`–`27-22` |

---

## 1. 開場複習：三顆星不等式、唯一性定理、連續性定理

[▶ 00:00](https://youtu.be/Z01lemAdDlE?t=0)

【口頭】上週進度很快，這週要證新定理之前，先把三個重點再講一次。

1. **帶餘項的 Taylor 展開**（第 09 集 `26-9` 的三顆星不等式）[▶ 00:30](https://youtu.be/Z01lemAdDlE?t=30)：
   $$
   \left|e^{ix} - \sum_{k=0}^{n}\frac{(ix)^k}{k!}\right| \le \min\left\{\frac{|x|^{n+1}}{(n+1)!},\ \frac{2|x|^n}{n!}\right\}.
   $$
   【口頭】$e^{itx}$ 就是傅立葉轉換的基底，所以這個不等式在通訊和機率上都非常重要。今天後半的中央極限定理就是靠它。

2. **唯一性定理**（第 09 集 Theorem 26.2，`26-25`）[▶ 01:33](https://youtu.be/Z01lemAdDlE?t=93)：給特徵函數，就能用一個（帶極限的）公式算出**兩端點都沒有點質量**的區間 $(a, b]$ 的機率。
   - 【口頭】兩端點沒有點質量時，端點加不加等號都一樣。講義右邊寫 $\le$、左邊寫 $<$，只是為了讓 $a \to -\infty$ 時直接變成 cdf $\Pr[X \le b]$。
   - 【口頭】[▶ 03:08](https://youtu.be/Z01lemAdDlE?t=188) 只知道連續點的值，**cdf 還是唯一決定**：cdf 定義上是**右連續**的，不連續點的值就是從右邊逼近的極限。
   - 【口頭】但 **pdf 不唯一**：pdf 的定義只要求「積分得到區間機率」，改掉可數個點的值積分不變。
     （⚠️ 逐字稿缺字：逐字稿作「PDF可以不為1 但是CDF一定為1 所以它叫Unity Theorem」；依上下文應為「pdf 不唯一，cdf 一定唯一，所以叫 Uniqueness Theorem」。）

3. **連續性定理**（第 09 集 Theorem 26.3，`26-45`）[▶ 04:38](https://youtu.be/Z01lemAdDlE?t=278)：$X_n \Rightarrow X$ 若且唯若特徵函數**逐點**收斂。記得 convergence in distribution 只要求在**連續點**收斂；若連不連續點都要收斂，很多應該收斂的例子都不會收斂（第 08 集的例子）。

---

## 2. 傅立葉級數決定有界支撐的分布（`26-55`–`26-61`）

### 2.1 為什麼只要整數點：取樣定理的觀點

[▶ 06:10](https://youtu.be/Z01lemAdDlE?t=370)

**定理（`26-55`，第 09 集 §8 已敘述）**：設 $X$ 的支撐包含在 $[0, 2\pi]$ 內，$0 < a < b < 2\pi$，$\Pr[X = a] = \Pr[X = b] = 0$。則

$$
\Pr\left[a < X \le b\right] = \lim_{m \to \infty}\int_a^b\sigma_m(t)\,dt,
\qquad
\sigma_m(t) = \frac{1}{2\pi m}\int_0^{2\pi}\frac{\sin^2\left[m(x - t)/2\right]}{\sin^2\left[(x - t)/2\right]}\,dF_X(x).
$$

【口頭】先不要看證明，先看這個定理的**概念**：

- 一般的唯一性定理要知道**所有** $t$ 的 $\varphi(t)$（$t = 1.1, 1.2, 1.3, \dots$ 都要）。
- [▶ 07:42](https://youtu.be/Z01lemAdDlE?t=462) 但如果支撐有界（$[0, 2\pi]$ 只是範例，$[0, 4\pi]$、$[1, 2]$ 都可以，平移、縮放即可），把 $[0, 2\pi]$ 上的分布想像成**週期性地重複**（$2\pi$ 到 $4\pi$ 再來一次……），就變成週期函數。學通訊的人知道：週期函數的頻譜**只要取樣**就夠了，中間的點不知道也沒關係。[▶ 08:12](https://youtu.be/Z01lemAdDlE?t=492) 這就是**取樣定理（sampling theorem）**的另一種寫法——機率學家和通訊學家在想同一件事。
- [▶ 10:19](https://youtu.be/Z01lemAdDlE?t=619) 那個 $\frac{\sin^2}{\sin^2}$ 看起來像內插（interpolation），其實是 $e^{isk}$（$k$ 是整數）的線性組合：$s$ 就是原來 $e^{itx}$ 的 $t$，但只取**整數** $k$——**只看基頻的整數倍頻率**（$1$ 倍、$2$ 倍……到 $m$ 倍）。非整數倍的頻率完全不影響。這也和 sinc 有關：把一段區間截掉，頻域一定會出現 sinc。
- [▶ 14:26](https://youtu.be/Z01lemAdDlE?t=866) **極限在外面**：工程上都是最後才取極限（碼長 $1000$、$1002$、$1004$ 的效能，再問碼長到無限大時如何）。$m$ 代表看到幾倍頻；實作上 $m$ 取到 $10$ 不夠接近，就把第 $11$ 倍、第 $12$ 倍加進來——前提是**高頻成分要慢慢衰減**，在工程上通常合理。
- [▶ 15:58](https://youtu.be/Z01lemAdDlE?t=958) 證明時極限一定要搬到積分裡面，這需要**控制收斂定理**（或單調收斂定理）。

### 2.2 再看一次證明（`26-55`–`26-57`）

[▶ 16:28](https://youtu.be/Z01lemAdDlE?t=988)

（證明細節見[第 09 集 §8](09-characteristic-functions-uniqueness-and-continuity-theorems.md#8-預告uniformly-distributed-modulo-1-與傅立葉級數26-5526-57)，這裡記老師這次的講法。）

1. **Fubini 交換積分**：被積函數有界（$\frac{\sin^2(ms/2)}{\sin^2(s/2)} \le m^2$），積分範圍有限，對機率測度積分一定有限，所以可以換。再把 $x - t$ 換成 $t - x$（有平方，正負號無所謂），令 $s = t - x$：
   $$
   \int_a^b\sigma_m(t)\,dt = \int_0^{2\pi}\left[\frac{1}{2\pi m}\int_{a-x}^{b-x}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds\right]dF_X(x).
   $$
2. [▶ 18:00](https://youtu.be/Z01lemAdDlE?t=1080) **離開原點的部分積分 $\to 0$**：在 $-2\pi$ 到 $2\pi$ 之間挖掉 $(-\delta, \delta)$，$s \ne 0$ 時 $\sin^2(s/2)$ 不是 $0$，前面有 $\frac{1}{m}$，$m \to \infty$ 時 $\to 0$；由控制收斂定理，不管 $\delta$ 多小，外面的積分都 $\to 0$。（$s$ 接近 $\pm 2\pi$ 的細節見第 09 集 §8 的註記。）
3. [▶ 19:33](https://youtu.be/Z01lemAdDlE?t=1173) **$-\pi$ 到 $\pi$ 的總積分是 $1$**：$\frac{\sin^2(ms/2)}{\sin^2(s/2)} = \sum_{\ell=0}^{m-1}\sum_{k=-\ell}^{\ell}e^{isk}$（有限和，可以和積分交換）。$\int_{-\pi}^{\pi}e^{isk}ds$ 只有 $k = 0$ 是 $2\pi$，其他整數 $k$ 都是 $0$（sinc 在非零整數點都是 $0$）。所以每個 $\ell$ 貢獻 $2\pi$，總共 $2\pi m$，除以 $2\pi m$ 得 $1$。合併 2：**所有的 $1$ 都集中在 $s = 0$ 附近**。
   【口頭】[▶ 12:53](https://youtu.be/Z01lemAdDlE?t=773) 那個恆等式只是兩次等比級數求和（首項 $\times\frac{1 - \text{公比}^{\text{項數}}}{1 - \text{公比}}$），左右對稱所以 $\cos$ 項消掉，只剩 $\sin$。
4. [▶ 21:04](https://youtu.be/Z01lemAdDlE?t=1264) **為什麼要看 $-2\pi$ 到 $2\pi$**：$a, b, x$ 都在 $[0, 2\pi]$，所以 $a - x$、$b - x$ 會落在 $(-2\pi, 2\pi)$。積分區間 $[a - x, b - x]$ **有沒有蓋到 $0$** 決定一切：
   $$
   \lim_{m \to \infty}\frac{1}{2\pi m}\int_{a-x}^{b-x}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds =
   \begin{cases}
   0, & x < a \text{ 或 } x > b, \\
   1, & a < x < b.
   \end{cases}
   $$
   【口頭】[▶ 22:07](https://youtu.be/Z01lemAdDlE?t=1327) 這跟唯一性定理用 $\frac{\sin x}{x}$ 的證明一模一樣的概念。端點 $x = a$、$x = b$ 不討論，因為假設它們沒有點質量。
   【口頭】$a$ 不可以是 $0$，$b$ 不可以是 $2\pi$——傅立葉級數對兩端點完全無法預測，下面 §2.4 會說明。
5. 由控制收斂定理，$\lim_m\int_a^b\sigma_m = \Pr[a < X < b]$。$\blacksquare$

【口頭】[▶ 24:09](https://youtu.be/Z01lemAdDlE?t=1449) 證明不難；用理解的方式記，幾年後細節忘了也沒關係，應該忘記細節——但要記得它和通訊的關係。

### 2.3 傅立葉係數就是特徵函數的取樣（`26-58`–`26-59`）

[▶ 24:40](https://youtu.be/Z01lemAdDlE?t=1480)

**傅立葉係數（`26-58`）**：

$$
c_m = \int_0^{2\pi}e^{imx}\,dF_X(x),\qquad m = 0, \pm1, \pm2, \dots
$$

也就是 $c_m = \varphi_X(m)$：**特徵函數在整數點的取樣**。而且

$$
\sigma_m(t) = \frac{1}{2\pi m}\int_0^{2\pi}\sum_{\ell=0}^{m-1}\sum_{k=-\ell}^{\ell}e^{i(x - t)k}\,dF_X(x) = \frac{1}{2\pi m}\sum_{\ell=0}^{m-1}\sum_{k=-\ell}^{\ell}c_k\,e^{-itk}.
$$

所以（`26-59`）：**支撐在 $[0, 2\pi]$ 的分布，由 $\{\varphi_X(m)\}_{m \in \mathbb{Z}}$ 唯一決定**。

- **推廣**：任何有界支撐的分布，都由特徵函數的取樣決定（取樣週期要選對）。【口頭】週期若是 $[0, T]$，取樣間隔大約是 $\frac{1}{T}$ 的倍數；週期放大兩倍，取樣密度就密兩倍。
- 【口頭】[▶ 25:11](https://youtu.be/Z01lemAdDlE?t=1511) 機率的寫法是「切一個範圍」：$\sigma_m$ 只看到第 $m$ 倍頻，$m = 1$ 拉進一圈、$m = 2$ 再拉一圈……一層一層往外堆，做線性組合。早期工程論文真的這樣一層一層做，很好用。這個結論書上沒有，老師特別寫在投影片上。

### 2.4 缺點：端點 $0$ 與 $2\pi$ 的質量分不出來（`26-59`–`26-61`）

[▶ 27:13](https://youtu.be/Z01lemAdDlE?t=1633)

**例子（`26-59`）**：$\Pr[X = 0] = 1$、$\Pr[Y = 2\pi] = 1$。

- 兩個 cdf 完全不同（一個在 $0$ 跳到 $1$，一個在 $2\pi$ 跳到 $1$）；特徵函數也不同：$\varphi_X(t) = 1$、$\varphi_Y(t) = e^{i2\pi t}$。用一般的唯一性定理分得出來。
- 但**在整數點**：$\varphi_X(m) = 1 = e^{i2\pi m} = \varphi_Y(m)$。取樣後完全一樣，傅立葉級數分不出來。
- 這不違反定理：定理只算 $0 < a < b < 2\pi$ 的 $\Pr[a < X < b]$，例如 $a = 0.1$、$b = 0.9$，兩個分布都是 $0$。
- 【口頭】[▶ 29:18](https://youtu.be/Z01lemAdDlE?t=1758) 一般唯一性定理可以取 $a = -0.9$、$b = 0.9$，把 $X$ 的質量框進來（得 $1$）而 $Y$ 的得 $0$，所以分得出來；傅立葉級數版**不允許**看 $-0.9$。

**Observation（`26-59`）**：$\Pr[X = 0] + \Pr[X = 2\pi]$ 相同的分布，用傅立葉級數分不出來。

【口頭】[▶ 30:21](https://youtu.be/Z01lemAdDlE?t=1821) 取樣一定會損失資訊；工程上不在乎，但數學上要講清楚損失了什麼——**損失的是兩端點的質量怎麼分配**。例如兩端點合計有質量 $0.5$：可能 $0$ 那裡 $0.5$、$2\pi$ 那裡 $0$（cdf 從 $0.5$ 出發走到 $1$），也可能 $0.2$ 與 $0.3$（cdf 從 $0.2$ 出發走到 $0.7$），也可能 $0.1$ 與 $0.4$……[▶ 30:51](https://youtu.be/Z01lemAdDlE?t=1851) 中間曲線的**形狀**完全確定，但整條曲線可以**平行上下移動**。

**Corollary（`26-60`）**：支撐在 $[0, 2\pi]$，$0 < a < b < 2\pi$（**不必**假設 $a, b$ 沒有點質量），則

$$
\frac{1}{2}\Pr[X = a] + \Pr[a < X < b] + \frac{1}{2}\Pr[X = b] = \lim_{m \to \infty}\int_a^b\sigma_m(t)\,dt.
$$

**證明（`26-60`–`26-61`）**[▶ 32:53](https://youtu.be/Z01lemAdDlE?t=1973)：$\frac{\sin^2(ms/2)}{\sin^2(s/2)}$ 是**有界偶函數**，所以 $\frac{1}{2\pi m}\int_{-\pi}^{0} = \frac{1}{2\pi m}\int_0^{\pi}$，兩者和為 $1$，各是 $\frac{1}{2}$。於是

$$
\lim_{m \to \infty}\frac{1}{2\pi m}\int_{a-x}^{b-x}\frac{\sin^2(ms/2)}{\sin^2(s/2)}\,ds =
\begin{cases}
0, & x < a \text{ 或 } x > b, \\
\frac{1}{2}, & x = a \text{ 或 } x = b, \\
1, & a < x < b,
\end{cases}
$$

再對 $dF_X(x)$ 積分（控制收斂定理）即得。$\blacksquare$

【口頭】數學上嚴格來說端點的值應該叫 indeterminate；這裡用「偶函數、左右各一半」把它定成 $\frac{1}{2}$，不違反定理。這是書上沒有的延伸。

### 2.5 傅立葉級數版的連續性定理（`26-61`）

[▶ 34:24](https://youtu.be/Z01lemAdDlE?t=2064)

**Theorem（`26-61`）**：設 $\{X_n\}$ 的支撐都在 $[0, 2\pi]$，且第 $m$ 個傅立葉係數 $c_m(n) \to c_m$（對每個整數 $m$）。則 $X_n \Rightarrow X$，$X$ 是由 $\{c_m\}$ 決定的分布；**除了**質量在 $\{0, 2\pi\}$ 上怎麼分之外，$X$ 是唯一的。

**證明**：支撐一致有界的隨機變數序列一定是 **tight** 的（$[0, 2\pi]$ 外沒有質量，不會 escape to infinity），其餘和連續性定理 26.3 的證明一樣（Helly 選子序列 + 唯一性）。$\blacksquare$

---

## 3. Uniformly distributed modulo 1 與 Weyl 準則（`26-62`–`26-63`）

[▶ 35:57](https://youtu.be/Z01lemAdDlE?t=2157)

【口頭】數值分析會教很多方法，但不會告訴你**種子（seed）**怎麼選、選了之後數學上有什麼效果。所有數值模擬的基礎是 $[0, 1)$ 上的均勻分布（`rand`），高斯等其他分布都從它產生。做法是 modulo：產生一串**確定的**數，例如 $1.1, 1.6, 3.2, 4.3, 5.2$，扣掉整數部分得 $0.1, 0.6, 0.2, 0.3, 0.2$。

[▶ 37:00](https://youtu.be/Z01lemAdDlE?t=2220) 它的經驗 cdf：每點機率 $\frac{1}{5}$，右連續，在 $0.1$ 跳 $\frac{1}{5}$、在 $0.2$ 跳 $\frac{2}{5}$（出現兩次）、在 $0.3$ 跳 $\frac{1}{5}$、在 $0.6$ 跳 $\frac{1}{5}$ 到 $1$。

【口頭】[▶ 38:01](https://youtu.be/Z01lemAdDlE?t=2281) 老師的真實經驗：他們模擬出來的系統效能比 NASA 底下 JPL 的還好。他們想 JPL 不會錯，一定是自己錯，但程式怎麼查都沒問題。最後換一個亂數函數就解決了——原本的亂數**不夠亂**，產生的不是均勻而是相依的，相依有時讓模擬效果變好、有時變差。夠不夠亂會決定你的效能，這跟種子的選取有關。

#### 設定（`26-62`）

給實數列 $x_1, x_2, \dots$。令 $\mu_n$ 在 $2\pi\left(x_k - \lfloor x_k\rfloor\right)$（$k = 1, \dots, n$）各放質量 $\frac{1}{n}$；$\mu$ 是 $(0, 2\pi]$ 上的均勻分布。則

$$
c_m(n) = \int_0^{2\pi}e^{imx}\mu_n(dx) = \frac{1}{n}\sum_{k=1}^{n}e^{i2\pi m(x_k - \lfloor x_k\rfloor)},
\qquad
c_m = \frac{1}{2\pi}\int_0^{2\pi}e^{imx}dx = \begin{cases}1, & m = 0, \\ 0, & m \ne 0.\end{cases}
$$

【口頭】[▶ 39:03](https://youtu.be/Z01lemAdDlE?t=2343) 均勻分布的傅立葉係數最簡單：取樣後只有 $m = 0$ 是 $1$，其他都是 $0$。

#### Weyl 準則（Weyl's criterion）

由 §2.5 的定理，$\mu_n \Rightarrow \mu$ 只要

$$
\frac{1}{n}\sum_{k=1}^{n}e^{i2\pi m(x_k - \lfloor x_k\rfloor)} \xrightarrow{n \to \infty} 0,\qquad \forall\, m \ne 0.
$$

（$e^{i2\pi m\lfloor x_k\rfloor} = 1$，所以 $\lfloor x_k\rfloor$ 那部分可以直接拿掉。）

【口頭】[▶ 40:04](https://youtu.be/Z01lemAdDlE?t=2404) Weyl 是 ETH 的教授，和愛因斯坦同時期在 ETH；據老師說因為太太是猶太人，二次大戰時去了美國（印象中是 Princeton）。
（⚠️ 逐字稿此處說 Weyl 的「指導教授叫做 Laplace」，和 Laplace 的年代對不上，疑為聽錯或口誤。⚠️ 待確認）

#### 無理數種子 ⇒ 趨近均勻（`26-63`）[▶ 40:35](https://youtu.be/Z01lemAdDlE?t=2435)

取 $x_k = k\theta$，$\theta$ **無理數**。則對 $m \ne 0$，$e^{i2\pi m\theta} \ne 1$（否則 $m\theta$ 是整數，$\theta$ 是有理數），等比級數求和：

$$
\begin{aligned}
\frac{1}{n}\sum_{k=1}^{n}e^{i2\pi m(k\theta - \lfloor k\theta\rfloor)}
&= \frac{1}{n}\sum_{k=1}^{n}e^{i2\pi mk\theta}
= \frac{1}{n}e^{i2\pi m\theta}\frac{1 - e^{i2\pi m\theta n}}{1 - e^{i2\pi m\theta}} \\
&= \frac{1}{n}e^{i2\pi m\theta}\frac{e^{i\pi m\theta n}\left(e^{-i\pi m\theta n} - e^{i\pi m\theta n}\right)}{e^{i\pi m\theta}\left(e^{-i\pi m\theta} - e^{i\pi m\theta}\right)}
= e^{i\pi m\theta(n+1)}\frac{\sin(\pi m\theta n)}{n\sin(\pi m\theta)} \xrightarrow{n \to \infty} 0.
\end{aligned}
$$

最後一步：分子 $|\sin(\cdot)| \le 1$，分母的 $\sin(\pi m\theta) \ne 0$ 是固定常數（$\theta$ 無理數），再除以 $n$ 就 $\to 0$。$\blacksquare$

所以用無理數當種子，數值演算法會越來越接近均勻。

#### 有理數種子 ⇒ 不會均勻 [▶ 41:39](https://youtu.be/Z01lemAdDlE?t=2499)

【口頭】有理數一定可以寫成 $\theta = \frac{p}{q}$。例如 $\theta = \frac{2}{3}$：取 $m = 3$，$e^{i2\pi\cdot 3\cdot k\cdot\frac{2}{3}} = e^{i4\pi k} = 1$，所以 $c_3(n) = 1 \not\to 0$——分布變成**週期性**的，不會趨近均勻。
（⚠️ 逐字稿作「Theta 取 2 三分之二」，依後文「3 跟 2 三分之二消掉 它就是 2 倍」推斷是 $\theta = \frac{2}{3}$。）

【口頭】[▶ 42:09](https://youtu.be/Z01lemAdDlE?t=2529) 越像有理數越不好。有人把種子取成 $\pi$（系統提供的 $\pi$）。但電腦沒辦法產生真正的無理數：16 位元、32 位元的數都是有理數，只是**分母比較大**，不容易消掉，要到 $m$ 很大時才出現週期性。種子的選擇會影響結果，不同的亂數函數取種子的概念不一樣。

【口頭】[▶ 43:10](https://youtu.be/Z01lemAdDlE?t=2590) 這是 Section 26 最重要的結尾應用：傅立葉轉換和傅立葉級數在通訊上很有用，它們和機率的關係現在已經非常清楚。

---

## 4. 傅立葉轉換的三個問題（`26-64`–`26-66`）

[▶ 43:42](https://youtu.be/Z01lemAdDlE?t=2622)

【口頭】學完特徵函數，回頭問幾個傅立葉轉換的問題。

#### 問題 1：（逆）傅立葉轉換一定連續嗎？（`26-64`）

**不一定**。看 $\frac{\sin x}{x}$ 的（逆）傅立葉轉換：

$$
\int_{-\infty}^{\infty}\frac{\sin x}{x}e^{itx}\,dx =
\begin{cases}
0, & |t| > 1, \\
\frac{\pi}{2}, & |t| = 1, \\
\pi, & |t| < 1,
\end{cases}
$$

是方波，在 $|t| = 1$ 不連續。

【口頭】[▶ 44:13](https://youtu.be/Z01lemAdDlE?t=2653) 嚴格的數學上，sinc **沒有**傅立葉轉換：傅立葉轉換要求 $\int|f| < \infty$，而 $\left|\frac{\sin x}{x}\right|$ 像 $\frac{1}{|x|}$ 衰減，積分發散。工程上常常強迫它有轉換（得到方波），所以和「特徵函數一定一致連續」衝突。[▶ 44:45](https://youtu.be/Z01lemAdDlE?t=2685) 老師在數位通訊課把這叫 **extended Fourier transform**；比較不嚴謹的書不特別強調，所以看別的書會覺得有衝突——衝突的來源是假設不同。

**若 $\int_{-\infty}^{\infty}|f(x)|dx < \infty$，則（逆）傅立葉轉換一致連續**：

$$
\begin{aligned}
\left|\int e^{i(t+h)x}f(x)\,dx - \int e^{itx}f(x)\,dx\right|
&= \left|\int\left(e^{ihx} - 1\right)e^{itx}f(x)\,dx\right|
\le \int\left|e^{ihx} - 1\right|\cdot\left|e^{itx}\right|\cdot|f(x)|\,dx \\
&= \left(\int|f(x)|\,dx\right)\int\left|e^{ihx} - 1\right|dF(x),
\qquad dF(x) = \frac{|f(x)|\,dx}{\int|f(y)|\,dy}.
\end{aligned}
$$

右邊和 $t$ 無關；$F$ 是一個機率分布，由第 09 集的證明（控制收斂定理），$h \to 0$ 時 $\int|e^{ihx} - 1|dF(x) \to 0$。

#### 問題 2：傅立葉轉換有 Taylor 展開嗎？（`26-65`）[▶ 45:15](https://youtu.be/Z01lemAdDlE?t=2715)

由本章（第 09 集 `26-10`–`26-11`）：若

1. $\lim_{n \to \infty}\frac{|t|^n}{n!}\int|x|^n|f(x)|dx = 0$，或
2. $\int e^{|t||x|}|f(x)|dx < \infty$，

則傅立葉轉換在 $t = 0$ 有 Taylor 展開。即使不等於無窮 Taylor 級數，只要 $\int|x|^n|f(x)|dx < \infty$，仍可寫成**到 $n$ 階的部分和加餘項**。

【口頭】實作頻譜通常用多項式；多項式內插有很多方法（數值分析會教），Taylor 展開的好處是**有餘項**，在證明上非常有用。

#### 問題 3：傅立葉轉換可微嗎？（`26-66`）[▶ 46:16](https://youtu.be/Z01lemAdDlE?t=2776)

若 $\int|x|^n|f(x)|dx < \infty$，則傅立葉轉換在 $t = 0$ 有 $k$ 階導數，$k \le n$。

【口頭】一個函數衰減得夠快，在另一個 domain 就可微、頻譜就平滑：兩端衰減速度要快過 $\frac{1}{|x|^{n+1}}$。
（以下**不是逐字稿內容**，是依 $\int|x|^n|f| < \infty$ 推論的細節：例如 $|f(x)| \le \frac{C}{|x|^{n+1+\delta}}$（某個 $\delta > 0$）在 $|x|$ 大時成立，則 $|x|^n|f(x)| \le \frac{C}{|x|^{1+\delta}}$ 可積；剛好 $\frac{1}{|x|^{n+1}}$ 是不夠的，因為 $\int^\infty\frac{dx}{x}$ 發散。）

---

## 5. 中央極限定理：Lindeberg-Lévy 定理（Theorem 27.1，`27-1`–`27-3`）

[▶ 46:47](https://youtu.be/Z01lemAdDlE?t=2807)

【口頭】中央極限定理是通訊上非常重要的**概念基礎**，但很少人知道它怎麼證出來——就像數值分析產生均勻分布，大家不知道它是用傅立葉級數證的。它也是用特徵函數（傅立葉轉換）證的。

- 有線、無線通訊中，收集背景雜訊畫出來都是高斯，我們用 CLT 解釋：「很多小現象加在一起就趨近高斯」。但這句話在什麼前提下才對？

**中央極限定理的陳述（`27-1`）**：很多**獨立**隨機變數的和，適當正規化後近似常態分布，**只要每一項有很高的機率是小的**（if each summand has high probability of being small）。

【口頭】[▶ 48:19](https://youtu.be/Z01lemAdDlE?t=2899)
- **獨立**很重要：非獨立的不一定趨近高斯（後面會講）。你撞你的、我撞我的小分子。
- normal 的 norm 就是「常見」。
- **每一項都小**：不能有小現象 dominate。一百萬個小現象裡最大的那個，份量也要趨近 $0$。後面會有反例。

【口頭】[▶ 49:21](https://youtu.be/Z01lemAdDlE?t=2961) 歷史：CLT 在 17XX 年就被發現了，最早是觀察 $0$ 與 $1$（丟銅板正面出現的次數），用高斯來估計正面的機率，當時只是小結果，沒人注意。後來 Laplace 和 Lyapunov（19XX 年）發現它很重要並推廣，又發現觀察到的雜訊都是高斯，才慢慢受到重視；現在被視為機率最重要的基本定理之一。（第 1:12:48 老師說最早做的是 de Moivre。）

【口頭】[▶ 50:21](https://youtu.be/Z01lemAdDlE?t=3021) CLT 和大數法則一樣**不是一個定理**：每個人找自己的條件（在什麼條件下會趨近高斯），所以有 Lindeberg 的版本、Lyapunov 的版本……

#### Theorem 27.1（Lindeberg-Lévy 定理，`27-1`）

$\{X_n\}$ 獨立、**同分布**，均值 $c$，變異數 $\sigma^2$ **有限且為正**。則

$$
\frac{S_n - nc}{\sigma\sqrt{n}} \Rightarrow N,\qquad S_n = X_1 + \cdots + X_n,
$$

$N$ 是標準常態。

【口頭】[▶ 51:23](https://youtu.be/Z01lemAdDlE?t=3083) 變異數要「positive」：不能是 $0$（變異數 $0$ 就不會趨近高斯）。所以一、二階動差都有限。

#### 證明（`27-2`–`27-3`）[▶ 52:23](https://youtu.be/Z01lemAdDlE?t=3143)

【口頭】19 世紀覺得這個定理很重要、證明很長；但有了第 26 章的基礎，證明只有兩頁。

1. **不失一般性**設 $E[X_n] = 0$、$\operatorname{Var}[X_n] = 1$（均值扣掉、除以 $\sigma$ 即可）。
2. **獨立 ⇒ 特徵函數相乘**[▶ 53:24](https://youtu.be/Z01lemAdDlE?t=3204)：
   $$
   E\left[e^{itS_n/\sqrt{n}}\right] = E\left[e^{it(X_1 + \cdots + X_n)/\sqrt{n}}\right] = \left(E\left[e^{itX/\sqrt{n}}\right]\right)^n = \varphi_X^n\left(\frac{t}{\sqrt{n}}\right).
   $$
   【口頭】獨立性就用在這裡。
3. **連續性定理 26.3**：只要證 $\lim_n\varphi_X^n\left(\frac{t}{\sqrt{n}}\right) = e^{-t^2/2}$（逐點），等價地取 $\log$：
   $$
   \lim_{n \to \infty}n\log\varphi_X\left(\frac{t}{\sqrt{n}}\right) = -\frac{t^2}{2}.
   $$
4. **動差有限 ⇒ 可微**（`27-3`，第 09 集 Lemma：$E|X|^k < \infty$ ⇒ $\varphi^{(k)}(0) = i^kE[X^k]$）[▶ 54:26](https://youtu.be/Z01lemAdDlE?t=3266)：一、二階動差有限 ⇒ $\varphi$ 一、二階可微，且
   $$
   \varphi_X(0) = 1,\qquad \varphi_X'(0) = iE[X] = 0,\qquad \varphi_X''(0) = i^2E[X^2] = -1.
   $$
   【口頭】三階可不可微不知道：$X$ 的三階動差可能是無限大、甚至不存在。**每個條件都用到了**。
5. **L'Hôpital 兩次**[▶ 55:26](https://youtu.be/Z01lemAdDlE?t=3326)：令 $s = \frac{1}{\sqrt{n}} \to 0$（$t$ 固定，因為是逐點收斂）。$s = 0$ 時分子 $\log\varphi_X(0) = \log 1 = 0$、分母 $0$，是 $\frac{0}{0}$：
   $$
   \begin{aligned}
   \lim_{n \to \infty}n\log\varphi_X\left(\frac{t}{\sqrt{n}}\right)
   &= \lim_{s \to 0}\frac{\log\varphi_X(ts)}{s^2}
   = \lim_{s \to 0}\frac{t\,\varphi_X'(ts)/\varphi_X(ts)}{2s} \\
   &= \lim_{s \to 0}\frac{t^2}{2}\cdot\frac{\varphi_X(ts)\varphi_X''(ts) - \left[\varphi_X'(ts)\right]^2}{\varphi_X^2(ts)}
   = \frac{t^2}{2}\cdot\frac{1\cdot(-1) - 0^2}{1^2} = -\frac{t^2}{2}.
   \end{aligned}
   $$
   第一次 L'Hôpital 後還是 $\frac{0}{0}$（因為 $\varphi_X'(0) = 0$，一階動差是 $0$），所以要用第二次——這就是為什麼需要**二階可微**、需要**二階動差有限**。$\blacksquare$

（以下**不是逐字稿內容**，是補一個細節：第二次 L'Hôpital 需要 $\varphi_X''$ 在 $0$ 附近存在；由第 09 集 Lemma，$E[X^2] < \infty$ 時 $\varphi_X''(t) = -E\left[X^2e^{itX}\right]$ 對所有 $t$ 存在而且連續，所以最後一步代 $s = 0$ 是合法的。）

【口頭】[▶ 57:57](https://youtu.be/Z01lemAdDlE?t=3477) **為什麼除以 $\sqrt{n}$**：$\frac{X_1 + \cdots + X_n}{\sigma\sqrt{n}}$ 相當於每個 $X_k$ 除以 $\sigma\sqrt{n}$，個別變異數是 $\frac{1}{n}$——**個別能量消失**（being small）；但總和的變異數是 $1$——**總能量不消失**。一個封閉系統，總能量維持常數、越切越細，一定會出現 $\sqrt{n}$，這就是高斯的來源。

---

## 6. 不同分布時的證明想法（`27-4`–`27-7`）

[▶ 59:31](https://youtu.be/Z01lemAdDlE?t=3571)

【口頭】CLT 一定要同分布嗎？不需要——**重要的是獨立**，同分布不重要；前提還是總能量固定、個別能量越來越小。但放寬之後，證明就不能用 L'Hôpital，要用不同的技巧（`27-4`）。研討會只有 12 到 15 分鐘，不會報證明細節，但要能講出 **idea behind the proof**。

#### 關鍵 Lemma（`27-5`，就是開場的三顆星）[▶ 1:01:02](https://youtu.be/Z01lemAdDlE?t=3662)

若 $X$ 有 $n$ 階動差，則

$$
\left|\varphi(t) - \sum_{k=0}^{n}\frac{(it)^k}{k!}E\left[X^k\right]\right|
\le E\left[\min\left\{\frac{|tX|^{n+1}}{(n+1)!},\ \frac{2|tX|^n}{n!}\right\}\right]
\le \min\left\{\frac{|t|^{n+1}E\left[|X|^{n+1}\right]}{(n+1)!},\ \frac{2|t|^nE\left[|X|^n\right]}{n!}\right\}.
$$

（第一個不等號在 $E[|X|^{n+1}] = \infty$ 時仍成立。）

【口頭】一般 Taylor 展開是用 $n+1$ 階來 bound $n$ 階展開；但 $e^{itx}$ 有好性質可以**降階**，所以兩個都對，取 min。為什麼要這樣？例如只知道到 4 階動差、5 階不知道：傳統方式只能展到 3 階（要用 4 階去 bound）；用 $e^{itx}$ 的降階，**可以展到 4 階**。[▶ 1:03:05](https://youtu.be/Z01lemAdDlE?t=3785) 把 min 放到期望值**外面**（第二個不等號）就需要 $n+1$ 階存在，條件比較嚴格。

#### 想法示範：假設 $E|X|^3 < \infty$（`27-5`）[▶ 1:03:35](https://youtu.be/Z01lemAdDlE?t=3815)

$E[X] = 0$、$E[X^2] = 1$，展到二階，用三階動差 bound：

$$
\left|\varphi_X\left(\frac{t}{\sqrt{n}}\right) - \left(1 - \frac{t^2}{2n}\right)\right|
\le E\left[\min\left\{\frac{|t|^3|X|^3}{6n^{3/2}},\ \frac{t^2X^2}{n}\right\}\right]
\le \frac{|t|^3E\left[|X|^3\right]}{6n^{3/2}}.
$$

【口頭】[▶ 1:04:06](https://youtu.be/Z01lemAdDlE?t=3846) $E|X|^3$ 是某個有限的數（例如 $320$），$t$ 固定，分母有 $n^{3/2}$，所以人口越來越多時就趨近 $0$：$\varphi_X\left(\frac{t}{\sqrt{n}}\right)$ 和「Taylor 展開到第二項」$1 - \frac{t^2}{2n}$ 越來越接近。高斯的特殊之處就是 **Taylor 展開的第二項**。
（⚠️ 逐字稿作「分母有個n的三分之二次方」，依講義是 $n^{3/2}$。）

【口頭】[▶ 1:04:36](https://youtu.be/Z01lemAdDlE?t=3876) 第 28 章會講：CLT 不限於高斯，極限可以是 Poisson、高斯、或兩者的組合（無窮可分分布）；高斯最常見，所以拿它當例子。

#### Lemma 1（`27-6`）：模不超過 1 的複數乘積 [▶ 1:05:37](https://youtu.be/Z01lemAdDlE?t=3937)

$z_1, \dots, z_m$、$w_1, \dots, w_m$ 是模（modulus）不超過 $1$ 的複數（在複數平面的單位圓內），則

$$
\left|z_1 z_2\cdots z_m - w_1 w_2\cdots w_m\right| \le \sum_{k=1}^{m}\left|z_k - w_k\right|.
$$

**證明**：加一項減一項，

$$
z_1\cdots z_m - w_1\cdots w_m = (z_1 - w_1)(z_2\cdots z_m) + w_1\left(z_2\cdots z_m - w_2\cdots w_m\right),
$$

取絕對值、三角不等式，再用 $|z_2\cdots z_m| \le 1$、$|w_1| \le 1$：

$$
\left|z_1\cdots z_m - w_1\cdots w_m\right| \le |z_1 - w_1| + \left|z_2\cdots z_m - w_2\cdots w_m\right|,
$$

再用歸納法一個一個拉出來。$\blacksquare$

【口頭】[▶ 1:07:42](https://youtu.be/Z01lemAdDlE?t=4062) 這是很鬆的 upper bound，但很有用：獨立但不同分布時，特徵函數是**各自不同的**乘積，用它把「乘積的差」轉成「個別差的和」。特徵函數本來就在單位圓內，正好可以用。

【口頭】[▶ 1:08:13](https://youtu.be/Z01lemAdDlE?t=4093) 順便：CLT 是用特徵函數證的，表示**頻譜也會高斯化**——一堆頻譜一直相乘（隨機變數一直相加），也會出現同樣的現象。

#### 套用（`27-7`）[▶ 1:08:44](https://youtu.be/Z01lemAdDlE?t=4124)

取 $z_k = \varphi_X\left(\frac{t}{\sqrt{n}}\right)$、$w_k = 1 - \frac{t^2}{2n}$。要用 Lemma 1 需要 $\left|1 - \frac{t^2}{2n}\right| \le 1$，也就是 $n \ge \frac{t^2}{4}$。

【口頭】[▶ 1:09:45](https://youtu.be/Z01lemAdDlE?t=4185) $1 - \frac{t^2}{2n}$ 不一定在單位圓內：$t = 326$、$n = 1$ 時它好大。但 $t$ 固定，$n$ 是 $320$ 萬、$3200$ 萬的時候，它就進到單位圓內了。所以只看夠大的 $n$：

$$
\left|\varphi_X^n\left(\frac{t}{\sqrt{n}}\right) - \left(1 - \frac{t^2}{2n}\right)^n\right|
\le n\left|\varphi_X\left(\frac{t}{\sqrt{n}}\right) - \left(1 - \frac{t^2}{2n}\right)\right|
\le n\cdot\frac{|t|^3E\left[|X|^3\right]}{6n^{3/2}} = \frac{|t|^3E\left[|X|^3\right]}{6\sqrt{n}} \xrightarrow{n \to \infty} 0,
$$

而 $\left(1 - \frac{t^2}{2n}\right)^n \to e^{-t^2/2}$。所以 $\varphi_X^n\left(\frac{t}{\sqrt{n}}\right) \to e^{-t^2/2}$。

【口頭】前面用 L'Hôpital；以後不能用 L'Hôpital 時，就用這種「分別討論」的方式。

---

## 7. 應用：估計指數分布的參數（Example 27.2，`27-8`–`27-10`）

[▶ 1:11:17](https://youtu.be/Z01lemAdDlE?t=4277)

**Example 27.2（`27-8`）**：$X_1, \dots, X_n$ 獨立、指數分布，參數 $\alpha$ 未知，要估計 $\alpha$。

- 大數法則：$\bar{X}_n = \frac{1}{n}(X_1 + \cdots + X_n) \to \frac{1}{\alpha}$（均值）w.p. 1。
- 指數分布變異數是 $\frac{1}{\alpha^2}$，由 Lindeberg-Lévy 定理：
  $$
  \frac{X_1 + \cdots + X_n - n/\alpha}{\sqrt{n}/\alpha} = \alpha\sqrt{n}\left(\bar{X}_n - \frac{1}{\alpha}\right) \Rightarrow N,
  \qquad\text{即}\quad
  \lim_{n \to \infty}\Pr\left[\alpha\sqrt{n}\left(\bar{X}_n - \frac{1}{\alpha}\right) \le x\right] = \Phi(x).
  $$
- 粗略地說：$\bar{X}_n$ 近似高斯，均值 $\frac{1}{\alpha}$、變異數 $\frac{1}{\alpha^2n}$。

【口頭】[▶ 1:11:47](https://youtu.be/Z01lemAdDlE?t=4307) $\alpha$ 很小時 $\frac{1}{\alpha^2}$ 很大，估計的變異很大，$n$ 要非常大才準。所以有時要倒過來**直接估 $\alpha$**：取 $\frac{1}{\bar{X}_n}$。它也近似高斯嗎？
【口頭】[▶ 1:12:18](https://youtu.be/Z01lemAdDlE?t=4338) 17XX 年 de Moivre 就用這種方式估計丟銅板正面出現的次數，當時以為是小結果被淹沒了，後來 Laplace、Lyapunov 才把它拉出來。

#### Theorem 25.6（Skorohod 定理，`27-9`）[▶ 1:13:19](https://youtu.be/Z01lemAdDlE?t=4399)

設 $\mu_n$、$\mu$ 是 $(\mathbb{R}, \mathcal{B})$ 上的機率測度，$\mu_n \Rightarrow \mu$。則存在隨機變數 $Y_n$、$Y$ 使得：

1. 它們都定義在**同一個**機率空間 $(\Omega, \mathcal{F}, P)$ 上；
2. $\Pr[Y_n \le y] = \mu_n(-\infty, y]$，$\forall y$；
3. $\Pr[Y \le y] = \mu(-\infty, y]$，$\forall y$；
4. $\lim_{n \to \infty}Y_n(\omega) = Y(\omega)$，**對每一個** $\omega \in \Omega$。

【口頭】老師把它和第 05 集講過的 **Theorem 14.1**（`4.pdf` `20-33`：非遞減、右連續、兩端極限為 $0$ 與 $1$ 的函數，一定是某個隨機變數的 cdf）連在一起。（⚠️ 逐字稿缺字：逐字稿作「定理是 4.1」，依講義是 Theorem 14.1。）

【口頭】[▶ 1:13:49](https://youtu.be/Z01lemAdDlE?t=4429) 這是個里程碑：隨機變數一定要定義在機率空間上，但 Skorohod 定理說只要給 cdf（機率測度 $\mu_n$、$\mu$，量區間的尺）就夠了，**一定找得到**一個共同的機率空間和函數 $Y_n(\omega)$、$Y(\omega)$，分布跟你給的完全一樣。
【口頭】[▶ 1:15:20](https://youtu.be/Z01lemAdDlE?t=4520) 好處：$Y_n(\omega)$ 是**確定的函數**，一點機率都沒有。固定 $\omega$（銅板正反面、骰子點數、動物名稱……），$Y_n(\omega)$ 就是一串實數，極限很好處理，用大一微積分就可以。很多機率書的證明都用這招；以前很多定理我們刻意忽略機率空間，其實用它反而好證。

#### 用 Skorohod 定理證 $\frac{1}{\bar{X}_n}$ 近似高斯（`27-9`–`27-10`）[▶ 1:17:24](https://youtu.be/Z01lemAdDlE?t=4644)

由 Skorohod 定理，存在 $\bar{Y}_n, Y: \Omega \to \mathbb{R}$，分布分別和 $\bar{X}_n$、$N$ 相同，且

$$
\lim_{n \to \infty}\alpha\sqrt{n}\left(\bar{Y}_n(\omega) - \frac{1}{\alpha}\right) = Y(\omega),\qquad \forall\,\omega \in \Omega.
$$

又 $P\left(\left\{\omega : \lim_n\bar{Y}_n(\omega) = \frac{1}{\alpha}\right\}\right) = 1$。對這些 $\omega$，純粹是確定的函數運算[▶ 1:19:58](https://youtu.be/Z01lemAdDlE?t=4798)：

$$
\frac{\sqrt{n}}{\alpha}\left(\frac{1}{\bar{Y}_n(\omega)} - \alpha\right)
= \frac{-\alpha\sqrt{n}\left(\bar{Y}_n(\omega) - \alpha^{-1}\right)}{\alpha\bar{Y}_n(\omega)}
\xrightarrow{n \to \infty} \frac{-Y(\omega)}{\alpha\cdot(1/\alpha)} = -Y(\omega),
$$

而 $-Y$ 也是標準常態。所以（`27-10`）

$$
\frac{\sqrt{n}}{\alpha}\left(\frac{1}{\bar{X}_n} - \alpha\right) \Rightarrow N,
$$

即 $\frac{1}{\bar{X}_n}$ 近似高斯，均值 $\alpha$、變異數 $\frac{\alpha^2}{n}$。$\blacksquare$

（以下**不是逐字稿內容**，是補一個細節：上面的收斂在機率 $1$ 的集合上成立；a.s. 收斂蘊含 convergence in distribution，而左邊和 $\frac{\sqrt{n}}{\alpha}\left(\frac{1}{\bar{X}_n} - \alpha\right)$ 同分布，所以後者 $\Rightarrow N$。）

【口頭】[▶ 1:21:01](https://youtu.be/Z01lemAdDlE?t=4861) 沒幾行就證完了，而且數學上很完整。直接用機率的方法證當然也對，但說明會非常複雜。

---

## 8. Lindeberg 定理（Theorem 27.2，`27-11`–`27-17`）

### 8.1 三角陣列與 Lindeberg 條件（`27-11`）

[▶ 1:21:31](https://youtu.be/Z01lemAdDlE?t=4891)

【口頭】Lindeberg 條件是本章最重要的里程碑之一。

#### Definition（三角陣列，triangular array）

$$
\begin{matrix}
X_{1,1} & \cdots & X_{1,r_1} \\
X_{2,1} & X_{2,2} & \cdots & X_{2,r_2} \\
X_{3,1} & X_{3,2} & X_{3,3} & \cdots & X_{3,r_3} \\
\vdots
\end{matrix}
$$

每一列 $X_{n,1}, \dots, X_{n,r_n}$ 定義在同一個機率空間上，但不同列的機率空間可以不同（**不在乎跨列的相依**）。

- 一般的序列是特例：$r_n = n$、$X_{n,k} = X_k$。
- 【口頭】[▶ 1:22:01](https://youtu.be/Z01lemAdDlE?t=4921) 為什麼叫三角：$r_n$ 通常趨近無限大（底座很大），上面的 $r_1, r_2, r_3$ 有限；其實沒有要求 $r_2 < r_3$，只是概念上是三角形。一列一列可以看成工程上的時間。
- 【口頭】[▶ 1:23:03](https://youtu.be/Z01lemAdDlE?t=4983) 需不需要定義在同一個機率空間其實不那麼重要：考慮的是 convergence in distribution，不需要知道 $X_{2,2}$ 和 $X_{2,3}$ 的聯合分布。
- 【口頭】[▶ 1:24:04](https://youtu.be/Z01lemAdDlE?t=5044) 擴展成陣列有好處：工程上可能要看二維、三維的世界（space dimension 和 time dimension）。第六代、低軌道衛星通訊的調變是高維度的，衛星排在不同高度、互相協助。

#### Lindeberg 條件（`27-11`）[▶ 1:24:34](https://youtu.be/Z01lemAdDlE?t=5074)

對一列列獨立、**零均值**的 $X_{n,1}, \dots, X_{n,r_n}$，$s_n^2 = \sum_{k=1}^{r_n}E\left[X_{n,k}^2\right]$：

$$
\lim_{n \to \infty}\sum_{k=1}^{r_n}\frac{1}{s_n^2}\int_{[|x| \ge \varepsilon s_n]}x^2\,dF_{X_{n,k}}(x)
= \lim_{n \to \infty}\frac{1}{s_n^2}\sum_{k=1}^{r_n}E\left[X_{n,k}^2\,I_{[|X_{n,k}| \ge \varepsilon s_n]}\right] = 0.
$$

【口頭】
- **長得像 uniform integrability**：判斷可積時我們不直接寫 $E|X| < \infty$，而是寫 $\lim_{\alpha \to \infty}\int_{|x| \ge \alpha}|x|\,dF = 0$。這裡也是只看**邊邊角角**（$|x| \ge \varepsilon s_n$）的二次積分。$\varepsilon$ 是固定常數，$s_n$ 是總和變異數的開根號（假設零均值），個數越來越多時 $s_n$ 越來越大。
- 除以 $s_n^2$ 是**能量正規化**：讓總能量是 $1$（封閉系統、總能量固定、切割越來越細）。
- [▶ 1:26:37](https://youtu.be/Z01lemAdDlE?t=5197) uniform integrability 取的是 $\sup_k$，這裡取的是 $\sum_k$。對非負數 $\max_k a_k \le \sum_k a_k$，所以用 sum 比用 sup **更強**。
- [▶ 1:28:10](https://youtu.be/Z01lemAdDlE?t=5290) 這是一個很 **artificial**（人工、刻意）的條件，但它的重要性在於：在適當前提下它是 CLT 成立的 **if and only if** 條件。

### 8.2 定理與 i.i.d. 是特例（`27-12`）

#### Theorem 27.2（Lindeberg 定理）

對一列列獨立、零均值的 $X_{n,1}, \dots, X_{n,r_n}$，若 Lindeberg 條件對**所有** $\varepsilon > 0$ 成立，則

$$
\frac{S_n}{s_n} \Rightarrow N,\qquad S_n = X_{n,1} + \cdots + X_{n,r_n}.
$$

【口頭】只要**獨立**，再加 Lindeberg 條件，就趨近高斯。後面會給逆定理，那就是「我們已經找到最接近完美的條件」。

#### Theorem 27.1 是特例 [▶ 1:29:11](https://youtu.be/Z01lemAdDlE?t=5351)

取 $r_n = n$、$X_{n,k} = X_k$，變異數 $\sigma^2 = E[X_1^2]$ 有限、同分布。則 $s_n^2 = n\sigma^2$，

$$
\lim_{n \to \infty}\frac{1}{n\sigma^2}\sum_{k=1}^{n}E\left[X_k^2\,I_{[|X_k| \ge \varepsilon\sigma\sqrt{n}]}\right]
= \lim_{n \to \infty}\frac{1}{\sigma^2}E\left[X_1^2\,I_{[|X_1| \ge \varepsilon\sigma\sqrt{n}]}\right] = 0.
$$

（同分布所以 $n$ 項相同，$n$ 和 $\frac{1}{n}$ 消掉；$E[X_1^2] < \infty$，截斷點 $\varepsilon\sigma\sqrt{n} \to \infty$，尾巴的積分 $\to 0$。）

【口頭】i.i.d. 一定符合 Lindeberg 條件；不是 i.i.d. 不一定符合。所以 Lindeberg 定理涵蓋的範圍更廣。

### 8.3 證明（`27-13`–`27-17`）

[▶ 1:31:12](https://youtu.be/Z01lemAdDlE?t=5472)

【口頭】人生有機會看一次這種證明也不錯，可以訓練思考。

**Step 0：正規化**。不失一般性設 $s_n = 1$（把每個 $X_{n,k}$ 換成 $\frac{X_{n,k}}{s_n}$）。Lindeberg 條件變成

$$
\lim_{n \to \infty}\sum_{k=1}^{r_n}\int_{[|x| \ge \varepsilon]}x^2\,dF_{X_{n,k}}(x) = 0.
$$

【口頭】記得這是正規化過的：總能量是 $1$，$n$ 增加時個別能量越來越小。

**Step 1：每一項和它的二階 Taylor 展開很接近**（`27-13`）[▶ 1:32:14](https://youtu.be/Z01lemAdDlE?t=5534)。$E[X_{n,k}] = 0$，由 Lemma（`27-5`）取 $n = 2$：

$$
\left|\varphi_{X_{n,k}}(t) - \left(1 - \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right)\right| \le E\left[\min\left\{|tX_{n,k}|^3,\ |tX_{n,k}|^2\right\}\right] < \infty.
$$

【口頭】[▶ 1:32:44](https://youtu.be/Z01lemAdDlE?t=5564) 有一、二階，本來可以用三階去 bound，但不知道三階是不是有限，所以用 $e^{itx}$ 的降階取 min。係數 $\frac{1}{(n+1)!}$、$\frac{2}{n!}$ 在 $n \ge 2$ 時都 $\le 1$，為了方便直接拿掉。二階有限，所以取 min 後一定有限。

**Step 2：切成 $|x| < \varepsilon$ 和 $|x| \ge \varepsilon$**（`27-14`）[▶ 1:34:17](https://youtu.be/Z01lemAdDlE?t=5657)：

$$
\begin{aligned}
E\left[\min\left\{|tX_{n,k}|^3, |tX_{n,k}|^2\right\}\right]
&= \int_{[|x| < \varepsilon]}\min\left\{|tx|^3, |tx|^2\right\}dF_{X_{n,k}}(x) + \int_{[|x| \ge \varepsilon]}\min\left\{|tx|^3, |tx|^2\right\}dF_{X_{n,k}}(x) \\
&\le \int_{[|x| < \varepsilon]}|tx|^3\,dF_{X_{n,k}}(x) + \int_{[|x| \ge \varepsilon]}|tx|^2\,dF_{X_{n,k}}(x) \\
&\le |t\varepsilon|\int_{[|x| < \varepsilon]}|tx|^2\,dF_{X_{n,k}}(x) + \int_{[|x| \ge \varepsilon]}|tx|^2\,dF_{X_{n,k}}(x) \\
&\le \varepsilon|t|^3E\left[X_{n,k}^2\right] + t^2\int_{[|x| \ge \varepsilon]}x^2\,dF_{X_{n,k}}(x).
\end{aligned}
$$

- 小的那塊用三次方（$|x| < \varepsilon$ 時 $|tx|^3 \le |t\varepsilon|\cdot|tx|^2$），抽出一個 $\varepsilon$，剩二階動差（有限）。
- 大的那塊用二次方——**這就是 Lindeberg 條件的樣子**。

【口頭】[▶ 1:34:49](https://youtu.be/Z01lemAdDlE?t=5689) 這就是 Lindeberg 怎麼想到這個「很做作」的條件：比較小的不用處理（$\varepsilon$ 可以任意小），比較大的那塊他不知道怎麼辦，**所以就假設它很小**——這就是 Lindeberg 條件。和 uniform integrability 也是這樣想出來的。

對 $k$ 加總，用 $\sum_k E[X_{n,k}^2] = s_n^2 = 1$：

$$
\sum_{k=1}^{r_n}\left|\varphi_{X_{n,k}}(t) - 1 + \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right|
\le \varepsilon|t|^3 + t^2\sum_{k=1}^{r_n}\int_{[|x| \ge \varepsilon]}x^2\,dF_{X_{n,k}}(x).
$$

**Step 3**（`27-15`）[▶ 1:36:52](https://youtu.be/Z01lemAdDlE?t=5812)：$n \to \infty$，第二項 $\to 0$（Lindeberg）；再讓 $\varepsilon$ 任意小：

$$
\lim_{n \to \infty}\sum_{k=1}^{r_n}\left|\varphi_{X_{n,k}}(t) - 1 + \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right| = 0.
$$

**Step 4：乘積**（`27-15`）[▶ 1:37:53](https://youtu.be/Z01lemAdDlE?t=5873)。獨立 ⇒ $\varphi_{S_n} = \prod_k\varphi_{X_{n,k}}$。用 Lemma 1：

$$
\left|\prod_{k=1}^{r_n}\varphi_{X_{n,k}}(t) - \prod_{k=1}^{r_n}\left(1 - \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right)\right|
\le \sum_{k=1}^{r_n}\left|\varphi_{X_{n,k}}(t) - 1 + \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right| \xrightarrow{n \to \infty} 0.
$$

【口頭】[▶ 1:38:56](https://youtu.be/Z01lemAdDlE?t=5936) **Is this correct?** Lemma 1 要求每個複數的模 $\le 1$。特徵函數沒問題；但 $1 - \frac{1}{2}t^2E[X_{n,k}^2]$ 可能是 $-32$、$-48$，在單位圓外面。證明很容易在這種小地方出錯——這是嚴謹性的問題。先假設它對，證明最後再補（見 Step 7）。

**Step 5：剩下要證**

$$
\lim_{n \to \infty}\prod_{k=1}^{r_n}\left(1 - \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right) = e^{-t^2/2}.
$$

【口頭】[▶ 1:40:30](https://youtu.be/Z01lemAdDlE?t=6030) 每個小現象長得都可以不一樣（丟骰子、丟銅板、水流……），都用 Taylor 展開到二次相乘來逼近。一次項因為零均值不見了；二次項因為**總能量是 $1$**，相乘就趨近 $e^{-t^2/2}$。為什麼高斯這麼常見？就是這個理由：密閉空間、切割小現象、總能量是 $1$。

**Step 6**（`27-16`）[▶ 1:41:32](https://youtu.be/Z01lemAdDlE?t=6092)：因為 $\sum_kE[X_{n,k}^2] = 1$，把 $e^{-t^2/2}$ 拆成乘積 $e^{-t^2/2} = \prod_k e^{-t^2E[X_{n,k}^2]/2}$（底數相乘 = 指數相加）。再用一次 Lemma 1（$e^{-t^2E[X_{n,k}^2]/2}$ 是 $(0, 1]$ 的實數）：

$$
\left|e^{-t^2/2} - \prod_{k=1}^{r_n}\left(1 - \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right)\right|
\le \sum_{k=1}^{r_n}\left|e^{-t^2E[X_{n,k}^2]/2} - \left(1 - \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right)\right|.
$$

[▶ 1:43:04](https://youtu.be/Z01lemAdDlE?t=6184) 對任何複數 $z$：

$$
\left|e^z - 1 - z\right| \le |z|^2\sum_{k=2}^{\infty}\frac{|z|^{k-2}}{k!} \le |z|^2\sum_{k=2}^{\infty}\frac{|z|^{k-2}}{(k-2)!} = |z|^2e^{|z|}.
$$

取 $z = -\frac{1}{2}t^2E[X_{n,k}^2]$：

$$
\begin{aligned}
\sum_{k=1}^{r_n}\left|e^{-t^2E[X_{n,k}^2]/2} - 1 + \frac{1}{2}t^2E\left[X_{n,k}^2\right]\right|
&\le \sum_{k=1}^{r_n}\frac{1}{4}t^4E^2\left[X_{n,k}^2\right]e^{t^2E[X_{n,k}^2]/2} \\
&\le \frac{1}{4}t^4e^{t^2/2}\sum_{k=1}^{r_n}E^2\left[X_{n,k}^2\right] \qquad\left(E\left[X_{n,k}^2\right] \le s_n^2 = 1\right) \\
&\le \frac{1}{4}t^4e^{t^2/2}\left(\max_{1 \le k \le r_n}E\left[X_{n,k}^2\right]\right)\sum_{k=1}^{r_n}E\left[X_{n,k}^2\right]
= \frac{1}{4}t^4e^{t^2/2}\max_{1 \le k \le r_n}E\left[X_{n,k}^2\right].
\end{aligned}
$$

【口頭】[▶ 1:43:34](https://youtu.be/Z01lemAdDlE?t=6214) 把 $k!$ 換成 $(k-2)!$ 是 **technical proof**：別人可以用不同的 upper bound 做到同樣的事，研討會時間不夠就不用講。真正的 key step 是 **Taylor 展開**，別人無法用別的方式取代。
【口頭】[▶ 1:45:38](https://youtu.be/Z01lemAdDlE?t=6338) 另一個 key step：$\sum_k E^2[X_{n,k}^2]$（平方的和）不一定是 $1$，所以**留一個、另一個取最大值**。用哪種 technical bound 都可以，但最後一定避不開這一步：要求**沒有人 dominate 總能量**（最大的那份要 $\to 0$）。這也是逆定理需要的前提。

**Step 7：最大值 $\to 0$**（`27-17`）[▶ 1:47:42](https://youtu.be/Z01lemAdDlE?t=6462)：

$$
E\left[X_{n,k}^2\right] \le \varepsilon^2 + \int_{[|x| \ge \varepsilon]}x^2\,dF_{X_{n,k}}(x)
\quad\Longrightarrow\quad
\max_{1 \le k \le r_n}E\left[X_{n,k}^2\right] \le \varepsilon^2 + \sum_{k=1}^{r_n}\int_{[|x| \ge \varepsilon]}x^2\,dF_{X_{n,k}}(x).
$$

（小的那塊 $\int_{|x| < \varepsilon}x^2dF \le \varepsilon^2$；大的那塊的 max 不超過全部的和。）$n \to \infty$ 時第二項 $\to 0$（Lindeberg），$\varepsilon$ 任意小，所以 $\max_k E[X_{n,k}^2] \to 0$。證完。$\blacksquare$

**補 Step 4 的漏洞**（`27-17`）[▶ 1:50:45](https://youtu.be/Z01lemAdDlE?t=6645)：$1 - \frac{1}{2}t^2E[X_{n,k}^2]$ 是實數，要在 $[-1, 1]$ 內。$\le 1$ 沒問題；$\ge -1$ 等價於

$$
t^2 \le \frac{4}{E\left[X_{n,k}^2\right]}.
$$

【口頭】[▶ 1:51:16](https://youtu.be/Z01lemAdDlE?t=6676) $t$ 一開始可以取很大（$328$、$2062$），但由 Step 7，$\max_k E[X_{n,k}^2] \to 0$，所以 $\frac{4}{E[X_{n,k}^2]} \uparrow \infty$，$n$ 夠大時一定成立。**為什麼它會成立？因為最大的那份能量趨近 $0$**——總能量 $1$ 分給 $1000$ 人、$1$ 萬人、$2$ 萬人，分到最多的那個人的份量也要趨近 $0$。

---

## 9. 逆定理與反例（`27-17`–`27-19`）

[▶ 1:48:42](https://youtu.be/Z01lemAdDlE?t=6522)

【口頭】[▶ 1:49:14](https://youtu.be/Z01lemAdDlE?t=6554) 目前只證了一個方向：Lindeberg 條件 ⇒ CLT。逆定理（converse）是：CLT ⇒ Lindeberg 條件，兩個合起來才是 if and only if。邏輯上，「若 P 則 Q」的逆定理是「若 Q 則 P」，等價於「若非 P 則非 Q」：Lindeberg 條件不成立，就不會趨近高斯。

#### Converse to Lindeberg theorem（`27-17`）

一列列獨立、零均值的 $X_{n,1}, \dots, X_{n,r_n}$。若 $\frac{S_n}{s_n} \Rightarrow N$，**而且**

$$
\max_{1 \le k \le r_n}\frac{E\left[X_{n,k}^2\right]}{s_n^2} \to 0,
$$

則 Lindeberg 條件成立。（講義只敘述，不證。）

【口頭】[▶ 1:52:16](https://youtu.be/Z01lemAdDlE?t=6736) 這個「provided that」不叫條件，叫**前提**：整個世界運行的前提就是，人口越來越多時，每個人分到的份量**在比例上**不能 dominate。[▶ 1:53:18](https://youtu.be/Z01lemAdDlE?t=6798) 如果少部分人的總能量在全世界佔很大比例，就表示世界不是 independent，經濟活動強烈地相互介入，所以沒有高斯分布。

#### 反例：沒有這個前提，逆定理不成立（`27-18`–`27-19`）[▶ 1:54:19](https://youtu.be/Z01lemAdDlE?t=6859)

要找：**CLT 成立，但 Lindeberg 條件不成立**。

- $X_{n,k} \sim N(0, 1)$，$1 \le k < r_n = n$；$X_{n,n} \sim N(0, n - 1)$。全部獨立。
- $s_n^2 = (n - 1) + (n - 1) = 2(n - 1)$：**最後一個人佔總能量的一半**。
- **CLT 成立**：高斯加高斯還是高斯，$\frac{S_n}{s_n}$ 一直是 $N(0, 1)$。
- **Lindeberg 條件不成立**[▶ 1:55:51](https://youtu.be/Z01lemAdDlE?t=6951)：和的每一項非負，只留第 $n$ 項當下界，代 $x = \sqrt{n - 1}\,y$：
  $$
  \begin{aligned}
  \sum_{k=1}^{n}\frac{1}{s_n^2}\int_{[|x| \ge \varepsilon s_n]}x^2\,dF_{X_{n,k}}(x)
  &\ge \frac{1}{s_n^2}\int_{[|x| \ge \varepsilon s_n]}x^2\,\frac{1}{\sqrt{2\pi(n - 1)}}e^{-x^2/(2(n-1))}\,dx \\
  &= \frac{1}{2(n - 1)}\int_{[|y| \ge \varepsilon\sqrt{2(n-1)}/\sqrt{n-1}]}(n - 1)y^2\,\frac{1}{\sqrt{2\pi}}e^{-y^2/2}\,dy
  = \frac{1}{2}\int_{[|y| \ge \varepsilon\sqrt{2}]}y^2\,\frac{1}{\sqrt{2\pi}}e^{-y^2/2}\,dy.
  \end{aligned}
  $$
  右邊**和 $n$ 無關**，是一個正的常數，不會 $\to 0$。所以 Lindeberg 條件不成立。
- 而且 $\max_k\frac{E[X_{n,k}^2]}{s_n^2} = \frac{n - 1}{2(n - 1)} = \frac{1}{2} \not\to 0$：前提不成立。

【口頭】[▶ 1:46:40](https://youtu.be/Z01lemAdDlE?t=6400) 比喻：財富固定，有一個人（Bill Gates）佔所有財富的一半，其他人分另一半——那就不是高斯，不叫 normal。M 型化不是 normal；自然界的選擇都是 normal，M 型是人為制度造成的。
【口頭】[▶ 1:57:23](https://youtu.be/Z01lemAdDlE?t=7043) 另一個比喻：1000 人的班級，成績分布應該是 normal，前提是大家寫考卷時 independent。如果有人事先拿到題目，他就 dominate，不會是高斯。成績分布很怪時，可能會發現有些答案寫得很像。

---

## 10. 有界 ⇒ Lindeberg 成立；Goncharov 定理（`27-20`–`27-22`）

[▶ 1:57:54](https://youtu.be/Z01lemAdDlE?t=7074)

#### Observation（`27-20`）

若 $X_{n,k}$ **一致有界**（對所有 $n, k$），而且 $s_n \to \infty$，則 Lindeberg 條件成立。

**證明**：設 $M$ 是界，$\Pr[|X_{n,k}| \le M] = 1$。對任何 $\varepsilon > 0$，$\varepsilon s_n$ 最後一定超過 $M$，那時 $\int_{[|x| \ge \varepsilon s_n]}x^2\,dF_{X_{n,k}}(x) = 0$ 對所有 $k$ 成立，所以 Lindeberg 條件的和最後是 $0$。$\blacksquare$

【口頭】[▶ 1:58:25](https://youtu.be/Z01lemAdDlE?t=7105) 處理有界隨機變數（例如丟銅板 $0$ 或 $1$）時，只要沒有 dominate，中央極限定理一定出來。$\varepsilon s_n$ 不管 $\varepsilon$ 取多小（$0.0001$），$s_n \to \infty$ 時總會超過 $M$，積分範圍就沒有機率了。

#### Example 27.3（`27-21`）[▶ 1:59:56](https://youtu.be/Z01lemAdDlE?t=7196)

$\Pr[Y_{n,k} = 1] = \frac{1}{k}$、$\Pr[Y_{n,k} = 0] = 1 - \frac{1}{k}$，$1 \le k \le n$，獨立。令 $X_{n,k} = Y_{n,k} - E[Y_{n,k}] = Y_{n,k} - \frac{1}{k}$。則

$$
E\left[X_{n,k}\right] = 0,\qquad
E\left[X_{n,k}^2\right] = \frac{1}{k}\left(1 - \frac{1}{k}\right) = \frac{k - 1}{k^2},\qquad
s_n^2 = \sum_{k=1}^{n}\frac{k - 1}{k^2} = \sum_{k=1}^{n}\frac{1}{k} - \sum_{k=1}^{n}\frac{1}{k^2} \xrightarrow{n \to \infty} \infty.
$$

（調和級數發散，$\sum\frac{1}{k^2}$ 收斂。）$|X_{n,k}| \le 1$，由 Observation，Lindeberg 條件成立，所以

$$
\frac{X_{n,1} + \cdots + X_{n,n}}{s_n} = \frac{Y_{n,1} + \cdots + Y_{n,n} - \sum_{k=1}^{n}\frac{1}{k}}{\sqrt{\sum_{k=1}^{n}\frac{1}{k} - \sum_{k=1}^{n}\frac{1}{k^2}}} \Rightarrow N.
$$

【口頭】[▶ 2:00:28](https://youtu.be/Z01lemAdDlE?t=7228) 這種機率以 $\frac{1}{k}$ 變化的分布，在 **coupon collector（集點問題）**會看到：例如 7-Eleven 有 36 張貼紙，收集任意 4 張就能換獎。通訊上的對應是**分散式儲存（distributed storage）**：丟 36 個碎片出去，收到任意 4 個就能還原資料。（集點問題的完整處理在第 11 集。）

#### Goncharov 定理（`27-22`）[▶ 2:02:04](https://youtu.be/Z01lemAdDlE?t=7324)

$$
\frac{Y_{n,1} + \cdots + Y_{n,n} - \log n}{\sqrt{\log n}} \Rightarrow N.
$$

【口頭】不喜歡寫 $\sum\frac{1}{k}$ 那一大串，後來發現它就是 $\log n$，分母就是 $\sqrt{\log n}$。coupon collector、分散式儲存都以 $\log n$ 的尺度在增長。

**Theorem 25.4**：若 $X_n \Rightarrow X$ 且 $X_n - Y_n \Rightarrow 0$，則 $Y_n \Rightarrow X$。

**證明**：已知 $\frac{\sum_k Y_{n,k} - \sum_{k}\frac{1}{k}}{\sqrt{\sum_k\frac{1}{k} - \sum_k\frac{1}{k^2}}} \Rightarrow N$。只要證兩個正規化的差 $\Rightarrow 0$：

$$
\frac{\sum_k Y_{n,k} - \sum_{k=1}^{n}\frac{1}{k}}{\sqrt{\sum_{k=1}^{n}\frac{1}{k} - \sum_{k=1}^{n}\frac{1}{k^2}}} - \frac{\sum_k Y_{n,k} - \log n}{\sqrt{\log n}} \Rightarrow 0,
$$

再套 Theorem 25.4。$\blacksquare$

【口頭】[▶ 2:02:34](https://youtu.be/Z01lemAdDlE?t=7354) 這兩項的分子、分母相除，$n$ 很大時是 $1$；兩個相減後 $Y$ 會消掉，只剩確定的東西，本來就趨近 $0$。

（以下**不是逐字稿內容**，是依 $\sum_{k=1}^{n}\frac{1}{k} - \log n \to \gamma$（有限常數）與 $\sum\frac{1}{k^2} < \infty$ 推論的細節。令 $H_n = \sum_{k=1}^{n}\frac{1}{k}$、$v_n = H_n - \sum_{k=1}^{n}\frac{1}{k^2}$、$T_n = \sum_kY_{n,k}$、$Z_n = \frac{T_n - H_n}{\sqrt{v_n}} \Rightarrow N$。則
$$
\frac{T_n - H_n}{\sqrt{v_n}} - \frac{T_n - \log n}{\sqrt{\log n}} = Z_n\left(1 - \sqrt{\frac{v_n}{\log n}}\right) - \frac{H_n - \log n}{\sqrt{\log n}}.
$$
因 $\frac{v_n}{\log n} \to 1$，第一項是「收斂到 $N$ 的 $Z_n$」乘上「趨近 $0$ 的常數」，所以 $\Rightarrow 0$；第二項是確定的數列，$\frac{H_n - \log n}{\sqrt{\log n}} \to \frac{\gamma}{\infty} = 0$。兩者合起來 $\Rightarrow 0$。）

---

## 11. 預告：Lyapunov 條件

[▶ 2:03:05](https://youtu.be/Z01lemAdDlE?t=7385)

【口頭】總結：Lindeberg 條件非常好，只是有點 artificial，公式很討厭，幾年後會忘記——記得它就是 **uniform integrability 的樣子**。它的重要性在於：在「**變異數一致地、漸近地可忽略**」（the variance uniformly asymptotically negligible，任何一個人的影響都可以被忽略）的前提下，它是 CLT 成立的**充分且必要條件**。

[▶ 2:04:07](https://youtu.be/Z01lemAdDlE?t=7447) 但它要算邊邊角角的積分再加總，**不好驗證**。工程上比較容易量的是動差（每個小現象的能量）。所以 **Lyapunov 在 1901 年**提出更好驗證的條件：把個別的 $2+\delta$ 階動差加起來、正規化後趨近 $0$。它比 Lindeberg 條件更強（Lyapunov ⇒ Lindeberg），但 often easier to verify。

[▶ 2:05:07](https://youtu.be/Z01lemAdDlE?t=7507) 注意是 $2+\delta$ 階，不是二階：$\delta$ 是 $1$ 就要知道每個小現象的三階動差，或四階……$\delta$ 不一定是整數，$0.1$ 也可以（量 $2.1$ 階動差），但一定要是正的。下一堂課介紹 Lyapunov 條件（第 11 集）。

（⚠️ 逐字稿此處說 Lyapunov 條件「是一個比 Lindeberg condition 更弱的條件」；依第 11 集 `27-24`「Lyapunov ⇒ Lindeberg」，作為假設它其實**更強**（更難成立、但更好驗證）。老師的「弱」可能是指它得到的結果範圍比較小。）

---

## 12. 一頁速查表

### 傅立葉級數與 Weyl 準則

| 名稱 | 內容 | 關鍵一步 |
|---|---|---|
| 傅立葉級數版唯一性（`26-55`） | 支撐 $\subset [0, 2\pi]$，$\Pr[a < X < b] = \lim_m\int_a^b\sigma_m$（$a, b$ 無點質量） | $\frac{\sin^2(ms/2)}{\sin^2(s/2)} = \sum_{\ell<m}\sum_{\lvert k\rvert\le\ell}e^{isk}$；$\frac{1}{2\pi m}\int$ 集中在 $s = 0$ |
| 傅立葉係數（`26-58`） | $c_m = \int_0^{2\pi}e^{imx}dF_X = \varphi_X(m)$ | $\sigma_m(t) = \frac{1}{2\pi m}\sum_{\ell}\sum_{\lvert k\rvert\le\ell}c_ke^{-itk}$ |
| 缺點（`26-59`） | $\Pr[X = 0] + \Pr[X = 2\pi]$ 相同就分不出來 | $\varphi_X(m) = 1 = e^{i2\pi m} = \varphi_Y(m)$ |
| Corollary（`26-60`） | $\frac{1}{2}\Pr[X = a] + \Pr[a < X < b] + \frac{1}{2}\Pr[X = b] = \lim_m\int_a^b\sigma_m$ | 核是偶函數，左右各 $\frac{1}{2}$ |
| 連續性定理版（`26-61`） | $c_m(n) \to c_m\ \forall m$ ⇒ $X_n \Rightarrow X$ | 支撐一致有界 ⇒ tight |
| Weyl 準則（`26-62`） | $\frac{1}{n}\sum_k e^{i2\pi m x_k} \to 0\ \forall m \ne 0$ ⇒ 小數部分趨近均勻 | 均勻分布的 $c_m = \mathbf{1}[m = 0]$ |
| 無理數種子（`26-63`） | $x_k = k\theta$，$\theta$ 無理 ⇒ 均勻 | $\left\lvert\frac{1}{n}\sum e^{i2\pi mk\theta}\right\rvert = \frac{\lvert\sin(\pi m\theta n)\rvert}{n\lvert\sin(\pi m\theta)\rvert} \to 0$；$\theta = \frac{p}{q}$ 時 $c_q(n) = 1$ |
| 傅立葉轉換連續（`26-64`） | $\int\lvert f\rvert < \infty$ ⇒ 一致連續；$\frac{\sin x}{x}$ 的轉換是方波，不連續 | $\le \int\lvert f\rvert\cdot\int\lvert e^{ihx} - 1\rvert dF$，和 $t$ 無關 |

### 中央極限定理

| 定理 | 敘述 | 關鍵一步 |
|---|---|---|
| Theorem 27.1（Lindeberg-Lévy） | i.i.d.，$0 < \sigma^2 < \infty$ ⇒ $\frac{S_n - nc}{\sigma\sqrt{n}} \Rightarrow N$ | $\varphi_X^n(t/\sqrt{n})$；$\lim_{s\to0}\frac{\log\varphi(ts)}{s^2}$ 用兩次 L'Hôpital，$\varphi'(0) = 0$、$\varphi''(0) = -1$ |
| Lemma（`27-5`） | $\left\lvert\varphi(t) - \sum_{k\le n}\frac{(it)^k}{k!}EX^k\right\rvert \le E\min\left\{\frac{\lvert tX\rvert^{n+1}}{(n+1)!}, \frac{2\lvert tX\rvert^n}{n!}\right\}$ | $e^{itx}$ 可降階：只要 $n$ 階動差 |
| Lemma 1（`27-6`） | $\lvert z_k\rvert, \lvert w_k\rvert \le 1$ ⇒ $\left\lvert\prod z_k - \prod w_k\right\rvert \le \sum\lvert z_k - w_k\rvert$ | 加一項減一項 + 歸納 |
| Example 27.2 | $\frac{\sqrt{n}}{\alpha}\left(\frac{1}{\bar{X}_n} - \alpha\right) \Rightarrow N$ | Skorohod：在共同機率空間逐點 $\frac{-\alpha\sqrt{n}(\bar{Y}_n - \alpha^{-1})}{\alpha\bar{Y}_n} \to -Y$ |
| Theorem 25.6（Skorohod） | $\mu_n \Rightarrow \mu$ ⇒ 存在同一空間上的 $Y_n \to Y$（每個 $\omega$），分布為 $\mu_n$、$\mu$ | （引用） |
| Lindeberg 條件（`27-11`） | $\frac{1}{s_n^2}\sum_k E\left[X_{n,k}^2I_{[\lvert X_{n,k}\rvert\ge\varepsilon s_n]}\right] \to 0$，$\forall\varepsilon > 0$ | 像 uniform integrability，但用 sum 取代 sup |
| Theorem 27.2（Lindeberg） | 獨立、零均值、Lindeberg 條件 ⇒ $\frac{S_n}{s_n} \Rightarrow N$ | 切 $\lvert x\rvert < \varepsilon$（三次 bound，抽出 $\varepsilon$）與 $\lvert x\rvert \ge \varepsilon$（二次 = Lindeberg）；Lemma 1 兩次；$\lvert e^z - 1 - z\rvert \le \lvert z\rvert^2e^{\lvert z\rvert}$；$\sum E^2 \le \max\cdot\sum$；$\max_kE X_{n,k}^2 \le \varepsilon^2 + \text{Lindeberg 和}$ |
| 逆定理（`27-17`） | $\frac{S_n}{s_n} \Rightarrow N$ 且 $\max_k\frac{EX_{n,k}^2}{s_n^2} \to 0$ ⇒ Lindeberg 條件 | （不證） |
| 反例（`27-18`） | $N(0,1) \times (n-1)$ 個 + $N(0, n-1)$：CLT 成立、Lindeberg 不成立 | 只看第 $n$ 項：$\frac{1}{2}\int_{\lvert y\rvert\ge\varepsilon\sqrt2}y^2\phi(y)dy$，和 $n$ 無關 |
| Observation（`27-20`） | 一致有界且 $s_n \to \infty$ ⇒ Lindeberg 成立 | $\varepsilon s_n > M$ 後尾巴積分為 $0$ |
| Goncharov（`27-22`） | $\Pr[Y_{n,k} = 1] = \frac{1}{k}$：$\frac{\sum_kY_{n,k} - \log n}{\sqrt{\log n}} \Rightarrow N$ | Example 27.3 + Theorem 25.4（$X_n \Rightarrow X$、$X_n - Y_n \Rightarrow 0$ ⇒ $Y_n \Rightarrow X$）；$H_n - \log n \to \gamma$ |

### 直覺

- 有界支撐 = 週期函數 ⇒ 特徵函數只要取整數點（取樣定理）；代價是兩端點質量的分配看不到。
- 亂數種子要「越不像有理數越好」：分母大的有理數要到 $m$ 很大才露出週期。
- 高斯 = 封閉系統、總能量固定、越切越細（個別能量 $\frac{1}{n}$、總和 $1$）+ 獨立 + 沒有人 dominate。

---

## 13. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Lindeberg 條件、Lemma 1、$\lvert e^z - 1 - z\rvert \le \lvert z\rvert^2e^{\lvert z\rvert}$ | [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md)：Lyapunov 條件 ⇒ Lindeberg；Theorem 28.3 的證明再用一次同樣的「乘積換成指數」技巧 |
| 集點問題（$\frac{1}{k}$ 型的機率） | [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) Example 27.5：集點問題的高斯近似 |
| 「沒有人 dominate」、總能量有限 | [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) Theorem 28.2 的三個條件：所有極限律都是無窮可分分布 |
| CLT 不限於高斯（Poisson 與高斯的組合） | [第 11 集](11-lyapunov-dependent-clt-and-infinitely-divisible-distributions.md) Section 28 |
| CLT 的收斂速度 | Berry-Esseen 定理（`13.pdf`，預計第 12–13 集） |
| Skorohod 定理的用法（共同機率空間上逐點處理） | 之後 order statistics 等的漸近分布（`14.pdf`–`17.pdf`，預計第 13–14 集） |

---

## 附：本集一句話總結

> **有界支撐的分布可以看成週期函數，只要特徵函數在整數點的取樣（傅立葉係數）就能決定，代價是分不出兩端點的質量——用它證明了亂數種子要選無理數（Weyl 準則）；中央極限定理則是「獨立 + 總能量固定 + 越切越細」的必然結果：i.i.d. 時用 L'Hôpital 兩頁證完，不同分布時用「Taylor 展開到二階 + 乘積的差 ≤ 差的和」，而 Lindeberg 條件正是證明裡「大的那塊不知道怎麼辦、就假設它很小」的那一項；在「沒有人 dominate」的前提下，它是 CLT 的充分且必要條件。**

---

## ⚠️ 待確認清單

1. 上課日期待補：逐字稿和講義都沒有日期。
2. [▶ 40:04](https://youtu.be/Z01lemAdDlE?t=2404) 逐字稿說 Weyl 的「指導教授叫做 Laplace」，和 Laplace 的年代對不上，疑為聽錯或口誤；正確的人名待確認。

---

*筆記依據陳伯寧教授「通訊高等機率」Lec10 錄影逐字稿（whisper large-v3-turbo，2:06:12）與講義 `8.pdf`（Section 26，`26-55`–`26-66`）、`9.pdf`（Section 27，`27-1`–`27-22`）整理。*
