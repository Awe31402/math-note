---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 22
lecture: Lec22（第十三週）
date: Week 13
video: https://youtu.be/6WNJH5sqtuU
notes: 本集以投影片與黑板為主；第 23 集開頭（version 3 投影片）重新校正本集第二層展開式，兩集已互相核對
---

# 第 22 集 · 第十三週：適應反步法（Adaptive Backstepping） [▶ 影片](https://youtu.be/6WNJH5sqtuU)

← 上一集：[21](21-backstepping-robust-control-with-disturbance.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[23](23-adaptive-backstepping-recap-and-dcal-output-feedback.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 22 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（10:46，whisper large-v3-turbo，英語為主）＋ 影片投影片／黑板畫面核對 ＋ 參照第 23 集開頭（version 3）投影片校正
> **標記說明**：
> - `【口頭】` 講者口頭補充，投影片沒有
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Barbalat's lemma」聽成「Barbara's lemma」，「adaptive law／update law」聽成「update load／adaptive those」，「$\hat{\theta}$」聽成「theta height」，「closed-loop」聽成「cross-through」，「open-loop」聽成「open-tooth」，「Lyapunov function」聽成「double function」，「$\dot{x}_{2d}$」聽成「S2D dot」，「$Y_2$ and $\theta_2$」聽成「y2 and c.2」，「function of time」聽成「function of pi」，「tracking error」聽成「circuit area」，「obtain」聽成「append／attempt」。結尾 10:35 處為音樂／雜訊幻聽。以下正文均已依投影片與黑板還原。

> 上一集用高增益強健反步法壓制干擾，只能做到 UUB。當系統的不確定性是**未知常數參數**（$a, b, c$）且出現在不同層時，可以改用**適應反步法**：先在第一層做線性參數化 $Y^T\theta$ 並設計含估計值 $\hat{\theta}$ 的虛擬控制器 $x_{2d}$；進到第二層求 $\dot{x}_{2d}$ 時，不只第二層自己冒出新的未知常數（$a^2$），連展開 $\dot{x}_1$ 也會把第一層的未知常數再次帶進來，同時還多出 $\dot{Y}^T\hat{\theta} + Y^T\dot{\hat{\theta}}$。因此必須做**第二次線性參數化** $Y_2^T\theta_2$、引入兩套適應更新律 $\dot{\hat{\theta}}$ 與 $\dot{\hat{\theta}}_2$，並在實體控制律 $u$ 中補償 $Y^T\dot{\hat{\theta}}$，最後得到 $\dot{V} = -ke^2 - k\eta^2$（NSD），再靠 Barbalat 引理證明漸近追蹤 $e \to 0$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 系統模型與控制目標](#1-系統模型與控制目標)
- [2. System 1：第一次線性參數化與虛擬控制 $x_{2d}$](#2-system-1第一次線性參數化與虛擬控制-x_2d)
- [3. System 2：對 $x_{2d}$ 求導與第二次線性參數化](#3-system-2對-x_2d-求導與第二次線性參數化)
  - [3.1 展開 $\dot{x}_{2d}$：為何會再冒出未知常數？](#31-展開-dotx_2d為何會再冒出未知常數)
  - [3.2 重新分組 $Y_2^T\theta_2 + \omega_2$ 與實體控制器 $u$](#32-重新分組-y_2ttheta_2--omega_2-與實體控制器-u)
- [4. Lyapunov 穩定性與兩套適應更新律](#4-lyapunov-穩定性與兩套適應更新律)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 含未知常數參數的二階串級系統 | [▶ 00:00](https://youtu.be/6WNJH5sqtuU?t=0) | — |
| System 1：線性參數化 $Y^T\theta$ 與虛擬控制 $x_{2d}$ | [▶ 00:31](https://youtu.be/6WNJH5sqtuU?t=31) | — |
| System 2：展開 $\dot{x}_{2d}$、二度分組 $Y_2^T\theta_2$ 與實體控制 $u$ | [▶ 03:39](https://youtu.be/6WNJH5sqtuU?t=219) | — |
| 複合 $V$、兩套適應更新律與 Barbalat 結論 | [▶ 06:41](https://youtu.be/6WNJH5sqtuU?t=401) | `Khalil` §8.3 Lemma 8.2（p. 323） |
| 微分陷阱總結（$\dot{x}_1$、$\dot{\hat{\theta}}$、$\dot{Y}$） | [▶ 07:42](https://youtu.be/6WNJH5sqtuU?t=462) | — |

---

## 1. 系統模型與控制目標

[▶ 00:00](https://youtu.be/6WNJH5sqtuU?t=0) 考慮兩層皆含**未知常數** $a, b, c$ 的二階非線性串級系統（影格 `22/00030.jpg`）：

$$
\begin{cases}
\dot{x}_1 = a\cos^2\left(t\right) + \left(b + c\right)\left(\sin^2\left(t\right) + x_1\right) + x_1^2 + x_2 \\
\dot{x}_2 = a^2\cos\left(x_1\right) + u
\end{cases}
$$

- **未知參數**：$a, b, c$ 為未知常數。
- **可量測狀態**：$x_1, x_2$ 皆可量測。
- **控制目標（追蹤問題）**：給定期望軌跡 $x_{1d}\left(t\right)$（已知且具足夠階有界導數），定義追蹤誤差
  $$
  e \triangleq x_1 - x_{1d}
  $$
  設計實體控制輸入 $u$，使 $e \to 0$ as $t \to \infty$。

---

## 2. System 1：第一次線性參數化與虛擬控制 $x_{2d}$

[▶ 00:31](https://youtu.be/6WNJH5sqtuU?t=31) 寫出追蹤誤差的開迴路動態，加減虛擬控制器 $x_{2d}$，並定義第二層追蹤誤差 $\eta \triangleq x_2 - x_{2d}$（影格 `22/00180.jpg`、`22/00215.jpg`）：

$$
\begin{aligned}
\dot{e} &= \dot{x}_1 - \dot{x}_{1d} \\
&= \underbrace{a\cos^2\left(t\right) + \left(b + c\right)\left(\sin^2\left(t\right) + x_1\right)}_{Y^T\theta} + x_1^2 + \underbrace{\left(x_2 - x_{2d}\right)}_{\eta} + x_{2d} - \dot{x}_{1d} \\
&= Y^T\theta + x_1^2 + \eta + x_{2d} - \dot{x}_{1d}
\end{aligned}
$$

其中把已知函數與未知常數拆成**線性參數化**（linear parameterization）：

$$
Y^T = \begin{bmatrix} \cos^2\left(t\right) & \sin^2\left(t\right) + x_1 \end{bmatrix}, \qquad
\theta = \begin{bmatrix} a \\ b + c \end{bmatrix}
$$

- $Y$ 稱為**迴歸矩陣（regression matrix）**，完全已知且可量測。
- 【口頭】[▶ 02:02](https://youtu.be/6WNJH5sqtuU?t=122) **為什麼可以把 $b + c$ 合併成單一未知常數？** 因為適應控制的目標只是讓追蹤誤差 $e \to 0$，本來就**不保證參數估計值 $\hat{\theta}$ 會收斂到真值 $\theta$**（影格 `22/00180.jpg` 紅字畫叉：$\hat{\theta} \to \theta\ \times$，$e \to 0\ \bigcirc$），我們不在乎 $b$ 和 $c$ 各自是多少。

設計**虛擬控制器 $x_{2d}$**（影格 `22/00215.jpg`）：

$$
\boxed{x_{2d} = -Y^T\hat{\theta} - x_1^2 + \dot{x}_{1d} - ke}
$$

| 項 | 功能 |
|---|---|
| $-Y^T\hat{\theta}$ | 適應項：用估計值 $\hat{\theta}$ 補償未知參數項 $Y^T\theta$ |
| $-x_1^2$ | 非線性補償項：直接消去 $+x_1^2$ |
| $+\dot{x}_{1d}$ | 前饋項：消去 $-\dot{x}_{1d}$ |
| $-ke$ | 回授項：產生 $-ke^2$ |

定義參數估計誤差 $\tilde{\theta} \triangleq \theta - \hat{\theta}$，代入得 **CLES 1**（影格 `22/00330.jpg`）：

$$
\boxed{\dot{e} = Y^T\tilde{\theta} + \eta - ke}
$$

---

## 3. System 2：對 $x_{2d}$ 求導與第二次線性參數化

### 3.1 展開 $\dot{x}_{2d}$：為何會再冒出未知常數？

[▶ 03:39](https://youtu.be/6WNJH5sqtuU?t=219) 進到第二層，目標是讓 $\eta = x_2 - x_{2d} \to 0$（影格 `22/00255.jpg`、`22/00405.jpg`）：

$$
\dot{\eta} = \dot{x}_2 - \dot{x}_{2d} = a^2\cos\left(x_1\right) + u - \frac{d}{dt}\left(-Y^T\hat{\theta} - x_1^2 + \dot{x}_{1d} - ke\right)
$$

[▶ 07:42](https://youtu.be/6WNJH5sqtuU?t=462) 老師指出這一步是適應反步法最繁瑣也最容易出錯的地方，展開 $-\dot{x}_{2d}$ 時有三個陷阱要同時小心：

1. **對 $Y^T\left(t, x_1\right)\hat{\theta}\left(t\right)$ 求導要用乘法規則＋連鎖律**：因為 $Y$ 同時是時間 $t$ 與狀態 $x_1$ 的函數（例如 $\cos^2\left(t\right)$ 對 $t$ 微分得 $-2\cos\left(t\right)\sin\left(t\right)$），而 $\hat{\theta}$ 也隨時間更新，因此
   $$
   \frac{d}{dt}\left(Y^T\hat{\theta}\right) = \left(\frac{\partial Y^T}{\partial x_1}\dot{x}_1 + \frac{\partial Y^T}{\partial t}\right)\hat{\theta} + Y^T\dot{\hat{\theta}}
   $$
   其中的 $Y^T\dot{\hat{\theta}}$ 是已知訊號（因為更新律 $\dot{\hat{\theta}}$ 是我們自己設計的），必須在控制律 $u$ 中加以補償。
2. **凡是對 $x_1$ 求導（來自 $Y^T\hat{\theta}$、$x_1^2$ 與 $ke$）都會乘上 $\dot{x}_1$**：而 $\dot{x}_1$ 裡**再次含有未知常數 $a$ 與 $b + c$**，不能當成已知量直接寫進 $u$！
3. **$\dot{x}_2$ 本身帶有新的未知常數 $a^2$**：原本的 $\theta$ 裡沒有 $a^2$，必須擴充成新的未知參數向量 $\theta_2$。

把 $-\dot{x}_{2d}$ 完整展開（並參照第 23 集 version 3 投影片 `23/00255.jpg`、`23/00330.jpg` 校正）：

$$
\begin{aligned}
\dot{\eta} &= a^2\cos\left(x_1\right) + \left(\frac{\partial Y^T}{\partial x_1}\hat{\theta} + 2x_1 + k\right)\dot{x}_1 + \frac{\partial Y^T}{\partial t}\hat{\theta} + Y^T\dot{\hat{\theta}} - \ddot{x}_{1d} - k\dot{x}_{1d} + u
\end{aligned}
$$

### 3.2 重新分組 $Y_2^T\theta_2 + \omega_2$ 與實體控制器 $u$

令 $\dot{x}_1$ 前面的已知係數為純量 $\omega$：

$$
\omega \triangleq \frac{\partial Y^T}{\partial x_1}\hat{\theta} + 2x_1 + k
$$

把 $\dot{x}_1 = a\cos^2\left(t\right) + \left(b + c\right)\left(\sin^2\left(t\right) + x_1\right) + x_1^2 + x_2$ 代入，把所有**未知常數**收集到 $\theta_2$、所有**已知可算項**收集到 $\omega_2$（另保留 $Y^T\dot{\hat{\theta}}$ 單獨寫出以對應控制律 $u$）：

$$
\dot{\eta} = Y_2^T\theta_2 + \omega_2 + Y^T\dot{\hat{\theta}} + u
$$

其中（修正後）：

$$
Y_2^T = \begin{bmatrix} \cos\left(x_1\right) & \cos^2\left(t\right)\omega & \left(\sin^2\left(t\right) + x_1\right)\omega \end{bmatrix}, \qquad
\theta_2 = \begin{bmatrix} a^2 \\ a \\ b + c \end{bmatrix}
$$

$$
\omega_2 = \omega\left(x_1^2 + x_2\right) + \frac{\partial Y^T}{\partial t}\hat{\theta} - \ddot{x}_{1d} - k\dot{x}_{1d}
$$

接著設計**實體控制器 $u$**（[▶ 06:41](https://youtu.be/6WNJH5sqtuU?t=401)，影格 `22/00420.jpg`）：

$$
\boxed{u = -Y_2^T\hat{\theta}_2 - \omega_2 - Y^T\dot{\hat{\theta}} - k\eta - e}
$$

| 項 | 功能 |
|---|---|
| $-Y_2^T\hat{\theta}_2$ | 第二層適應項：與 $Y_2^T\theta_2$ 合併成 $Y_2^T\tilde{\theta}_2$（$\tilde{\theta}_2 \triangleq \theta_2 - \hat{\theta}_2$） |
| $-\omega_2 - Y^T\dot{\hat{\theta}}$ | 已知非線性與前饋項補償（含 $\dot{\hat{\theta}}$ 帶出的項） |
| $-k\eta$ | 回授項：產生 $-k\eta^2$ |
| $-e$ | 交叉項：乘上 $\eta$ 後抵消 System 1 留在 $\dot{V}$ 中的 $+e\eta$ |

代入得 **CLES 2**：

$$
\boxed{\dot{\eta} = Y_2^T\tilde{\theta}_2 - k\eta - e}
$$

> ⚠️ **本集投影片多處筆誤更正**（影格 `22/00405.jpg`、`22/00445.jpg`，並已與第 23 集開頭 version 3 投影片 `23/00180–00330.jpg` 交叉比對）：
> 1. **`Y_2^T` 三處錯誤（`22/00405.jpg`）**：投影片寫成 $Y_2^T = \left[\cos\left(x_1\right),\ -\cos^3\left(t\right)\omega_2,\ -\left(\sin^2\left(t\right)+x_1\right)\omega_2\right]$。正確應修正三處：(a) 第 2、3 分量皆為**正號**（非負號）；(b) 乘上的係數是 $\omega = \frac{\partial Y^T}{\partial x_1}\hat{\theta} + 2x_1 + k$（非整個 $\omega_2$）；(c) 第 2 分量應為 **$\cos^2\left(t\right)$**（對應 $\dot{x}_1$ 原式，老師在 [▶ 09:23](https://youtu.be/6WNJH5sqtuU?t=563) 口頭亦說是 $\cos^2\left(t\right)$）。
> 2. **漏寫 $+Y^T\dot{\hat{\theta}}$（`22/00405.jpg`）**：展開 $\dot{\eta}$ 時漏寫了由 $\frac{d}{dt}\left(Y^T\hat{\theta}\right)$ 產生的 $+Y^T\dot{\hat{\theta}}$，但下一頁 `22/00420.jpg` 的 $u$ 中確實放了 $-Y^T\dot{\hat{\theta}}$ 來抵消它。（老師於[第 23 集](23-adaptive-backstepping-recap-and-dcal-output-feedback.md) §1 專門出 version 3 投影片補上此項並修正正負號，惟第 23 集投影片又把 $Y_1^T\dot{\hat{\theta}}_1$ 重複寫進 $\omega_2$ 兩次，該集筆記已修正。）
> 3. **CLES 2 漏下標 `2`（`22/00445.jpg`）**：投影片將 $Y_2^T\tilde{\theta}_2$ 漏印下標成 $Y_2^T\tilde{\theta}$。

---

## 4. Lyapunov 穩定性與兩套適應更新律

[▶ 06:41](https://youtu.be/6WNJH5sqtuU?t=401) 選複合 Lyapunov 函數，把兩層誤差（$e, \eta$）與兩套參數估計誤差（$\tilde{\theta}, \tilde{\theta}_2$）全部放進去（影格 `22/00445.jpg`）：

$$
V\left(e, \eta, \tilde{\theta}, \tilde{\theta}_2\right) = \frac{1}{2}e^2 + \frac{1}{2}\eta^2 + \frac{1}{2}\tilde{\theta}^T\Gamma^{-1}\tilde{\theta} + \frac{1}{2}\tilde{\theta}_2^T\Gamma_2^{-1}\tilde{\theta}_2
$$

其中 $\Gamma \in \mathbb{R}^{2\times 2}$、$\Gamma_2 \in \mathbb{R}^{3\times 3}$ 皆為正定對稱（通常取對角正數）常數增益矩陣。因為 $\theta, \theta_2$ 皆為常數，有 $\dot{\tilde{\theta}} = -\dot{\hat{\theta}}$、$\dot{\tilde{\theta}}_2 = -\dot{\hat{\theta}}_2$。求導並代入 CLES 1 與 CLES 2：

$$
\begin{aligned}
\dot{V} &= e\left(Y^T\tilde{\theta} + \eta - ke\right) + \eta\left(Y_2^T\tilde{\theta}_2 - k\eta - e\right) - \tilde{\theta}^T\Gamma^{-1}\dot{\hat{\theta}} - \tilde{\theta}_2^T\Gamma_2^{-1}\dot{\hat{\theta}}_2 \\
&= -ke^2 - k\eta^2 + \underbrace{e\eta - \eta e}_{= 0} + \tilde{\theta}^T\left(Ye - \Gamma^{-1}\dot{\hat{\theta}}\right) + \tilde{\theta}_2^T\left(Y_2\eta - \Gamma_2^{-1}\dot{\hat{\theta}}_2\right)
\end{aligned}
$$

為了讓兩組估計誤差項完全抵消，設計**兩套適應更新律**：

$$
\boxed{\dot{\hat{\theta}} = \Gamma Y e, \qquad \dot{\hat{\theta}}_2 = \Gamma_2 Y_2 \eta}
$$

代入即得：

$$
\dot{V} = -ke^2 - k\eta^2 \le 0 \quad \text{（NSD）}
$$

- 由於 $\dot{V}$ 裡沒有 $\tilde{\theta}, \tilde{\theta}_2$，只能判定為 **NSD**（負半定）。
- 由 $V$ 有界 $\Rightarrow e, \eta, \tilde{\theta}, \tilde{\theta}_2 \in L_\infty$，搭配 signal chasing 與 **Barbalat 引理**（`Khalil` Lemma 8.2，p. 323），可證 $e \to 0$ 且 $\eta \to 0$（但 $\hat{\theta}, \hat{\theta}_2$ 不一定收斂到真值 $\theta, \theta_2$）。

> ⚠️ **投影片轉置筆誤更正**（影格 `22/00445.jpg`）：投影片最底行方框寫成「$\dot{\hat{\theta}} = \Gamma Y^T e,\ \dot{\hat{\theta}}_2 = \Gamma_2 Y_2^T \eta$」。但 $Y^T$ 是 $1 \times 2$ 列向量、$Y_2^T$ 是 $1 \times 3$ 列向量，無法直接右乘在 $\Gamma \in \mathbb{R}^{2\times 2}$ 與 $\Gamma_2 \in \mathbb{R}^{3\times 3}$ 後面；正確應為行向量 **$Y$** 與 **$Y_2$**（即 $\dot{\hat{\theta}} = \Gamma Y e$、$\dot{\hat{\theta}}_2 = \Gamma_2 Y_2 \eta$，與第 16–17 集的 $\dot{\hat{\theta}} = \Gamma Y r$ 完全一致）。

> 以下**不是逐字稿內容**，是推論的：
> 1. **過度參數化（Overparameterization）**：系統裡原本只有 3 個獨立未知常數（$a, b, c$），但在這裡用了兩套估計器 $\hat{\theta} \in \mathbb{R}^2$ 與 $\hat{\theta}_2 \in \mathbb{R}^3$（共 5 個積分器），把 $a$ 和 $b + c$ 分開估了兩次，也把 $a^2$ 當成獨立常數。這種做法稱為過度參數化——好處是每層設計完全模組化、不用改寫上一層更新律；缺點是增加了估計器維度（進階教材如 Krstić 等人會用「調整函數 tuning functions」把重複估計壓回單一估計器）。
> 2. **因果順序檢查**：實作 $u$ 時用到了 $\dot{\hat{\theta}}$，它本身由 $\dot{\hat{\theta}} = \Gamma Y e$ 給出，只依賴可量測的 $x_1$ 與已知的 $t, x_{1d}$，**不會依賴 $u$ 本身**，因此完全沒有代數迴圈（algebraic loop），可以直接線上計算。

---

## 5. 一頁速查表

| 步驟 | 關鍵式子（修正版） | 重點 |
|---|---|---|
| 系統模型 | $\dot{x}_1 = a\cos^2\left(t\right) + \left(b+c\right)\left(\sin^2\left(t\right)+x_1\right) + x_1^2 + x_2$，$\dot{x}_2 = a^2\cos\left(x_1\right) + u$ | 兩層皆有未知常數 $a, b, c$ |
| 第一層參數化 | $Y^T = \left[\cos^2\left(t\right),\ \sin^2\left(t\right)+x_1\right]$，$\theta = \left[a,\ b+c\right]^T$ | $b+c$ 可合併，只求 $e \to 0$ |
| 虛擬控制 $x_{2d}$ | $x_{2d} = -Y^T\hat{\theta} - x_1^2 + \dot{x}_{1d} - ke$ | CLES 1：$\dot{e} = Y^T\tilde{\theta} + \eta - ke$ |
| 第二層求導陷阱 | $\frac{d}{dt}\left(Y^T\hat{\theta}\right) = \dot{Y}^T\hat{\theta} + Y^T\dot{\hat{\theta}}$，且 $\dot{x}_1$ 再次帶入未知常數 | 須重新分組出 $Y_2^T\theta_2 + \omega_2 + Y^T\dot{\hat{\theta}}$ |
| 第二層參數化 | $\theta_2 = \left[a^2,\ a,\ b+c\right]^T$，$\omega = \frac{\partial Y^T}{\partial x_1}\hat{\theta} + 2x_1 + k$ | $Y_2^T = \left[\cos\left(x_1\right),\ \cos^2\left(t\right)\omega,\ \left(\sin^2\left(t\right)+x_1\right)\omega\right]$ |
| 實體控制器 $u$ | $u = -Y_2^T\hat{\theta}_2 - \omega_2 - Y^T\dot{\hat{\theta}} - k\eta - e$ | 含適應、已知補償、$\dot{\hat{\theta}}$ 補償、回授與交叉項 |
| 兩套更新律 | $\dot{\hat{\theta}} = \Gamma Y e$，$\dot{\hat{\theta}}_2 = \Gamma_2 Y_2 \eta$ | $\dot{V} = -ke^2 - k\eta^2$（NSD）$\xrightarrow{\text{Barbalat}} e, \eta \to 0$ |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 本集第二層展開式與 $Y_2^T, \omega_2$ 修正 | [第 23 集](23-adaptive-backstepping-recap-and-dcal-output-feedback.md) §1：老師在下一堂課開頭用 version 3 投影片重走並修正本集推導 |
| 適應控制（量測 $q, \dot{q}$） | [第 23 集](23-adaptive-backstepping-recap-and-dcal-output-feedback.md) 後半與第 24 集：進入 **DCAL**（速度不可量測時的輸出回授適應控制） |

---

## 附：本集一句話總結

> **適應反步法在每一層都要把未知常數拆成「已知迴歸矩陣 × 未知常數」；進入下一層對虛擬控制器求導時，前層未知參數會透過 $\dot{x}_1$ 再次冒出來，因此必須重新分組出第二套 $Y_2^T\theta_2$ 與更新律，並把前層的 $Y^T\dot{\hat{\theta}}$ 一起在 $u$ 中補償。**

---

*筆記依據程登湖教授「非線性控制系統」Lec22 第十三週錄影逐字稿（whisper large-v3-turbo，10:46）、影片投影片／黑板畫面與第 23 集開頭 version 3 校正畫面整理。*
