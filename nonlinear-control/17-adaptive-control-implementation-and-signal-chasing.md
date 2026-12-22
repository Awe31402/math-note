---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 17
lecture: Lec17（第九週 3/3）
date: Week 9 (3/3)
video: https://youtu.be/tr_ithY888k
notes: 課本 `Khalil` 3rd ed. §8.3 Lemma 8.2（p. 323，Barbalat 引理）
---

# 第 17 集 · 第九週 (3/3)：適應控制的實作與 signal chasing [▶ 影片](https://youtu.be/tr_ithY888k)

← 上一集：[16](16-high-frequency-and-adaptive-tracking-for-euler-lagrange.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[18](18-backstepping-introduction-and-first-order-cascade.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 17 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（20:02，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §8.3
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `【Q&A】` 課堂問答
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\hat\theta$」聽成「y hat／theta head／SIDA head」，「$\tilde\theta$」聽成「Sita Tiotide／zeta tilde」，「adaptive law」聽成「adaptive load／low／valve」，「signal chasing」聽成「signal tracing／transitions」，「$\tau$」聽成「tile／power」，「track」聽成「trick」，「bounded」聽成「funded／punctured」，「critical term」聽成「correctional term」，「uniformly continuous」聽成「infinite continuous」，「$\dot r$」聽成「r dar」，「$r$ is an $L_2$ signal」聽成「R2 signal」，「$r$ converging」聽成「our conversion」，「asymptotically stable」聽成「oscillatory stable」，「Barbalat」聽成「Barbaros」，「Lyapunov function」聽成「Leopold／valve／labor function」，「scalar」聽成「scatter」。以下正文均已依投影片與黑板還原。

> 上一集設計了適應控制器 $\tau = Y^T\hat\theta + kr$、$\dot{\hat\theta} = \Gamma Yr$，得到 $\dot{V} = -kr^2$（NSD）。這一集補完兩件事：**怎麼實作**（$\hat\theta$ 要線上積分），以及**怎麼證明**（signal chasing 逐一確認所有訊號有界，再用 Barbalat 引理證明 $r \to 0$）。最後說明：換一個系統，只要改 $Y$ 和 $\theta$，後面的步驟都一樣。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 適應控制器怎麼實作](#1-適應控制器怎麼實作)
  - [1.1 每一項都要算得出來](#11-每一項都要算得出來)
  - [1.2 方塊圖](#12-方塊圖)
- [2. Signal chasing：所有訊號都有界](#2-signal-chasing所有訊號都有界)
  - [2.1 為什麼一定要檢查？](#21-為什麼一定要檢查)
  - [2.2 逐步檢查](#22-逐步檢查)
- [3. 用 Barbalat 引理證明 $r \to 0$](#3-用-barbalat-引理證明-r-to-0)
- [4. 總結與例題：換一個系統](#4-總結與例題換一個系統)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 適應控制器的實作 | [▶ 00:00](https://youtu.be/tr_ithY888k?t=0) | — |
| Signal chasing | [▶ 06:00](https://youtu.be/tr_ithY888k?t=360) | — |
| Barbalat 引理證明 $r \to 0$ | [▶ 13:13](https://youtu.be/tr_ithY888k?t=793) | `Khalil` §8.3 Lemma 8.2（p. 323） |
| 總結與例題 $m\ddot{q} = \tau$ | [▶ 16:05](https://youtu.be/tr_ithY888k?t=965) | — |

---

## 1. 適應控制器怎麼實作

### 1.1 每一項都要算得出來

[▶ 00:00](https://youtu.be/tr_ithY888k?t=0) 系統是 $m\ddot{q} + mgl\sin\left(q\right) = \tau$，$m, l$ 未知。控制器與更新律（[第 16 集](16-high-frequency-and-adaptive-tracking-for-euler-lagrange.md)）：

$$
\tau = Y^T\hat\theta + kr, \qquad \dot{\hat\theta} = \Gamma Yr, \qquad
Y^T = \begin{bmatrix} \ddot{q}_d + \alpha\dot{e} & g\sin\left(q\right) \end{bmatrix}
$$

| 訊號 | 怎麼得到 |
|---|---|
| $e, \dot{e}$ | 量測 $q, \dot{q}$，減去已知的 $q_d, \dot{q}_d$ |
| $r = \dot{e} + \alpha e$ | 由 $e, \dot{e}$ 計算 |
| $Y$（**迴歸矩陣**，regression matrix） | 由 $\ddot{q}_d, \dot{e}, q$ 計算，全部已知 |
| $k, \alpha, \Gamma$ | 使用者選的增益 |
| $\hat\theta$ | **線上積分**更新律 |

[▶ 02:14](https://youtu.be/tr_ithY888k?t=134) 更新律只給 $\dot{\hat\theta}$，所以要多做一步積分：

$$
\hat\theta\left(t\right) = \hat\theta\left(0\right) + \int_0^t\Gamma Y\left(\tau'\right)r\left(\tau'\right)d\tau'
$$

初始值 $\hat\theta\left(0\right)$ 由使用者決定。

【口頭】這個規則是在「學習」真正的參數，但最後**不一定會收斂到真值**。

### 1.2 方塊圖

[▶ 03:18](https://youtu.be/tr_ithY888k?t=198)

```text
 q_d ──►( − )──► 算 e, ė, r ──► 控制器 τ = Yᵀθ̂ + kr ──► 系統 ──┬──► q, q̇
          ▲           │                  ▲                        │
          │           └──► ∫ ΓYr dt ─────┘ θ̂                     │
          └───────────────────────────────────────────────────────┘
```

【口頭】[▶ 05:29](https://youtu.be/tr_ithY888k?t=329) 和強健控制的差別：

- 強健控制只有回授項，例如 $kr + k_2r$，但要先知道不確定性的上界。
- 適應控制多了前饋項 $Y^T\hat\theta$，內容隨更新律改變。

---

## 2. Signal chasing：所有訊號都有界

### 2.1 為什麼一定要檢查？

[▶ 08:01](https://youtu.be/tr_ithY888k?t=481) 控制器裡的每個訊號都必須有界。馬達不可能輸出無限大的力矩。

最讓人擔心的是 $\hat\theta$，因為它是**積分**出來的。積分一直累積，會不會變成無限大？被積分的 $\Gamma Yr$ 隨時間變化，光看式子看不出來。**答案要從 $V$ 來找。**

> 以下**不是逐字稿內容**，是補充的：老師說「如果一直積分正的東西，最後會變成無限大」（[▶ 07:31](https://youtu.be/tr_ithY888k?t=451)）。這是在說明風險，不是定理。例如 $\int_0^\infty e^{-t}dt = 1$，被積函數一直是正的，積分仍然有限。

### 2.2 逐步檢查

[▶ 06:31](https://youtu.be/tr_ithY888k?t=391) 起點是上一集的兩個結果：

$$
V = \frac{1}{2}mr^2 + \frac{1}{2}\tilde\theta^T\Gamma^{-1}\tilde\theta \ \text{（PD）}, \qquad \dot{V} = -kr^2 \le 0
$$

$V$ 不會增加，所以 $V\left(t\right) \le V\left(0\right)$。接著一個推一個：

| 步驟 | 結論 | 理由 |
|---|---|---|
| 1 | $r, \tilde\theta \in L_\infty$ | $V$ 有界，且 $V$ 是 $r, \tilde\theta$ 的 PD 函數 |
| 2 | $\hat\theta \in L_\infty$ | $\hat\theta = \theta - \tilde\theta$，$\theta$ 是常數 |
| 3 | $e, \dot{e} \in L_\infty$ | $r \in L_\infty$，用濾波追蹤誤差的性質（[第 14 集](14-euler-lagrange-tracking-control-with-exact-model-knowledge.md) §3.3） |
| 4 | $q \in L_\infty$ | $q = q_d - e$，$q_d$ 由使用者選，有界 |
| 5 | $Y \in L_\infty$ | $Y$ 由 $q, \dot{e}, \ddot{q}_d$ 組成，三者都有界 |
| 6 | $\tau \in L_\infty$ | $\tau = Y^T\hat\theta + kr$，每一項都有界 |

步驟 2 就回答了上面的疑問：**不管積分多久，$\hat\theta$ 都有界。**

> ⚠️ 黑板更正：黑板（影格 `17/00705.jpg`）由 $\dot{e} \in L_\infty$ 寫出「$\dot{e}$ is U.C.」。應為「**$e$** is U.C.」：導數有界，代表**原函數**一致連續。

【口頭】[▶ 12:10](https://youtu.be/tr_ithY888k?t=730) 這就是 Lyapunov 分析厲害的地方。系統是非線性的，解不出來；但只用紙和筆，就能向別人證明控制輸入不會變成無限大。

---

## 3. 用 Barbalat 引理證明 $r \to 0$

[▶ 13:13](https://youtu.be/tr_ithY888k?t=793) 還要證明 $r \to 0$。Barbalat 引理需要兩件事：$r$ 一致連續，而且 $r \in L_2$。

**(a) $r$ 一致連續**：把控制器代入誤差動態，得到閉迴路誤差系統（黑板記作 CLES）：

$$
m\dot{r} = Y^T\theta - \tau = Y^T\tilde\theta - kr
$$

右邊每一項都有界，$m$ 是正的常數，所以 $\dot{r} \in L_\infty$，因此 $r$ 一致連續。

**(b) $r \in L_2$**（[▶ 14:15](https://youtu.be/tr_ithY888k?t=855)）：對 $\dot{V} = -kr^2$ 積分：

$$
V\left(t\right) - V\left(0\right) = -k\int_0^tr^2\left(\tau'\right)d\tau'
\quad\Longrightarrow\quad
\int_0^tr^2\left(\tau'\right)d\tau' = \frac{V\left(0\right) - V\left(t\right)}{k} \le \frac{V\left(0\right)}{k}
$$

$V\left(t\right)$ 永遠在 $0$ 和 $V\left(0\right)$ 之間，所以右邊有限，$r \in L_2$。

**結論**（[▶ 15:32](https://youtu.be/tr_ithY888k?t=932)）：

$$
r \to 0 \quad\Longrightarrow\quad e, \dot{e} \to 0
$$

> 【課本補充】`Khalil` Lemma 8.2（p. 323）的敘述是對一般函數 $\phi$：$\phi$ 一致連續，且 $\int_0^t\phi\,d\tau$ 有有限極限，則 $\phi \to 0$。這裡取 $\phi = r^2$：$\frac{d}{dt}r^2 = 2r\dot{r}$ 有界，所以 $r^2$ 一致連續。

---

## 4. 總結與例題：換一個系統

[▶ 16:05](https://youtu.be/tr_ithY888k?t=965) 投影片總結（影格 `17/01005.jpg`）：

| | 控制器 | $V$ | 結果（投影片） |
|---|---|---|---|
| 適應 | $\tau = Y^T\hat\theta + kr$ | $\frac{1}{2}mr^2 + \frac{1}{2}\tilde\theta^T\Gamma^{-1}\tilde\theta$ | GAS |
| 強健（高增益） | $\tau = kr + V_R$ | $\frac{1}{2}mr^2 + \frac{1}{2}me^2$ | UUB |

> ⚠️ 投影片更正：
> 1. 強健控制的 $V$，第二項應為 $\frac{1}{2}\alpha^2me^2$，這裡漏了 $\alpha^2$（見[第 15 集](15-robust-tracking-high-gain-for-euler-lagrange.md) §2.2；$\alpha = 1$ 時才相同）。
> 2. 適應控制寫 GAS。嚴格說，本集證明的是 $r, e, \dot{e} \to 0$，加上 $\tilde\theta$ 有界，並**沒有證明 $\tilde\theta \to 0$**。所以較準確的說法是「全域漸近**追蹤**」。

**例題：$m\ddot{q} = \tau$**（沒有重力項，$m$ 未知）（[▶ 17:40](https://youtu.be/tr_ithY888k?t=1060)）

【Q&A】老師在投影片上直接刪掉 $mgl\sin\left(q\right)$ 相關的部分，其他照舊：

$$
Y = \ddot{q}_d + \alpha\dot{e}, \qquad \theta = m
$$

這時 $\theta$ 是純量，$\Gamma^{-1}$ 就是 $1/\gamma$：

$$
V = \frac{1}{2}mr^2 + \frac{1}{2\gamma}\tilde\theta^2, \qquad \tau = Y\hat\theta + kr, \qquad \dot{\hat\theta} = \gamma Yr
$$

$\dot{V} = -kr^2$，還是 NSD，所以一樣要做 signal chasing 和 Barbalat。

【口頭】[▶ 18:43](https://youtu.be/tr_ithY888k?t=1123) **換系統時，只要想辦法把 $\dot{V}$ 整理成 $r\left(Y^T\theta - \tau\right)$ 的樣子，後面的步驟全部一樣。** 這是適應控制的通用形式。

---

## 5. 一頁速查表

### 適應追蹤控制的標準流程

| 步驟 | 做什麼 | 關鍵一步 |
|---|---|---|
| 1 | $V = \frac{1}{2}mr^2 + \frac{1}{2}\tilde\theta^T\Gamma^{-1}\tilde\theta$ | 追蹤誤差和估計誤差都放進去 |
| 2 | 整理成 $\dot{V} = r\left(Y^T\theta - \tau\right) - \tilde\theta^T\Gamma^{-1}\dot{\hat\theta}$ | 已知放 $Y$，未知放 $\theta$ |
| 3 | $\tau = Y^T\hat\theta + kr$，$\dot{\hat\theta} = \Gamma Yr$ | 讓 $\tilde\theta$ 的項互相抵消 |
| 4 | $\dot{V} = -kr^2$ | NSD，還沒結束 |
| 5 | Signal chasing | $V \to r, \tilde\theta \to \hat\theta \to e, \dot{e} \to q \to Y \to \tau$ 依序有界 |
| 6 | Barbalat | $\dot{r}$ 有界（$r$ 一致連續）＋ $r \in L_2$ → $r \to 0$ |

### 常見錯誤

| 錯誤 | 正確 |
|---|---|
| $\dot{V}$ 是 NSD，就說漸近穩定 | NSD 只有穩定，要再用 Barbalat |
| $\dot{e}$ 有界，所以 $\dot{e}$ 一致連續 | 是 $e$ 一致連續 |
| $r \to 0$，所以 $\hat\theta \to \theta$ | 不一定 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 標準流程（$Y^T\theta$、更新律、signal chasing、Barbalat） | 之後所有適應控制設計 |
| 作業：實作適應與強健控制，畫出 $r$ 和 $\tau$ | 老師在 [▶ 16:05](https://youtu.be/tr_ithY888k?t=965) 提到 |

---

## 附：本集一句話總結

> **適應控制的 $\hat\theta$ 要線上積分；從 $V$ 有界開始，一路推到 $\tau$ 有界，再用 Barbalat 引理證明 $r \to 0$。換系統只要重寫 $Y$ 和 $\theta$。**

---

*筆記依據程登湖教授「非線性控制系統」Lec17 第九週 (3/3) 錄影逐字稿（whisper large-v3-turbo，20:02）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §8.3 整理。*
