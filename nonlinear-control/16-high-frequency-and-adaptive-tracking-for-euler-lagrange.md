---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 16
lecture: Lec16（第九週 2/3）
date: Week 9 (2/3)
video: https://youtu.be/4j-z0k9YEzc
notes: 本集以投影片與黑板為主，未指定課本章節
---

# 第 16 集 · 第九週 (2/3)：高頻追蹤控制與適應追蹤控制 [▶ 影片](https://youtu.be/4j-z0k9YEzc)

← 上一集：[15](15-robust-tracking-high-gain-for-euler-lagrange.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[17](17-adaptive-control-implementation-and-signal-chasing.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 16 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（30:41，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【Q&A】` 課堂問答
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「open-loop dynamics」聽成「open-to-dynamics／open root／open-door」，「access」聽成「odd」，「$\operatorname{sgn}\left(r\right)$」聽成「sine R／psi r／sin r」，「$mgl\sin q$」聽成「Mlg psi q／side Q」，「$Y^T\tilde\theta$」聽成一長串「theta theta theta」，「$\tilde\theta$」聽成「theta theta／Utteta」，「$\dot{\hat\theta}$」聽成「theta head／theta hat」，「terms」聽成「turns」，「$\tau$」聽成「tile／talk／TOK」，「asymptotic」聽成「syntactic」，「radially unbounded」聽成「really unbounded」，「UUB」聽成「UB」，「Barbalat's lemma」聽成「Barbara's lemma」，「tracking error」聽成「tracheal error／trigonometry」，「$r$ converges／goes to 0」聽成「hour goes to 0」。以下正文均已依投影片與黑板還原。

> 繼續處理 $m$、$l$ 未知的 $m\ddot{q} + mgl\sin\left(q\right) = \tau$。先把上一集的強健項換成 $V_R = k_3\operatorname{sgn}\left(r\right)$（**高頻控制**），只要 $k_3 > c_1$，追蹤誤差就會到零。再介紹**適應控制**：把未知項寫成「已知 × 未知」$Y^T\theta$，控制器用估計值 $Y^T\hat\theta$ 補償，並從 $\dot{V}$ 倒推出更新律 $\dot{\hat\theta} = \Gamma Yr$，得到 $\dot{V} = -kr^2$（NSD）。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 高頻追蹤控制](#1-高頻追蹤控制)
  - [1.1 回顧高增益的分析流程](#11-回顧高增益的分析流程)
  - [1.2 把強健項換成 sgn](#12-把強健項換成-sgn)
  - [1.3 兩種強健控制的比較](#13-兩種強健控制的比較)
- [2. 適應追蹤控制](#2-適應追蹤控制)
  - [2.1 誤差動態](#21-誤差動態)
  - [2.2 線性參數化：$Y^T\theta$](#22-線性參數化yttheta)
  - [2.3 第一次嘗試：卡住](#23-第一次嘗試卡住)
  - [2.4 第二次嘗試：加上估計誤差](#24-第二次嘗試加上估計誤差)
  - [2.5 設計更新律](#25-設計更新律)
  - [2.6 結論與限制](#26-結論與限制)
- [3. 一頁速查表](#3-一頁速查表)
- [4. 與後續集數的連結](#4-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 回顧高增益分析 | [▶ 00:00](https://youtu.be/4j-z0k9YEzc?t=0) | — |
| 高頻追蹤控制 | [▶ 02:45](https://youtu.be/4j-z0k9YEzc?t=165) | — |
| 適應控制：誤差動態與 $Y^T\theta$ | [▶ 08:04](https://youtu.be/4j-z0k9YEzc?t=484) | — |
| 加上 $\tilde\theta$ 項、設計更新律 | [▶ 19:53](https://youtu.be/4j-z0k9YEzc?t=1193) | — |

---

## 1. 高頻追蹤控制

### 1.1 回顧高增益的分析流程

[▶ 00:00](https://youtu.be/4j-z0k9YEzc?t=0) 上一集（[第 15 集](15-robust-tracking-high-gain-for-euler-lagrange.md)）的步驟：

1. 設計 $\tau = kr + V_R$，選 $V = \frac{1}{2}mr^2 + \frac{1}{2}\alpha^2me^2$。
2. 求導，在 $m\dot{r}$ 裡找到代入 $\tau$ 的機會。
3. 用 $\dot{e} = r - \alpha e$ 展開，消掉交叉項。
4. 分好項與壞項。好項讓 $\dot{V}$ 變負；壞項要處理。
5. 設計 $V_R$ 對付壞項 $c_1\left|r\right|$。

到第 4 步為止，不管 $V_R$ 是什麼都一樣：

$$
\dot{V} \le -k_2r^2 - \alpha^3me^2 + c_1\left|r\right| - rV_R, \qquad k_2 = k - \alpha m > 0
$$

### 1.2 把強健項換成 sgn

[▶ 02:45](https://youtu.be/4j-z0k9YEzc?t=165)

$$
\boxed{V_R = k_3\operatorname{sgn}\left(r\right)}
$$

因為 $r\operatorname{sgn}\left(r\right) = \left|r\right|$，壞項可以直接合併：

$$
\begin{aligned}
\dot{V} &\le -k_2r^2 - \alpha^3me^2 + c_1\left|r\right| - k_3\left|r\right| \\
&= -k_2r^2 - \alpha^3me^2 - \left(k_3 - c_1\right)\left|r\right|
\end{aligned}
$$

只要 **$k_3 > c_1$**，最後一項就不會是正的，可以丟掉：

$$
\dot{V} \le -k_2r^2 - \alpha^3me^2
$$

$\dot{V}$ 是 ND，$V$ 徑向無界，所以是**全域漸近追蹤（GAS）**：$e, r \to 0$。

> 【Q&A】[▶ 05:22](https://youtu.be/4j-z0k9YEzc?t=322) **$-rV_R$ 這一步需要取上界嗎？** 不需要，這裡是等號：
> $$
> -rV_R = -r \cdot k_3\operatorname{sgn}\left(r\right) = -k_3\left|r\right|
> $$
> 老師畫圖說明：$r > 0$ 時 $\operatorname{sgn}\left(r\right) = 1$，乘積是 $r$；$r < 0$ 時 $\operatorname{sgn}\left(r\right) = -1$，乘積是 $-r$。兩邊合起來就是 $\left|r\right|$ 的 V 字形。

> 以下**不是逐字稿內容**，是推論的：$V$ 和 $\dot{V}$ 的上界都是 $r, e$ 的二次式，所以可以得到 $\dot{V} \le -\lambda V$，其中 $\lambda = 2\min\left(k_2/m,\ \alpha\right)$，其實是**指數收斂**。另外，$\operatorname{sgn}$ 不連續，解的意義見[第 13 集](13-high-frequency-and-adaptive-control.md) §2.2。

### 1.3 兩種強健控制的比較

[▶ 04:52](https://youtu.be/4j-z0k9YEzc?t=292) 投影片總表：

| | 控制器 $\tau$ | 穩定性 | 備註 |
|---|---|---|---|
| 高增益 | $kr + k_3c_1^2r$ | UUB | 加大 $k_3$ 可縮小 UUB 誤差 |
| 高頻 | $kr + k_3\operatorname{sgn}\left(r\right)$ | GAS | 需要 $k_3 > c_1$ |

【口頭】作業模擬不要只畫追蹤誤差，**也要畫控制輸入**。兩種控制器的誤差可能都很小，但控制輸入的樣子差很多。

---

## 2. 適應追蹤控制

[▶ 08:04](https://youtu.be/4j-z0k9YEzc?t=484) 同一個系統，$m, l$ 是**未知常數**，$q, \dot{q}$ 可量測。這次不取上界，改成**邊控制邊估計**。

### 2.1 誤差動態

[▶ 09:49](https://youtu.be/4j-z0k9YEzc?t=589) 目標是 $e = q_d - q \to 0$，定義 $r = \dot{e} + \alpha e$。先試最簡單的 $V = \frac{1}{2}mr^2$，則 $\dot{V} = rm\dot{r}$，其中

$$
\begin{aligned}
m\dot{r} &= m\left(\ddot{q}_d - \ddot{q} + \alpha\dot{e}\right) \\
&= m\ddot{q}_d - \left(\tau - mgl\sin\left(q\right)\right) + m\alpha\dot{e}
\end{aligned}
$$

所以

$$
\dot{V} = r\left(m\ddot{q}_d + mgl\sin\left(q\right) + m\alpha\dot{e} - \tau\right)
$$

【口頭】[▶ 08:37](https://youtu.be/4j-z0k9YEzc?t=517) 這仍叫**開迴路**動態，因為還沒把設計好的控制器代進去。

### 2.2 線性參數化：$Y^T\theta$

[▶ 14:21](https://youtu.be/4j-z0k9YEzc?t=861) 括號裡有三項要處理，每一項都是「**未知 × 已知**」。把同樣的未知數合併：

$$
m\ddot{q}_d + mgl\sin\left(q\right) + m\alpha\dot{e} = m\left(\ddot{q}_d + \alpha\dot{e}\right) + ml \cdot g\sin\left(q\right)
$$

寫成向量內積：

$$
\boxed{Y^T\theta = \begin{bmatrix} \ddot{q}_d + \alpha\dot{e} & g\sin\left(q\right) \end{bmatrix}\begin{bmatrix} m \\ ml \end{bmatrix}}
$$

- $Y$：**已知**的訊號，都可以量測或計算。
- $\theta$：**未知**的常數參數。

> ⚠️ 投影片更正：投影片步驟 4、5 寫 $Y\theta$、$Y\hat\theta$，應為 $Y^T\theta$、$Y^T\hat\theta$。老師在 [▶ 19:12](https://youtu.be/4j-z0k9YEzc?t=1152) 自己指出這個筆誤：$Y$ 和 $\theta$ 都是行向量（column vector）。

> 以下**不是逐字稿內容**，是推論的：未知的物理參數是 $m$ 和 $l$，但 $\theta$ 取的是 $m$ 和 $ml$。因為系統對 $\left(m, ml\right)$ 是線性的，對 $\left(m, l\right)$ 不是。**選對參數的組合**，才能線性參數化。

### 2.3 第一次嘗試：卡住

[▶ 17:59](https://youtu.be/4j-z0k9YEzc?t=1079) 現在 $\dot{V} = r\left(Y^T\theta - \tau\right)$。$\theta$ 未知，不能直接消，就用估計值 $\hat\theta$：

$$
\tau = Y^T\hat\theta + kr
$$

代入，並定義**估計誤差** $\tilde\theta = \theta - \hat\theta$：

$$
\dot{V} = -kr^2 + rY^T\left(\theta - \hat\theta\right) = -kr^2 + rY^T\tilde\theta
$$

$-kr^2$ 很好，但 $rY^T\tilde\theta$ 消不掉，也不知道正負。**卡住了。**

### 2.4 第二次嘗試：加上估計誤差

[▶ 19:53](https://youtu.be/4j-z0k9YEzc?t=1193) 修改 $V$，加上 $\tilde\theta$ 的二次型：

$$
\boxed{V\left(r, \tilde\theta\right) = \frac{1}{2}mr^2 + \frac{1}{2}\tilde\theta^T\Gamma^{-1}\tilde\theta}
$$

$\Gamma$ 是 $2 \times 2$ 的常數矩陣，取**對角線都是正數的對角矩陣**。

**二次型小複習**（[▶ 21:06](https://youtu.be/4j-z0k9YEzc?t=1266)）：對角矩陣的二次型就是各分量平方的加權和，

$$
\begin{bmatrix} x_1 & x_2 \end{bmatrix}\begin{bmatrix} q_1 & 0 \\ 0 & q_4 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = q_1x_1^2 + q_4x_2^2
$$

$q_1, q_4 > 0$ 時就是正定。所以 $V$ 對 $\left(r, \tilde\theta\right)$ 是 PD。

### 2.5 設計更新律

[▶ 23:48](https://youtu.be/4j-z0k9YEzc?t=1428) $\theta$ 是常數，所以 $\dot{\tilde\theta} = -\dot{\hat\theta}$。求導：

$$
\begin{aligned}
\dot{V} &= r\left(Y^T\theta - \tau\right) + \tilde\theta^T\Gamma^{-1}\dot{\tilde\theta} \\
&= -kr^2 + rY^T\tilde\theta - \tilde\theta^T\Gamma^{-1}\dot{\hat\theta}
\end{aligned}
$$

要讓後兩項互相抵消，設計**更新律**：

$$
\boxed{\dot{\hat\theta} = \Gamma Yr}
$$

檢查（[▶ 28:07](https://youtu.be/4j-z0k9YEzc?t=1687)）：

$$
\tilde\theta^T\Gamma^{-1}\dot{\hat\theta} = \tilde\theta^T\Gamma^{-1}\Gamma Yr = \tilde\theta^TYr = rY^T\tilde\theta
$$

最後一步用到：**純量的轉置等於自己**，所以 $\tilde\theta^TY = Y^T\tilde\theta$。因此

$$
\dot{V} = -kr^2
$$

> ⚠️ 逐字稿缺字：[▶ 27:37](https://youtu.be/4j-z0k9YEzc?t=1657) 字幕寫「gamma ... y r transpose」。$r$ 是純量，依黑板更新律是 $\Gamma Yr$，不必寫轉置。

### 2.6 結論與限制

[▶ 26:05](https://youtu.be/4j-z0k9YEzc?t=1565)

- $V$ 裡有 $\tilde\theta$，$\dot{V}$ 裡沒有，所以 $\dot{V}$ 是 **NSD**，不是 ND。
- 可以用 **Barbalat 引理**證明 $r \to 0$（[第 13 集](13-high-frequency-and-adaptive-control.md) §3.5 是同樣的流程）。
- [▶ 29:21](https://youtu.be/4j-z0k9YEzc?t=1761) **$\tilde\theta$ 不一定到零**。追蹤誤差到零，不代表 $\hat\theta$ 等於真正的參數。

> 以下**不是逐字稿內容**，是推論的：
> 1. **和強健控制比較**：適應控制不需要 $c_1$，也不需要 $k > \alpha m$，任何 $k > 0$ 都可以；控制輸入也是連續的。代價是要多算 $\hat\theta$，而且參數要是常數。
> 2. **為什麼 $\hat\theta$ 可能不準？** 更新律由 $r$ 推動。$r$ 到零後，$\hat\theta$ 就幾乎不再變動，不管準不準。只要 $Y^T\hat\theta$ 剛好補得夠好，追蹤就會成功。
> 3. **數值例子**：$m = 2$、$l = 0.5$（真值 $\theta = \left[2, 1\right]^T$）、$\alpha = 1$、$k = 15$、$\Gamma = 2I$、$\hat\theta\left(0\right) = 0$、$q_d = \sin t$。模擬到 $100$ 秒時，$\left|e\right|$ 已降到約 $0.001$，但 $\hat\theta \approx \left[0.18, 0.80\right]^T$，離真值還很遠。

---

## 3. 一頁速查表

### 三種追蹤控制器（$m$、$l$ 未知）

| | 高增益 | 高頻 | 適應 |
|---|---|---|---|
| $\tau$ | $kr + k_3c_1^2r$ | $kr + k_3\operatorname{sgn}\left(r\right)$ | $kr + Y^T\hat\theta$，$\dot{\hat\theta} = \Gamma Yr$ |
| $V$ | $\frac{1}{2}mr^2 + \frac{1}{2}\alpha^2me^2$ | 同左 | $\frac{1}{2}mr^2 + \frac{1}{2}\tilde\theta^T\Gamma^{-1}\tilde\theta$ |
| $\dot{V}$ | $\le -k_2r^2 - \alpha^3me^2 + \dfrac{1}{4k_3}$ | $\le -k_2r^2 - \alpha^3me^2$ | $= -kr^2$（NSD） |
| 條件 | $k > \alpha m$，知道 $c_1$ | $k > \alpha m$，$k_3 > c_1$ | $k > 0$，參數為常數且能線性參數化 |
| 結果 | UUB | GAS | $r, e \to 0$，$\tilde\theta$ 有界 |

### 關鍵步驟

| 目的 | 式子 | 關鍵一步 |
|---|---|---|
| 高頻合併壞項 | $r\operatorname{sgn}\left(r\right) = \lvert r \rvert$ | 是等號，不是上界 |
| 線性參數化 | $Y^T\theta$，$\theta = \left[m, ml\right]^T$ | 把未知數合併，提到右邊 |
| 更新律 | $\dot{\hat\theta} = \Gamma Yr$ | 讓 $rY^T\tilde\theta - \tilde\theta^T\Gamma^{-1}\dot{\hat\theta} = 0$ |
| 兩項能抵消 | $\tilde\theta^TY = Y^T\tilde\theta$ | 純量的轉置等於自己 |

---

## 4. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\dot{V} = -kr^2$ 是 NSD | 第 17 集：完整的 signal chasing 與 Barbalat 證明 |
| $Y^T\theta$ 線性參數化、更新律 $\Gamma Yr$ | 之後的適應控制設計 |

---

## 附：本集一句話總結

> **$m$、$l$ 未知時，高頻控制用 $\operatorname{sgn}\left(r\right)$ 壓住上界，讓誤差到零；適應控制則把未知項寫成 $Y^T\theta$，用更新律 $\dot{\hat\theta} = \Gamma Yr$ 邊學邊補償，追蹤會成功，但參數不一定學得準。**

---

*筆記依據程登湖教授「非線性控制系統」Lec16 第九週 (2/3) 錄影逐字稿（whisper large-v3-turbo，30:41）與影片投影片／黑板畫面整理。*
