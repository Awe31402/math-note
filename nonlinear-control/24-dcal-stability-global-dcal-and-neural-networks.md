---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 24
lecture: Lec24（第十四週）
date: Week 14
video: https://youtu.be/f8L1cTeFyuI
notes: 講義 `DCAL(v2).pdf`（5 頁）、`DCAL Global stability.pdf`（4 頁）；論文 `ANN Lewis.pdf`（p. 207，Eqs. 1–7）
---

# 第 24 集 · 第十四週：DCAL 穩定性分析、全域版 DCAL 與類神經網路入門 [▶ 影片](https://youtu.be/f8L1cTeFyuI)

← 上一集：[23](23-adaptive-backstepping-recap-and-dcal-output-feedback.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[25](25-neural-network-matrix-form-and-nn-control.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 24 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（57:06，whisper large-v3-turbo，英語為主）＋ 影片講義／黑板畫面核對
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `⚠️ 投影片更正`、`⚠️ 黑板更正` 講義或黑板的筆誤；寫出原文與修正
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「open-loop」聽成「open load／open root」，「$Y_d$」聽成「YBC」，「switching property」聽成「solution property／3G property／three-train properties」，「closed-loop」聽成「close two／cross-off／causal」，「$\hat{\theta}$」聽成「theta head／head dot」，「$\tilde{\theta}$」聽成「theta layer」，「integration by parts」聽成「integration by part」，「$\dot{V}$」聽成「V double／VW」，「$k_n$」聽成「km／KN」，「tanh」聽成「tangent he／10he」，「DCAL」聽成「decay」，「adaptive law」聽成「adaptive low」，「Taylor series」聽成「Heider's theories／Tidal series」，「neglect」聽成「negate」，「two-force member」聽成「two-folds／force member」，「collinear」聽成「called linear」，「Frank Lewis」聽成「Frank Lurus」，「$\sigma$」聽成「S／sigma」。以下正文均已依講義與黑板還原。

> 這一集分三段。第一段把上一集的 DCAL 做完：先化簡開迴路動態、替每一項找上界，再設計控制器 $\tau = -ke_f + e + Y_d\hat{\theta}$，得到**半全域漸近追蹤**，因為增益要看初始條件來選。第二段把濾波器裡的 $e, e_f$ 換成**有界的** $\tanh\left(e\right), \tanh\left(e_f\right)$，就能升級成**全域**追蹤。第三段開新主題**類神經網路**：它能以任意小的誤差逼近非線性函數，之後會拿來代替「未知動態」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 化簡開迴路動態並找上界](#1-化簡開迴路動態並找上界)
  - [1.1 第一組：濾波器項](#11-第一組濾波器項)
  - [1.2 第二組：科氏力項](#12-第二組科氏力項)
  - [1.3 合起來的上界](#13-合起來的上界)
- [2. DCAL 控制器與半全域穩定](#2-dcal-控制器與半全域穩定)
  - [2.1 控制器與適應律](#21-控制器與適應律)
  - [2.2 適應律含有量不到的 r 怎麼辦](#22-適應律含有量不到的-r-怎麼辦)
  - [2.3 處理剩下的兩個壞項](#23-處理剩下的兩個壞項)
  - [2.4 為什麼只是半全域](#24-為什麼只是半全域)
- [3. 全域版 DCAL](#3-全域版-dcal)
  - [3.1 把濾波器換成 tanh](#31-把濾波器換成-tanh)
  - [3.2 控制器與穩定性](#32-控制器與穩定性)
- [4. 口頭補充：工具怎麼選](#4-口頭補充工具怎麼選)
- [5. 類神經網路入門](#5-類神經網路入門)
  - [5.1 為什麼線性函數不夠](#51-為什麼線性函數不夠)
  - [5.2 網路結構](#52-網路結構)
  - [5.3 矩陣形式與逼近性質](#53-矩陣形式與逼近性質)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應材料 |
|---|---|---|
| 化簡 (2) 式、逐項找上界 | [▶ 00:00](https://youtu.be/f8L1cTeFyuI?t=0) | `DCAL(v2).pdf` pp. 2–4 |
| DCAL 控制器與穩定性分析 | [▶ 13:11](https://youtu.be/f8L1cTeFyuI?t=791) | `DCAL(v2).pdf` pp. 4–5 |
| 為什麼是半全域 | [▶ 21:35](https://youtu.be/f8L1cTeFyuI?t=1295) | 黑板 |
| 全域版 DCAL | [▶ 27:41](https://youtu.be/f8L1cTeFyuI?t=1661) | `DCAL Global stability.pdf` |
| 類神經網路與函數逼近 | [▶ 35:22](https://youtu.be/f8L1cTeFyuI?t=2122) | `ANN Lewis.pdf` p. 207 |

---

## 1. 化簡開迴路動態並找上界

[▶ 00:00](https://youtu.be/f8L1cTeFyuI?t=0) 從[第 23 集](23-adaptive-backstepping-recap-and-dcal-output-feedback.md)的 (2) 式接著做。先抄下濾波器定義，後面一直用到：

$$
r = \dot{e} + e + e_f, \qquad e_f = -ke + p, \qquad \dot{p} = -\left(k + 1\right)p + \left(k^2 + 1\right)e
$$

老師在黑板上挑出 (2) 式的兩組項來處理：

- ① $m\left(q\right)\left(r - e - e_f\right) + m\left(q\right)\left(-k\dot{e} + \dot{p}\right)$
- ② $V_m\left(q, \dot{q}\right)\left(\dot{q}_d + e + e_f\right) - V_m\left(q_d, \dot{q}_d\right)\dot{q}_d$

### 1.1 第一組：濾波器項

[▶ 00:35](https://youtu.be/f8L1cTeFyuI?t=35) $\dot{e}$ 量不到，所以把 $\dot{e} = r - e - e_f$、$\dot{p}$ 的定義和 $p = e_f + ke$ 都代進去（影格 `24/00105.jpg`）：

$$
\begin{aligned}
① &= m\left(r - e - e_f\right) - mk\left(r - e - e_f\right) + m\left[-\left(k + 1\right)\left(e_f + ke\right) + \left(k^2 + 1\right)e\right] \\
&= m\left(q\right)\left(r - e_f\right) - k\,m\left(q\right)r - m\left(q\right)e_f
\end{aligned}
\tag{3}
$$

[▶ 05:46](https://youtu.be/f8L1cTeFyuI?t=346) 一長串消到只剩四項。這裡沒有取上界，純粹是代入和消去。最重要的是多出 $-k\,m\left(q\right)r$，它是一個**好項**。

### 1.2 第二組：科氏力項

[▶ 06:28](https://youtu.be/f8L1cTeFyuI?t=388) 用 $\dot{q} = \dot{q}_d - r + e + e_f$ 換掉第二個變數，再把乘的括號拆開（影格 `24/00480.jpg`、`24/00555.jpg`）：

$$
② = \underbrace{V_m\left(q, \dot{q}_d - r + e + e_f\right)\dot{q}_d}_{\text{(a)}} + \underbrace{V_m\left(q, \dot{q}_d - r + e + e_f\right)\left(e + e_f\right)}_{\text{(b)}} - V_m\left(q_d, \dot{q}_d\right)\dot{q}_d
$$

[▶ 07:06](https://youtu.be/f8L1cTeFyuI?t=426) 對 (a) 用**交換性質** $V_m\left(a, b\right)c = V_m\left(a, c\right)b$，把 $\dot{q}_d$ 換進去，再拆開：

$$
\text{(a)} = V_m\left(q, \dot{q}_d\right)\dot{q}_d + V_m\left(q, \dot{q}_d\right)\left(-r + e + e_f\right)
$$

[▶ 08:52](https://youtu.be/f8L1cTeFyuI?t=532) 這樣做的目的，是讓 $V_m\left(q, \dot{q}_d\right)\dot{q}_d$ 和 $-V_m\left(q_d, \dot{q}_d\right)\dot{q}_d$ 配成一對，只差 $q$ 和 $q_d$，就能取上界。定義

$$
\boxed{z \triangleq \begin{bmatrix}e^T & e_f^T & r^T\end{bmatrix}^T}
$$

| 項 | 上界 | 理由 |
|---|---|---|
| $V_m\left(q, \dot{q}_d\right)\dot{q}_d - V_m\left(q_d, \dot{q}_d\right)\dot{q}_d$ | $c_1\lVert z\rVert$ | 差值由 $e$ 控制 |
| $V_m\left(q, \dot{q}_d\right)\left(-r + e + e_f\right)$ | $c_2\lVert z\rVert$ | $\lVert V_m\left(q, \dot{q}_d\right)\rVert \le c_m\lVert\dot{q}_d\rVert$ 是常數（[▶ 11:17](https://youtu.be/f8L1cTeFyuI?t=677)） |
| (b) $V_m\left(q, \dot{q}_d - r + e + e_f\right)\left(e + e_f\right)$ | $c_3\lVert z\rVert + c_4\lVert z\rVert^2$ | $\dot{q}_d$ 部分給一次，$-r + e + e_f$ 部分給二次（[▶ 12:32](https://youtu.be/f8L1cTeFyuI?t=752)） |

**那個 $\lVert z\rVert^2$ 就是後面只能半全域的原因。**

### 1.3 合起來的上界

[▶ 13:48](https://youtu.be/f8L1cTeFyuI?t=828) 其餘的差值項（$m$、$G$、$F_d$）也用 $\left\|z\right\|$ 取上界，再左乘 $r^T$（影格 `24/00885.jpg`、`24/00895.jpg`）：

$$
\boxed{r^T m\dot{r} \le c_5\left|r\right|\left\|z\right\| + c_6\left|r\right|\left\|z\right\|^2 - r^T V_m\left(q, \dot{q}\right)r + r^T Y_d\theta - k\,r^T m\left(q\right)r - r^T\tau}
\tag{6}
$$

> ⚠️ 投影片更正：講義 (6) 式（影格 `24/02205.jpg`）最後一項印成 $-\tau$，應為 $-r^T\tau$。黑板上寫的是對的。

> 以下**不是逐字稿內容**，是推論的：摩擦項為什麼也能用 $\left\|z\right\|$ 當上界？因為 $F_d\dot{q} - F_d\dot{q}_d = -F_d\dot{e} = -F_d\left(r - e - e_f\right)$，三個變數都在 $z$ 裡。

---

## 2. DCAL 控制器與半全域穩定

### 2.1 控制器與適應律

[▶ 14:46](https://youtu.be/f8L1cTeFyuI?t=886) Lyapunov 函數：

$$
V = \frac{1}{2}e^T e + \frac{1}{2}e_f^T e_f + \frac{1}{2}r^T m\left(q\right)r + \frac{1}{2}\tilde{\theta}^T\Gamma^{-1}\tilde{\theta}
$$

微分後代入 (6)。其中 $\frac{1}{2}r^T\dot{m}r - r^T V_m r = 0$，由反對稱性質消掉（[▶ 15:49](https://youtu.be/f8L1cTeFyuI?t=949)）。控制器與適應律（影格 `24/00960.jpg`、`24/00985.jpg`）：

$$
\boxed{\tau = -ke_f + e + Y_d\hat{\theta}}, \qquad
\boxed{\dot{\hat{\theta}} = \Gamma Y_d^T r}
$$

| 項 | 功能 |
|---|---|
| $-ke_f$ | 回授項；也抵消 $e_f^T\dot{e}_f$ 裡的 $-ke_f^T r$ |
| $+e$ | 交叉項；抵消 $e^T\dot{e}$ 裡的 $+e^T r$ |
| $Y_d\hat{\theta}$ | 適應項；補償未知動態 |

代入後得到

$$
\dot{V} \le -e^T e - e_f^T e_f - kc_m r^T r + c_5\left|r\right|\left\|z\right\| + c_6\left|r\right|\left\|z\right\|^2
$$

> ⚠️ 投影片更正：講義的控制器印成 $Y_d^T\hat{\theta}$。依 $Y_d\theta$ 的定義，力矩裡應為 $Y_d\hat{\theta}$；轉置只出現在適應律 $\Gamma Y_d^T r$。
>
> ⚠️ 符號提醒：這裡的 $c_m$ 是 $m\left(q\right)$ 的**下界**（性質 1 的 $c_2$），和性質 4 中 $V_m$ 上界的 $c_m$ 不是同一個。

> 以下**不是逐字稿內容**，是把消去過程寫完整。由 $\dot{e}_f = -kr - e_f + e$：
> $$
> \begin{aligned}
> e^T\dot{e} + e_f^T\dot{e}_f &= e^T\left(r - e - e_f\right) + e_f^T\left(-kr - e_f + e\right) \\
> &= -e^T e - e_f^T e_f + e^T r - ke_f^T r
> \end{aligned}
> $$
> 而 $-r^T\tau = +kr^T e_f - r^T e - r^T Y_d\hat{\theta}$，剛好把後兩項消掉，剩下 $r^T Y_d\tilde{\theta}$ 交給適應律。

### 2.2 適應律含有量不到的 r 怎麼辦

[▶ 16:21](https://youtu.be/f8L1cTeFyuI?t=981) 問題來了：$r = \dot{e} + e + e_f$ 含有 $\dot{e}$，量不到，所以 $\dot{\hat{\theta}}$ 也算不出來。

[▶ 16:51](https://youtu.be/f8L1cTeFyuI?t=1011) 解法是**分部積分**：不算 $\dot{\hat{\theta}}$，直接算它的積分 $\hat{\theta}$（影格 `24/01035.jpg`）：

$$
\hat{\theta}\left(t\right) - \hat{\theta}\left(0\right) = \Gamma\left[Y_d^T\int_0^t r\,d\tau - \int_0^t\dot{Y}_d^T\left(\int_0^\tau r\,d\tau_1\right)d\tau\right]
$$

> 以下**不是逐字稿內容**，是補上最後一步：裡面的 $\int r$ 可以算，因為
> $$
> \int_0^t r\,d\tau = \int_0^t\left(\dot{e} + e + e_f\right)d\tau = e\left(t\right) - e\left(0\right) + \int_0^t\left(e + e_f\right)d\tau
> $$
> $\dot{e}$ 積分後就變成 $e$，只剩量得到的訊號。$\dot{Y}_d$ 只跟期望軌跡有關，但要用到 $\dddot{q}_d$，所以期望軌跡要夠平滑。

### 2.3 處理剩下的兩個壞項

[▶ 17:58](https://youtu.be/f8L1cTeFyuI?t=1078) 前三項是負的，但還有 $c_5\left|r\right|\left\|z\right\|$ 和 $c_6\left|r\right|\left\|z\right\|^2$。它們把 $r$ 和 $z$ 乘在一起，拆不開。老師用 **Young 不等式**把乘積拆成平方和：

$$
\left|r\right|\left\|z\right\| \le \frac{\left|r\right|^2 + \left\|z\right\|^2}{2}
$$

[▶ 19:07](https://youtu.be/f8L1cTeFyuI?t=1147) 拆完後，$\left|r\right|^2$ 的部分可以併入 $-kc_m\left|r\right|^2$，靠大的 $k$ 壓住。講義選的增益是

$$
k \triangleq \frac{1}{c_m}\left(c_5^2 k_n + c_6^2 k_n + 1\right)
$$

最後得到（影格 `24/01290.jpg`、`24/01305.jpg`）：

$$
\boxed{\dot{V} \le -\left(1 - \frac{1}{4k_n} - \frac{\left\|z\right\|^2}{4k_n}\right)\left\|z\right\|^2}
$$

> ⚠️ 黑板更正（影格 `24/01230.jpg`）：Young 不等式左邊是 $c_5$，右邊寫成 $c_2$，應為同一個 $c_5$。

> 以下**不是逐字稿內容**，是補上中間步驟：黑板的「各一半」版本會留下 $\frac{c_5}{2}\left\|z\right\|^2$，這一項**不會**隨 $k$ 變大而變小，所以直接用它推不到最後的式子。要用**加權**的版本（也就是配方）：
> $$
> \begin{aligned}
> c_5\left|r\right|\left\|z\right\| - c_5^2 k_n\left|r\right|^2 &\le \frac{1}{4k_n}\left\|z\right\|^2 \\
> c_6\left|r\right|\left\|z\right\|^2 - c_6^2 k_n\left|r\right|^2 &\le \frac{1}{4k_n}\left\|z\right\|^4
> \end{aligned}
> $$
> 增益 $k$ 的三個部分剛好各有用途：$c_5^2 k_n$ 和 $c_6^2 k_n$ 給這兩條配方，$+1$ 留下 $-\left|r\right|^2$，和 $-\left|e\right|^2 - \left|e_f\right|^2$ 湊成 $-\left\|z\right\|^2$。

### 2.4 為什麼只是半全域

[▶ 21:35](https://youtu.be/f8L1cTeFyuI?t=1295) 要讓 $\dot{V} \le 0$，括號必須為正：

$$
1 - \frac{1}{4k_n} - \frac{\left\|z\right\|^2}{4k_n} > 0 \quad\Longleftrightarrow\quad k_n > \frac{1 + \left\|z\right\|^2}{4}
$$

[▶ 22:45](https://youtu.be/f8L1cTeFyuI?t=1365) $z$ 是狀態，我們只能給定初始值 $z\left(0\right)$，再把 $k_n$ 調到夠大。**增益的條件跟初始條件有關**，所以叫**半全域漸近追蹤（semi-global asymptotic tracking）**。【口頭】[▶ 27:09](https://youtu.be/f8L1cTeFyuI?t=1629) 初始誤差越大，需要的增益越高。

[▶ 23:53](https://youtu.be/f8L1cTeFyuI?t=1433) 【口頭】老師接著丟出一個問題：$V$ 不增加，能保證 $\left\|z\right\|$ 不超過初始值嗎？如果 $\left\|z\right\|$ 中途變大，括號可能變負，前面的推論就不成立。這像**雞生蛋、蛋生雞**。而且 $V$ 裡還有 $\tilde{\theta}$，它的初始值不知道，所以老師說很難講。

> 以下**不是逐字稿內容**，是對這個問題的標準解法：$V$ 下降**不能**保證 $\left\|z\right\|$ 下降，但能保證 $\left\|z\right\|$ **有上限**。令 $\lambda_1 = \frac{1}{2}\min\left(1, c_m\right)$，則 $\lambda_1\left\|z\right\|^2 \le V$。只要 $V$ 不增加，就有
> $$
> \left\|z\left(t\right)\right\|^2 \le \frac{V\left(t\right)}{\lambda_1} \le \frac{V\left(0\right)}{\lambda_1}
> $$
> 所以把增益選成 $4k_n > 1 + \dfrac{V\left(0\right)}{\lambda_1}$（用 $V\left(0\right)$，不是 $\left\|z\left(0\right)\right\|^2$），括號就**永遠**是正的，雞生蛋的問題消失。$V\left(0\right)$ 含有 $\tilde{\theta}\left(0\right)$，所以需要知道未知參數的大致範圍。另外要把濾波器初值設成 $p\left(0\right) = ke\left(0\right)$，讓 $e_f\left(0\right) = 0$，否則 $V\left(0\right)$ 自己會跟著 $k$ 變大。
> 之後 $\dot{V} \le -\beta\left\|z\right\|^2$（$\beta > 0$），再用 [Barbalat 引理](11-uub-and-barbalat-lemma.md)就得 $z \to 0$。$\tilde{\theta}$ 只保證有界。

---

## 3. 全域版 DCAL

### 3.1 把濾波器換成 tanh

[▶ 27:41](https://youtu.be/f8L1cTeFyuI?t=1661) 目標、量測限制、未知參數都一樣，只改濾波器。壞掉的原因是 (b) 項 $V_m\left(q, \dot{q}_d - r + e + e_f\right)\left(e + e_f\right)$ 帶來 $\left\|z\right\|^2$。[▶ 28:16](https://youtu.be/f8L1cTeFyuI?t=1696) 如果把 $e, e_f$ 換成 $\tanh$，它**最大就是 1**，二次項就不見了（影格 `24/01755.jpg`）：

$$
\boxed{
\begin{aligned}
r &= \dot{e} + \mathrm{Tanh}\left(e\right) + \mathrm{Tanh}\left(e_f\right) \\
\dot{e}_f &= -\mathrm{Tanh}\left(e_f\right) + \mathrm{Tanh}\left(e\right) - k\cosh^2\left(e_f\right)r
\end{aligned}
}
$$

[▶ 29:23](https://youtu.be/f8L1cTeFyuI?t=1763) 微分時多出 $\cosh^{-2}$，例如 $\dfrac{d}{dt}\tanh\left(e_f\right) = \cosh^{-2}\left(e_f\right)\dot{e}_f$。濾波器裡的 $\cosh^2\left(e_f\right)$ 就是為了和它相消，留下乾淨的 $-k\,m\left(q\right)r$。整理後

$$
m\left(q\right)\dot{r} = -V_m\left(q, \dot{q}\right)r + Y_d\theta - \tau + \chi_1 - k\,m\left(q\right)r, \qquad \left\|\chi_1\right\| \le c_1\left\|x\right\|
$$

$$
x \triangleq \begin{bmatrix}r^T & \mathrm{Tanh}^T\left(e\right) & \mathrm{Tanh}^T\left(e_f\right)\end{bmatrix}^T
$$

這次的上界**只有一次方**。

> ⚠️ 投影片更正（`DCAL Global stability.pdf`）：
> 1. 第 3 頁 (2) 式印成 $\cosh^{-1}$，應為 $\cosh^{-2}$；第 2 頁 (1) 式是對的。
> 2. 第 3 頁最後的 $-k\cosh^2\left(e_f\right)r$，乘上 $m\cosh^{-2}\left(e_f\right)$ 之後應為 $-k\,m\left(q\right)r$。第 4 頁選 $k = \frac{1}{m_1}\left(\cdots\right)$、$m_1$ 為 $m$ 的最小特徵值，也對得上後者。

> 以下**不是逐字稿內容**，是推論的：
> 1. **為什麼二次項消失？** 交換後，危險的乘積變成 $V_m\left(q, \mathrm{Tanh}\left(e\right) + \mathrm{Tanh}\left(e_f\right)\right)r$ 之類的項。其中一個因子有界，所以整項最多是「常數 $\times\left\|r\right\|$」。
> 2. **$m$ 和 $G$ 的差值**要用 $\left\|\mathrm{Tanh}\left(e\right)\right\|$ 而不是 $\left\|e\right\|$ 當上界，需要 $m\left(q\right)$、$G\left(q\right)$ 本身有界（例如全為旋轉關節的手臂）。
> 3. **濾波器做得出來嗎？** 式子裡有量不到的 $r$。令 $y = \tanh\left(e_f\right)$、$p = y + ke$，則
>    $$
>    \dot{p} = \left(1 - y^2\right)\left(\tanh\left(e\right) - y\right) - k\left(\tanh\left(e\right) + y\right), \qquad y = p - ke
>    $$
>    $r$ 消失了，只剩 $e$ 和 $p$。這和第 23 集的 $p$-filter 是同一招。

### 3.2 控制器與穩定性

[▶ 29:58](https://youtu.be/f8L1cTeFyuI?t=1798) Lyapunov 函數裡的 $\frac{1}{2}e^T e$ 換成 $\ln\cosh$，因為它的微分剛好是 $\tanh$（影格 `24/01830.jpg`）：

$$
V = \frac{1}{2}r^T m r + \frac{1}{2}\tilde{\theta}^T\Gamma^{-1}\tilde{\theta} + \sum_{i=1}^{n}\ln\left[\cosh\left(e_i\right)\right] + \sum_{i=1}^{n}\ln\left[\cosh\left(e_{fi}\right)\right]
$$

$\cosh \ge 1$，所以 $\ln\cosh \ge 0$，只有在零點才等於零，是正定函數。

[▶ 30:28](https://youtu.be/f8L1cTeFyuI?t=1828) 控制器、增益、適應律（影格 `24/01845.jpg`）：

$$
\boxed{\tau = \mathrm{Tanh}\left(e\right) + Y_d\hat{\theta} - k\cosh^2\left(e_f\right)\mathrm{Tanh}\left(e_f\right)}, \qquad
k \triangleq \frac{1}{m_1}\left(1 + k_n c_1^2\right), \qquad
\dot{\hat{\theta}} = \Gamma Y_d^T r
$$

$$
\dot{V} \le -\left\|x\right\|^2 + c_1\left\|x\right\|\left\|r\right\| - k_n c_1^2\left\|r\right\|^2 \le -\left(1 - \frac{1}{4k_n}\right)\left\|x\right\|^2
$$

[▶ 30:59](https://youtu.be/f8L1cTeFyuI?t=1859) 只要 $k_n > \dfrac{1}{4}$ 就行，**跟初始條件無關**，所以是**全域漸近追蹤**。

> ⚠️ 投影片更正（影格 `24/01880.jpg`）：最後一行印成 $\dot{V} \le \left(1 - \frac{1}{4k_n}\right)\left\|x\right\|^2$，**漏了負號**。沒有負號的話 $k_n > \frac{1}{4}$ 反而表示上界為正。控制器裡的 $Y_d^T\hat{\theta}$ 同樣應為 $Y_d\hat{\theta}$。

| | 半全域版 | 全域版 |
|---|---|---|
| 誤差訊號 | $r = \dot{e} + e + e_f$ | $r = \dot{e} + \mathrm{Tanh}\left(e\right) + \mathrm{Tanh}\left(e_f\right)$ |
| $V$ 裡的誤差項 | $\frac{1}{2}e^T e$、$\frac{1}{2}e_f^T e_f$ | $\sum\ln\cosh$ |
| 壞項最高次 | $\lVert z\rVert^2$ | $\lVert x\rVert$ |
| 增益條件 | $k_n > \frac{1}{4}\left(1 + \lVert z\rVert^2\right)$ | $k_n > \frac{1}{4}$ |
| 結果 | 半全域漸近追蹤 | 全域漸近追蹤 |

---

## 4. 口頭補充：工具怎麼選

- [▶ 26:36](https://youtu.be/f8L1cTeFyuI?t=1596) 【口頭】老師自己的研究只用過一次 $p$-filter。但速度量不到時，它是好用的工具，而且 $m, V_m, G, F_d$ 的參數都可以未知。
- [▶ 31:34](https://youtu.be/f8L1cTeFyuI?t=1894) 【口頭】棒球測速槍的例子：感測器只量得到球速，量不到每一刻的位置，但控制通常兩個都要。這類「量得到的不夠用」的情形，就要用量得到的訊號去補量不到的。
- [▶ 33:09](https://youtu.be/f8L1cTeFyuI?t=1989) 【口頭】分析不是憑空來的，是由系統的**限制、假設與性質**決定的：

| 性質 | 用來做什麼 |
|---|---|
| 反對稱 | 消掉所有 $\dot{m}$ 項 |
| 交換 | 換變數，讓項可以配對、取上界 |
| $V_m$ 有界 | 變數是 $\dot{q}_d$ 時，$V_m$ 就變成常數上界 |
| 差值有界 | 把「真實值 − 期望值」換成誤差範數 |

> 以下**不是逐字稿內容**，是提醒：測速槍（量速度、缺位置）和 DCAL（量位置、缺速度）方向**相反**。本集的 $p$-filter 只解決後者。只量速度時，位置的初始值從速度裡看不出來，不能直接套用。

[▶ 35:52](https://youtu.be/f8L1cTeFyuI?t=2152) 【口頭】中間插了一段靜力學：一根連桿兩端都是**無摩擦接頭**、中間沒有其他外力時，它是**二力構件（two-force member）**。無摩擦接頭不能傳力矩，而靜止時 $\sum M = 0$，所以兩端的力必須大小相等、方向相反，並且**沿著兩接頭的連線**；否則兩力有距離，就會產生力矩讓它旋轉。

---

## 5. 類神經網路入門

### 5.1 為什麼線性函數不夠

[▶ 35:22](https://youtu.be/f8L1cTeFyuI?t=2122) 新主題是類神經網路（artificial neural network，NN），在非線性控制裡用來**逼近未知的非線性函數**。[▶ 38:07](https://youtu.be/f8L1cTeFyuI?t=2287) 用的論文是 Frank Lewis 約二十年前的作品。【口頭】NN 不是新東西，基本功能和現在流行的 AI 一樣，差別在隱藏層數、神經元數，以及怎麼學習。

[▶ 39:10](https://youtu.be/f8L1cTeFyuI?t=2350) 先看 Taylor 級數：

$$
f\left(x\right) = c_0 + c_1 x + c_2 x^2 + \cdots
$$

只留前兩項（線性），就只能在**一個點附近的小範圍**逼近 $f$。[▶ 41:15](https://youtu.be/f8L1cTeFyuI?t=2475) 要逼近整個非線性函數，必須保留高階項，或改用 NN。重點是：**線性函數怎麼組合都還是線性的，逼近不了非線性函數。**

### 5.2 網路結構

[▶ 42:18](https://youtu.be/f8L1cTeFyuI?t=2538) 把 NN 想成黑盒子：輸入 $x = \left[x_1, x_2, x_3\right]^T$，輸出 $y = \left[y_1, y_2\right]^T$，中間的**隱藏層**由很多**神經元**組成，每個輸入都連到每個神經元。

```text
 x1 ──┐  V   ┌─ σ ─┐  W   ┌──► y1
 x2 ──┼─────►├─ σ ─┼─────►┤
 x3 ──┘      └─ σ ─┘      └──► y2
 輸入   線性組合  非線性   線性組合   輸出
```

[▶ 45:34](https://youtu.be/f8L1cTeFyuI?t=2734) 每個神經元做一次**非線性**運算，用的函數叫**激活函數（activation function）** $\sigma$。種類很多，唯一要求是非線性，例如：

$$
\sigma\left(x\right) = \frac{e^x - e^{-x}}{e^x + e^{-x}}, \qquad \sigma\left(x\right) = \frac{1}{1 + e^{-x}}
$$

[▶ 48:27](https://youtu.be/f8L1cTeFyuI?t=2907) 一個神經元的輸入，是所有輸入的加權和再加一個常數**偏移** $\theta_v$。以第一個為例（影格 `24/03255.jpg`）：

$$
\text{input}_1 = v_{11}x_1 + v_{12}x_2 + v_{13}x_3 + \theta_{v1}, \qquad
\sigma_1 = \frac{1}{1 + e^{-\text{input}_1}}
$$

輸出則是各神經元輸出的加權和（[▶ 53:53](https://youtu.be/f8L1cTeFyuI?t=3233)，影格 `24/03330.jpg`）：

$$
y_1 = w_{11}\sigma_1 + w_{12}\sigma_2 + w_{13}\sigma_3 + \cdots
$$

論文的一般式（影格 `24/03405.jpg`）：

$$
y_i = \sum_{j=1}^{L}\left[w_{ij}\,\sigma\left(\sum_{k=1}^{n}v_{jk}x_k + \theta_{vj}\right) + \theta_{wi}\right], \quad i = 1, \dots, m
\tag{Lewis 1}
$$

其中 $L$ 是隱藏層神經元數，$v_{jk}$、$w_{ij}$ 是第一、二層權重。

> ⚠️ 投影片更正：論文 (1) 式把 $\theta_{wi}$ 印在對 $j$ 加總的中括號**裡面**，照字面會加 $L$ 次。每個輸出只有一個偏移，應放在外面：
> $$
> y_i = \sum_{j=1}^{L}w_{ij}\,\sigma\left(\sum_{k=1}^{n}v_{jk}x_k + \theta_{vj}\right) + \theta_{wi}
> $$
> 老師在[第 25 集](25-neural-network-matrix-form-and-nn-control.md)逐項推導，得到的也是這個版本。

> ⚠️ 口誤更正：[▶ 44:34](https://youtu.be/f8L1cTeFyuI?t=2674) 老師先說非線性控制通常用兩層隱藏層，黑板也畫了兩層；[▶ 51:03](https://youtu.be/f8L1cTeFyuI?t=3063) 更正為**只有一層隱藏層**。論文稱它「two-layer」，指的是 $V$ 和 $W$ 兩層**權重**。

### 5.3 矩陣形式與逼近性質

[▶ 55:28](https://youtu.be/f8L1cTeFyuI?t=3328) 把權重收成矩陣，並在 $x$ 和 $\sigma$ 前面補一個 1 來吸收偏移，就能寫成 $y = W^T\sigma\left(V^T x\right)$。對平滑函數 $f$，在**緊緻集合（compact set）**上：

$$
\boxed{f\left(x\right) = W^T\sigma\left(V^T x\right) + \epsilon}, \qquad \left\|\epsilon\right\| < \epsilon_N
\tag{Lewis 5, 6}
$$

這叫**通用函數逼近性質（universal function approximation property）**。

- [▶ 56:00](https://youtu.be/f8L1cTeFyuI?t=3360) $\epsilon$ 是**逼近誤差**，老師強調它**一直存在**：只能越來越接近，不會完全一樣。
- 論文指出，$L$ 越大 $\epsilon$ 通常越小；任選一個正數 $\epsilon_N$，都找得到夠大的網路做到。

[▶ 51:38](https://youtu.be/f8L1cTeFyuI?t=3098) 和適應控制對照：

| 適應控制 | 類神經網路 |
|---|---|
| 未知常數 $\theta$ | 未知理想權重 $W, V$ |
| 估計 $\hat{\theta}$ | 估計 $\hat{W}, \hat{V}$ |
| 要知道結構 $Y$ | 不需要知道 $f$ 的結構 |
| $Y\theta$ 完全相等 | 有誤差 $\epsilon$ |

> 以下**不是逐字稿內容**，是推論的：表格最後兩列是這個方法的代價和好處。不必知道函數的結構，但多了 $\epsilon$。另外 $\hat{\theta}$ 是線性出現的，而 $V$ 在 $\sigma$ **裡面**，是非線性參數，所以更新律會比適應控制難推。

[▶ 52:42](https://youtu.be/f8L1cTeFyuI?t=3162) 本集只介紹 NN 的功能，還沒講怎麼用它做控制。

---

## 6. 一頁速查表

| 項目 | 式子 | 關鍵想法 |
|---|---|---|
| 濾波器項化簡 | ① $= m\left(r - e_f\right) - kmr - me_f$ | 免費得到好項 $-kmr$ |
| 科氏力項 | 交換性質 → 配對 → 上界 $c\lVert z\rVert + c_4\lVert z\rVert^2$ | 二次項造成半全域 |
| DCAL 控制器 | $\tau = -ke_f + e + Y_d\hat{\theta}$ | 只用 $e, e_f$ 和期望軌跡 |
| 適應律實作 | $\dot{\hat{\theta}} = \Gamma Y_d^T r$，用分部積分算 $\hat{\theta}$ | $\int\dot{e} = e\left(t\right) - e\left(0\right)$ |
| **關鍵步驟** | $c_5\lvert r\rvert\lVert z\rVert - c_5^2 k_n\lvert r\rvert^2 \le \frac{1}{4k_n}\lVert z\rVert^2$ | 用高增益壓住交叉的壞項 |
| 半全域條件 | $4k_n > 1 + \lVert z\rVert^2$ | 增益要看初始條件 |
| 全域版 | $e, e_f \to \mathrm{Tanh}\left(e\right), \mathrm{Tanh}\left(e_f\right)$ | 有界，二次項消失，$k_n > \frac{1}{4}$ |
| NN 逼近 | $f\left(x\right) = W^T\sigma\left(V^T x\right) + \epsilon$ | 非線性來自 $\sigma$；$\epsilon$ 一直存在 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| NN 逼近 $f = W^T\sigma\left(V^T x\right) + \epsilon$ | 接下來的 NN 控制：老師說本集只先介紹功能 |
| 估計 $\hat{W}, \hat{V}$ | 比照適應律 $\hat{\theta}$ 的更新律設計 |

---

## 附：本集一句話總結

> **速度量不到時，DCAL 用濾波訊號 $e_f$ 和期望軌跡上的 $Y_d\hat{\theta}$ 就能半全域追蹤；把誤差換成有界的 $\tanh$ 就升級成全域；如果連動態的結構都不知道，就用類神經網路 $W^T\sigma\left(V^T x\right)$ 去逼近它。**

---

*筆記依據程登湖教授「非線性控制系統」Lec24 第十四週錄影逐字稿（whisper large-v3-turbo，57:06）、影片黑板畫面、講義 `DCAL(v2).pdf`／`DCAL Global stability.pdf` 與論文 `ANN Lewis.pdf` p. 207 整理。*
