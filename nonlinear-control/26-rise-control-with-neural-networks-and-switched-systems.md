---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 26
lecture: Lec26（第十六週）
date: Week 16
video: https://youtu.be/HGedQbpP0HY
notes: 投影片（RISE Control、RISE with MNN）＋ 黑板
---

# 第 26 集 · 第十六週：RISE 控制、RISE 結合類神經網路、切換系統入門 [▶ 影片](https://youtu.be/HGedQbpP0HY)

← 上一集：[25](25-neural-network-matrix-form-and-nn-control.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[27](27-hybrid-and-switched-systems.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 26 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（25:10，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 投影片更正`、`⚠️ 黑板更正` 投影片或黑板的筆誤；寫出原文與修正
> - `⚠️ 口誤更正` 老師說錯的地方
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「robust integral of the sign of the error」聽成「robust integral of slide and air control」，「RISE」聽成「rice／rest／arm rise」，「sliding mode control」聽成「slightly more control」，「sgn（signum）」聽成「sine」，「multilayer」聽成「multi-data／multi-dial／modular」，「Lyapunov function」聽成「default function／double function／ball function」，「closed-loop」聽成「cross-loop／causal」，「open-loop」聽成「open-root」，「Euler–Lagrange」聽成「already the Granger／older Granger」，「$P$ term」聽成「p10」，「asymptotic」聽成「acetyltic」，「governing equation」聽成「government equation」，「linearly parameterized」聽成「nearly parameterized」。以下正文均已依投影片與黑板還原。

> 這一集有三段。第一段介紹 **RISE 控制**：把 $\mathrm{sgn}$ 放進 $\dot{u}$ 而不是 $u$，積分後控制輸入就是**連續的**，不再高頻切換，但仍然能抵消未知的有界干擾。第二段把 RISE 和多層類神經網路合用，連逼近誤差 $\epsilon$ 都能壓掉，得到漸近穩定。第三段開新主題**切換系統**：動態會突然改變時，用**微分包含** $\dot{x} \in F\left(x\right)$ 來描述。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. RISE 控制](#1-rise-控制)
  - [1.1 想法：把切換藏進積分裡](#11-想法把切換藏進積分裡)
  - [1.2 和傳統做法比較](#12-和傳統做法比較)
  - [1.3 整理誤差動態](#13-整理誤差動態)
  - [1.4 穩定性分析與 P 項](#14-穩定性分析與-p-項)
- [2. RISE 結合多層類神經網路](#2-rise-結合多層類神經網路)
  - [2.1 為什麼要合用](#21-為什麼要合用)
  - [2.2 閉迴路動態](#22-閉迴路動態)
  - [2.3 穩定性結果](#23-穩定性結果)
- [3. 期中考補充：先想再算](#3-期中考補充先想再算)
- [4. 切換系統與微分包含](#4-切換系統與微分包含)
  - [4.1 不連續的動態從哪裡來](#41-不連續的動態從哪裡來)
  - [4.2 微分包含](#42-微分包含)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應材料 |
|---|---|---|
| RISE 與傳統高頻控制比較 | [▶ 00:00](https://youtu.be/HGedQbpP0HY?t=0) | 投影片 Example、Controller Comparison |
| RISE 穩定性分析 | [▶ 06:27](https://youtu.be/HGedQbpP0HY?t=387) | 投影片 Dynamics、Stability Analysis |
| RISE + NN | [▶ 09:33](https://youtu.be/HGedQbpP0HY?t=573) | 投影片 Open-loop、Closed-loop Dynamics |
| 期中考題檢討 | [▶ 15:38](https://youtu.be/HGedQbpP0HY?t=938) | 黑板 |
| 切換系統、微分包含 | [▶ 16:39](https://youtu.be/HGedQbpP0HY?t=999) | 黑板 |

---

## 1. RISE 控制

### 1.1 想法：把切換藏進積分裡

[▶ 00:00](https://youtu.be/HGedQbpP0HY?t=0) RISE 是 **Robust Integral of the Sign of the Error**（誤差符號的強健積分）。它是高頻控制（滑動模式控制）的改良版，最大好處是**避免高頻切換**。

[▶ 01:03](https://youtu.be/HGedQbpP0HY?t=63) 做法是把動態**多微分一次**，讓 $\dot{u}$ 出現，然後在 $\dot{u}$ 上設計控制器。例子（影格 `26/00105.jpg`）：

$$
\dot{x} = f\left(x, t\right) + u, \qquad \left|f\right| < \zeta, \quad \left|\dot{f}\right| < \zeta_0, \quad \left|\ddot{f}\right| < \zeta_1
$$

$f$ 未知，但它和它的兩階導數都有界。

### 1.2 和傳統做法比較

[▶ 02:04](https://youtu.be/HGedQbpP0HY?t=124) 影格 `26/00180.jpg`：

| | 傳統高頻控制 | RISE |
|---|---|---|
| 設計在哪裡 | $u$ | $\dot{u}$ |
| 控制器 | $u = -kx - \beta\,\mathrm{sgn}\left(x\right)$ | $\dot{u} = -\left(k_s + 1\right)r - \beta\,\mathrm{sgn}\left(x\right)$ |
| 實際送出的 $u$ | 不連續，會高頻切換 | $u = \int_0^t\dot{u}\,d\sigma$，**連續** |
| Lyapunov 函數 | $\frac{1}{2}x^2$ | $\frac{1}{2}r^2 + \frac{1}{2}x^2 + P$ |
| 結果 | $\dot{V} \le -\left(\beta - \zeta\right)\lvert x\rvert - kx^2$ | $\dot{V} \le -c\lVert z\rVert^2$ |

其中 $r = \dot{x} + \alpha x$。

[▶ 04:42](https://youtu.be/HGedQbpP0HY?t=282) 為什麼積分後就連續？$\mathrm{sgn}$ 在零點會跳，但它的積分是一段一段的斜線，接起來沒有斷點：

```text
 sgn(x(t))                    ∫ sgn dt
  1 ──┐   ┌──                  ╱╲    ╱
      │   │                   ╱  ╲  ╱
 -1   └───┘                  ╱    ╲╱
   會跳（不連續）             只有折角（連續）
```

[▶ 05:53](https://youtu.be/HGedQbpP0HY?t=353) **代價**：整套穩定性分析都要重做，而且 $V$ 裡要多加一個 $P$ 項。

> ⚠️ 口誤更正：[▶ 05:17](https://youtu.be/HGedQbpP0HY?t=317) 字幕為「high frequency switching **does** exist now」。依前後文應為「does **not** exist」。
>
> ⚠️ 投影片更正（影格 `26/00180.jpg`）：傳統那一欄 $\dot{V}$ 的第二、三行印成等號，用了 $f$ 的上界之後應為 $\le$。
>
> ⚠️ 黑板更正（影格 `26/00330.jpg`、`26/00630.jpg`）：黑板的傳統做法寫 $u = -kr - \beta\,\mathrm{sgn}\left(x\right)$。這個一階系統的 $r = \dot{x} + \alpha x$ 裡已經含有 $u$，會變成自己定義自己。投影片的 $u = -kx - \beta\,\mathrm{sgn}\left(x\right)$ 才能直接用。

> 以下**不是逐字稿內容**，是補充：$\dot{u}$ 含有 $r$，$r$ 又含有 $\dot{x}$，要量 $\dot{x}$ 嗎？不用。積分後
> $$
> u\left(t\right) = -\left(k_s + 1\right)\left[x\left(t\right) - x\left(0\right) + \alpha\int_0^t x\,d\sigma\right] - \beta\int_0^t\mathrm{sgn}\left(x\right)d\sigma
> $$
> 只用到 $x$。看起來就是比例項 + 積分項 + $\mathrm{sgn}$ 的積分。

### 1.3 整理誤差動態

[▶ 06:27](https://youtu.be/HGedQbpP0HY?t=387) 對 $r$ 微分（影格 `26/00405.jpg`）：

$$
\dot{r} = \ddot{x} + \alpha\dot{x} = \dot{f} + \dot{u} + \alpha\left(r - \alpha x\right) = N_d + \tilde{N} - x + \dot{u}
$$

把右邊分成兩組：

| 組別 | 定義 | 上界 |
|---|---|---|
| $N_d$ | $\dot{f}$ | 常數：$\lvert N_d\rvert \le \zeta_0$，$\lvert\dot{N}_d\rvert \le \zeta_1$ |
| $\tilde{N}$ | $\alpha r - \alpha^2 x + x$ | 狀態的函數：$\lvert\tilde{N}\rvert \le \rho\left(\lVert z\rVert\right)\lVert z\rVert$ |

其中 $z \triangleq \left[x\ \ r\right]^T$。

> ⚠️ 投影片更正（影格 `26/00405.jpg`）：
> 1. 印成 $\tilde{N} = \alpha r - \alpha^2 x$。但動態裡另外寫了 $-x$，所以 $\tilde{N}$ 要多一個 $+x$ 才會相等。
> 2. 印成 $\left|N_d\right| = \zeta$、$\left|\dot{N}_d\right| = \zeta_1$。應為 $\le$，而且依前面的定義，$\dot{f}$ 的上界是 $\zeta_0$。
> 3. 印成 $\left|\tilde{N}\right| \le \rho\left(\left\|z\right\|\right)$，後面少乘 $\left\|z\right\|$。第 2 節的投影片（影格 `26/00870.jpg`）寫的 $\rho\left(\left\|z\right\|\right)\left\|z\right\|$ 是對的。

### 1.4 穩定性分析與 P 項

[▶ 07:28](https://youtu.be/HGedQbpP0HY?t=448) 影格 `26/00480.jpg`、`26/00555.jpg`：

$$
V = \frac{1}{2}x^2 + \frac{1}{2}r^2 + P, \qquad
\boxed{P = \text{常數} - \int_0^t L\left(\tau\right)d\tau}, \qquad
L = r\left(N_d - \beta\,\mathrm{sgn}\left(x\right)\right)
$$

[▶ 08:02](https://youtu.be/HGedQbpP0HY?t=482) $P$ 是設計出來的，目的只有一個：$\dot{P} = -L$ 剛好把 $r\dot{r}$ 裡的 $N_d$ 和 $\mathrm{sgn}$ **整組消掉**：

$$
\begin{aligned}
\dot{V} &= x\left(r - \alpha x\right) + r\left(N_d + \tilde{N} - x - \left(k_s + 1\right)r - \beta\,\mathrm{sgn}\left(x\right)\right) - r\left(N_d - \beta\,\mathrm{sgn}\left(x\right)\right) \\
&= -\alpha x^2 - r^2 + \left(r\tilde{N} - k_s r^2\right) \\
&\le -\min\left\{\alpha, 1\right\}\left\|z\right\|^2 + \frac{\rho^2\left(\left\|z\right\|\right)\left\|z\right\|^2}{4k_s} \le -c\left\|z\right\|^2
\end{aligned}
$$

[▶ 09:03](https://youtu.be/HGedQbpP0HY?t=543) $\dot{V}$ 只是**半負定**，因為 $z$ 裡沒有 $P$。老師說再用不變性理論，就得到 $z \to 0$。

> ⚠️ 投影片更正：最後的上界印成 $\dfrac{\rho\left(z\right)\left\|z\right\|^2}{4k_s}$，應為 $\rho^2$。配方 $\left|r\right|\rho\left\|z\right\| - k_s r^2 \le \dfrac{\rho^2\left\|z\right\|^2}{4k_s}$ 就看得出來。第 2 節的投影片寫的是 $\rho^2$。

> 以下**不是逐字稿內容**，是補上投影片省略的部分：
>
> **1. $P$ 為什麼不是負的？** 投影片直接說 $P$ 正定，其實要靠 $\beta$ 夠大。代入 $r = \dot{x} + \alpha x$，並對 $\dot{x}N_d$ 分部積分：
> $$
> \int_0^t L\,d\tau \le \beta\left|x\left(0\right)\right| - x\left(0\right)N_d\left(0\right) + \left|x\left(t\right)\right|\left(\zeta_0 - \beta\right) + \int_0^t\alpha\left|x\right|\left(\zeta_0 + \frac{\zeta_1}{\alpha} - \beta\right)d\tau
> $$
> 只要
> $$
> \boxed{\beta > \zeta_0 + \frac{\zeta_1}{\alpha}}
> $$
> 後兩項都不是正的。所以把常數選成 $\beta\left|x\left(0\right)\right| - x\left(0\right)N_d\left(0\right)$，就有 $P \ge 0$。這也說明為什麼一開始要假設 $\ddot{f}$ 有界。
>
> **2. 最後一步用哪個定理？** $P$ 和 $f$ 都跟時間有關，系統是非自治的，嚴格來說不能直接用 LaSalle，要用 [Barbalat 引理](11-uub-and-barbalat-lemma.md)一類的工具。
>
> **3. 數值檢查。** 取 $f = \sin t + 0.5\cos 2t$、$\alpha = 2$、$k_s = 5$、$\beta = 4$（條件要求 $\beta > 3.5$）、$x\left(0\right) = 2$。模擬 20 秒，最後 5 秒的 $\left|x\right|$ 最大約 $1.5\times10^{-4}$。把 $\beta$ 設為 0，則約 $0.13$。可見是 $\mathrm{sgn}$ 的積分把 $f$ 抵消的。

---

## 2. RISE 結合多層類神經網路

### 2.1 為什麼要合用

[▶ 09:33](https://youtu.be/HGedQbpP0HY?t=573) 兩者互補：

- NN 能逼近未知的非線性函數，但**永遠有誤差** $\epsilon$。
- $\epsilon$ 能用常數當上界，而 RISE 正好擅長抵消**有界的未知項**。

[▶ 10:37](https://youtu.be/HGedQbpP0HY?t=637) 合起來有兩個好處：

1. 能控制含有**未知非線性函數**的系統。
2. NN 雖然只是近似，仍可達到**漸近穩定**。

### 2.2 閉迴路動態

[▶ 11:12](https://youtu.be/HGedQbpP0HY?t=672) 沿用[第 25 集](25-neural-network-matrix-form-and-nn-control.md)的 Euler–Lagrange 系統和三層誤差（影格 `26/00705.jpg`）：

$$
e_1 = q_d - q, \quad e_2 = \dot{e}_1 + \alpha_1 e_1, \quad r = \dot{e}_2 + \alpha_2 e_2, \qquad
mr = f_d + S + \tau_d - \tau
$$

以前只用一層濾波誤差。現在要多微分一次，所以多定義一層。

[▶ 11:46](https://youtu.be/HGedQbpP0HY?t=706) 代入 $\tau = \hat{f}_d + \mu$，再微分一次（影格 `26/00780.jpg`）：

$$
m\dot{r} = -\dot{m}r + \dot{f}_d + \dot{S} + \dot{\tau}_d - \left(\dot{\hat{f}}_d + \dot{\mu}\right)
$$

[▶ 12:54](https://youtu.be/HGedQbpP0HY?t=774) $\dot{\hat{f}}_d$ 是**前饋**，$\hat{f}_d = \hat{W}^T\sigma\left(\hat{V}^T x_d\right)$。$\dot{\mu}$ 是**回授 + 強健項**：

$$
\boxed{\dot{\mu} = \left(k_s + 1\right)r + \beta_1\,\mathrm{sgn}\left(e_2\right)}
$$

> ⚠️ 投影片更正（影格 `26/00805.jpg`）：投影片寫 $\dot{\mu} = \left(k_s + 1\right)\alpha_2 e_2 + \beta_1\,\mathrm{sgn}\left(e_2\right)$，和下一張投影片的 $-\left(k_s + 1\right)r$ 對不上。因為 $r = \dot{e}_2 + \alpha_2 e_2$，這裡少了 $\left(k_s + 1\right)\dot{e}_2$。

> 以下**不是逐字稿內容**，是推論的：投影片那個式子很像是把 $\mu$ 的**積分內容**抄成了 $\dot{\mu}$。把正確的 $\dot{\mu}$ 積分：
> $$
> \mu = \left(k_s + 1\right)\left[e_2\left(t\right) - e_2\left(0\right)\right] + \int_0^t\left[\left(k_s + 1\right)\alpha_2 e_2 + \beta_1\,\mathrm{sgn}\left(e_2\right)\right]d\tau
> $$
> 積分號裡面正是投影片寫的東西。這個 $\mu$ 只用到 $e_2$，不需要加速度。

[▶ 14:02](https://youtu.be/HGedQbpP0HY?t=842) 重新分組（影格 `26/00855.jpg`、`26/00870.jpg`）：

$$
\boxed{m\dot{r} = -\frac{1}{2}\dot{m}r + \tilde{N} + N - e_2 - \left(k_s + 1\right)r - \beta_1\,\mathrm{sgn}\left(e_2\right)}, \qquad N = N_d + N_{B1} + N_{B2}
$$

| 項 | 怎麼處理 |
|---|---|
| $\tilde{N}$ | $\lVert\tilde{N}\rVert \le \rho\left(\lVert z\rVert\right)\lVert z\rVert$，用大的 $k_s$ 壓住 |
| $N_d + N_{B1}$ | 上界是常數，用 $\beta_1\,\mathrm{sgn}\left(e_2\right)$ 壓住 |
| $N_{B2}$ | 用 $\hat{W}, \hat{V}$ 的更新律抵消 |

### 2.3 穩定性結果

[▶ 14:35](https://youtu.be/HGedQbpP0HY?t=875) 影格 `26/00890.jpg`、`26/00930.jpg`：

$$
V = e_1^T e_1 + \frac{1}{2}e_2^T e_2 + \frac{1}{2}r^T M\left(q\right)r + P + Q
$$

$$
\boxed{\dot{V} \le -\lambda_3\left\|z\right\|^2 + \frac{\rho^2\left(\left\|z\right\|\right)\left\|z\right\|^2}{4k_s}}
$$

- $P$：和第 1 節一樣，負責消掉 $\mathrm{sgn}$ 和有界項。
- $Q$：負責消掉權重估計誤差 $\tilde{W}, \tilde{V}$ 的項。
- [▶ 15:05](https://youtu.be/HGedQbpP0HY?t=905) $P$ 和 $Q$ 都必須是正定的，$V$ 才能當 Lyapunov 函數。

[▶ 15:38](https://youtu.be/HGedQbpP0HY?t=938) 結果是**半全域**：$\lambda_3$ 固定後，要把另一個增益 $k_s$ 調大，大到能涵蓋 $z$ 的初始條件。

> ⚠️ 逐字稿缺字：字幕為「beta 3」，投影片上是 $\lambda_3$。

> 以下**不是逐字稿內容**，是推論的：
> 1. $Q$ 的形式類似適應控制裡的 $\frac{1}{2}\tilde{\theta}^T\Gamma^{-1}\tilde{\theta}$，也就是 $\mathrm{tr}\left(\tilde{W}^T\Gamma_1^{-1}\tilde{W}\right)$ 和 $\mathrm{tr}\left(\tilde{V}^T\Gamma_2^{-1}\tilde{V}\right)$ 的加權和。
> 2. 「漸近穩定」指的是**追蹤誤差** $z \to 0$。$\tilde{W}, \tilde{V}$ 只保證有界，權重不一定收斂到真值。

[▶ 15:38](https://youtu.be/HGedQbpP0HY?t=938) 【口頭】老師說這段講得快，因為不是每個人都會用到，不要求 100% 聽懂。

---

## 3. 期中考補充：先想再算

[▶ 16:08](https://youtu.be/HGedQbpP0HY?t=968) 【口頭】期中考有一題，老師在熟悉的系統裡加了一個 $c$（影格 `26/01005.jpg`）：

$$
\dot{x} = ax + b\cos\left(cx\right)
$$

題目要求設計高增益、高頻、適應三種控制器。**適應控制的答案是「不行」**。$c$ 是未知數，又在 $\cos$ 裡面，動態不能寫成 $Y\theta$，也就是**不能線性參數化**。

有人寫了一兩頁推導，但答案只要一句話。老師的提醒：**先想，再算。**

---

## 4. 切換系統與微分包含

### 4.1 不連續的動態從哪裡來

[▶ 16:39](https://youtu.be/HGedQbpP0HY?t=999) 這學期處理的大多是**連續**的動態：$\dot{x} = f\left(x\right) + u$ 或 $\dot{x} = Ax + Bu$，$u = -kx$，等號右邊都是連續函數。唯一的例外是高頻控制的 $\mathrm{sgn}$。

> ⚠️ 黑板更正（影格 `26/01080.jpg`）：黑板寫 $u = -kx + \beta\,\mathrm{sgn}\left(x\right)$。依前面的設計，強健項應為 $-\beta\,\mathrm{sgn}\left(x\right)$。

[▶ 18:21](https://youtu.be/HGedQbpP0HY?t=1101) 但現實中很多系統是「連續 + 不連續」的組合：

- **開車換檔**：一檔換二檔，動態突然改變。
- **拍籃球**：[▶ 19:05](https://youtu.be/HGedQbpP0HY?t=1145) 球離手後只受重力，是連續的。碰到地面時，速度從 $V_1$ 變成 $V_2$。地面施力多久很難估計，所以工程上假設它**瞬間發生**。

[▶ 20:46](https://youtu.be/HGedQbpP0HY?t=1246) 寫成式子（影格 `26/01305.jpg`）：

$$
\dot{x} =
\begin{cases}
f_1\left(x\right), & t \in \left[t_0, t_1\right) \\
f_2\left(x\right), & t \in \left[t_1, t_2\right)
\end{cases}
$$

### 4.2 微分包含

[▶ 21:51](https://youtu.be/HGedQbpP0HY?t=1311) 一般微分方程的 $f$ 是連續的，可以直接解。會切換的系統，則改用**微分包含（differential inclusion）**（影格 `26/01380.jpg`）：

$$
\boxed{\dot{x} \in F\left(x\right), \qquad F\left(x\right) = \mathrm{co}\left\{f_1\left(x\right), f_2\left(x\right)\right\} = \left\{\alpha f_1\left(x\right) + \left(1 - \alpha\right)f_2\left(x\right) \,:\, \alpha \in \left[0, 1\right]\right\}}
$$

$\mathrm{co}$ 是**凸包（convex hull）**，也就是 $f_1$ 和 $f_2$ 之間所有的加權平均。

[▶ 22:30](https://youtu.be/HGedQbpP0HY?t=1350) 重點是 $F$ 是一個**集合**，不是一個函數。每個 $\alpha$ 給一個不同的函數，所以沒有唯一解，而是**一組解**。

[▶ 23:43](https://youtu.be/HGedQbpP0HY?t=1423) 例子是**網路控制系統**：多台機器人靠通訊合作，回授要用到鄰居的資訊。通訊會斷線又恢復，回授跟著變，系統就在不同動態之間切換。

[▶ 24:17](https://youtu.be/HGedQbpP0HY?t=1457) 設計目標變成：**不管 $\alpha$ 是多少，控制器都要讓系統穩定。**

> 以下**不是逐字稿內容**，是補充：切換的當下 $\dot{x}$ 只會是 $f_1$ 或 $f_2$，為什麼要把中間值也放進來？因為切換可能**無限快**。滑動模式就是例子：系統在切換面上來回跳，平均起來的速度正是 $f_1$ 和 $f_2$ 的某個加權平均。

[▶ 23:09](https://youtu.be/HGedQbpP0HY?t=1389) 【口頭】老師念博士班一年級時，指導教授叫他去學切換控制，他花了很久才摸熟，並用到不同的應用上。

---

## 5. 一頁速查表

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 傳統高頻控制 | $u = -kx - \beta\,\mathrm{sgn}\left(x\right)$ | $u$ 不連續 |
| RISE | $\dot{u} = -\left(k_s + 1\right)r - \beta\,\mathrm{sgn}\left(x\right)$ | $u$ 是積分，所以連續 |
| 動態分組 | $\dot{r} = N_d + \tilde{N} - x + \dot{u}$ | 常數上界 / 狀態上界 |
| **關鍵步驟** | $\dot{P} = -r\left(N_d - \beta\,\mathrm{sgn}\left(x\right)\right)$ | $P$ 專門用來消掉 $N_d$ 和 $\mathrm{sgn}$ |
| 增益條件（補充） | $\beta > \zeta_0 + \zeta_1/\alpha$ | 保證 $P \ge 0$ |
| RISE + NN | $\tau = \hat{f}_d + \mu$，$\dot{\mu} = \left(k_s + 1\right)r + \beta_1\,\mathrm{sgn}\left(e_2\right)$ | NN 前饋；RISE 壓掉 $\epsilon$ |
| 結果 | $\dot{V} \le -\lambda_3\lVert z\rVert^2 + \rho^2\lVert z\rVert^2/\left(4k_s\right)$ | 半全域漸近追蹤 |
| 微分包含 | $\dot{x} \in \mathrm{co}\left\{f_1, f_2\right\}$ | 解是一個集合，每個都要穩定 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 換檔、拍球 | [第 27 集](27-hybrid-and-switched-systems.md)：混合系統的正式模型 |
| 在 $f_1, f_2$ 之間切換 | 第 27 集：怎麼證明切換系統穩定 |

---

## 附：本集一句話總結

> **RISE 把 $\mathrm{sgn}$ 藏進積分裡，所以控制輸入連續又能抵消有界的未知項；配上類神經網路，連逼近誤差也壓得掉。若動態本身會突然切換，就用微分包含 $\dot{x} \in F\left(x\right)$ 來描述。**

---

*筆記依據程登湖教授「非線性控制系統」Lec26 第十六週錄影逐字稿（whisper large-v3-turbo，25:10）與影片投影片、黑板畫面整理。*
