---
course: 理論力學（二）（中興大學物理系，林立）
episode: 78
lecture: 10-3（柯氏力效應，續）
date: —
video: https://youtu.be/TN0mfLTs200
notes: 課本 `Thornton & Marion` Ch. 10 §10.4 (pp. 398–401)
---

# 第 78 集 · 10-3：柯氏力效應（續） [▶ 影片](https://youtu.be/TN0mfLTs200)

← 上一集：[77](77-coriolis-force-effects-rerecorded.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[79](79-proving-earth-rotation.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 78 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（39:28，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§10.4, pp. 398–401
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「柯氏力」聽成「科勢力／科實力／克勢力」、「鉛直」聽成「牽直／遷直／牽制／牽紙」、「第零階近似」聽成「D0接近4／地零接近四」、「迭代」聽成「疊代」、「斜拋」聽成「鞋拋」、「仰角」聽成「陽角」、「$t_f$」聽成「pf」、「應用」聽成「引用」、「子午線」聽成「子五線」、「南緯」聽成「南尾」、「傅科擺」聽成「福科版」、「剛體」聽成「鋼體」、「二階張量」聽成「二屆張量」、「反時針」聽成「反式針」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集把第一階的近似公式用在三種運動：自由落體**偏東**，鉛直上拋再落回原高度**偏西**，向東斜拋**偏南**。最後說明，把 $\lambda$ 換成 $-\lambda$，就得到南半球的結果。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 應用一：自由落體](#1-應用一自由落體)
- [2. 應用二：鉛直上拋](#2-應用二鉛直上拋)
- [3. 為什麼上拋不會抵消](#3-為什麼上拋不會抵消)
- [4. 應用三：向正東斜拋](#4-應用三向正東斜拋)
- [5. 南半球](#5-南半球)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 自由落體 | [▶ 00:00](https://youtu.be/TN0mfLTs200?t=0) | Example 10.3 (pp. 399–401) |
| 鉛直上拋 | [▶ 10:21](https://youtu.be/TN0mfLTs200?t=621) | 課本內文沒有 |
| 向正東斜拋 | [▶ 21:09](https://youtu.be/TN0mfLTs200?t=1269) | 課本內文沒有 |
| 南半球 | [▶ 34:16](https://youtu.be/TN0mfLTs200?t=2056) | p. 398 |

> **符號**（同[第 76 集](76-coriolis-force-effects.md)）：$x$ 南、$y$ 東、$z$ 上；$\lambda$ 是北緯緯度；點是相對於轉動系的時間變化率。
>
> 三個應用都從這組**第一階近似**的式子出發：
>
> $$
> \begin{aligned}
> \ddot x &\approx 2\omega\,\dot y\left(0\right)\sin\lambda \\
> \ddot y &\approx -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right] \\
> \ddot z &\approx -g + 2\omega\,\dot y\left(0\right)\cos\lambda
> \end{aligned}
> $$

---

## 1. 應用一：自由落體

[▶ 00:00](https://youtu.be/TN0mfLTs200?t=0)

初速度全部是零。上次得到

$$
x\left(t\right) = x\left(0\right), \qquad y\left(t\right) = y\left(0\right) + \frac13\omega g\cos\lambda\,t^3, \qquad z\left(t\right) = z\left(0\right) - \frac12gt^2
$$

落下高度 $h$ 需要的時間：

$$
-h = -\frac12gt_f^2 \quad\Longrightarrow\quad t_f = \sqrt{\frac{2h}{g}}
$$

代入 $y$，得到**向東的偏移量**：

$$
\boxed{y\left(t_f\right) - y\left(0\right) = \frac13\omega\cos\lambda\sqrt{\frac{8h^3}{g}} > 0}
$$

如果把地面當作慣性系，物體會垂直落下。實際上它會偏東一點點。

> 【課本補充】在緯度 $45^\circ$ 從 $100\ \text{m}$ 落下，大約偏 $1.55\ \text{cm}$ (p. 401)。

---

## 2. 應用二：鉛直上拋

[▶ 10:21](https://youtu.be/TN0mfLTs200?t=621)

初始條件：$\dot x\left(0\right) = \dot y\left(0\right) = 0$，$\dot z\left(0\right) = V_0 > 0$。忽略空氣阻力。

$$
\ddot x \approx 0, \qquad \ddot y \approx -2\omega\left(V_0 - gt\right)\cos\lambda, \qquad \ddot z \approx -g
$$

積分一次：

$$
\dot y\left(t\right) \approx -2\omega\cos\lambda\left(V_0t - \frac12gt^2\right), \qquad \dot z\left(t\right) \approx V_0 - gt
$$

再積分一次：

$$
y\left(t\right) \approx y\left(0\right) - \omega\cos\lambda\left(V_0t^2 - \frac13gt^3\right), \qquad z\left(t\right) \approx z\left(0\right) + V_0t - \frac12gt^2
$$

令 $V_0 = 0$，就回到自由落體的結果。

**走一個來回**：上去再落回原來的高度，$z\left(t_f\right) = z\left(0\right)$：

$$
t_f = \frac{2V_0}{g}
$$

代入 $y$：

$$
\boxed{y\left(t_f\right) - y\left(0\right) = -\frac43\frac{\omega\cos\lambda\,V_0^3}{g^2} < 0 \quad\text{（向西偏）}}
$$

---

## 3. 為什麼上拋不會抵消

[▶ 13:27](https://youtu.be/TN0mfLTs200?t=807)

老師提出一個疑問。因為 $\dot x = 0$，

$$
\ddot y = -2\omega\,\dot z\cos\lambda
$$

- 上升時 $\dot z > 0$，加速度**向西**。
- 下降時 $\dot z < 0$，加速度**向東**。

上升和下降是對稱的，兩段的偏移不是應該抵消嗎？為什麼最後是向西？老師請大家回去想，並畫圖說：上升時向西偏得多，下降時向東偏得少，所以總共偏西 [▶ 17:36](https://youtu.be/TN0mfLTs200?t=1056)。

> 以下**不是逐字稿內容**，是依第 2 節的公式推論的：
>
> 抵消的是**速度**，不是**位移**。看東西方向的速度：
>
> $$
> \dot y\left(t\right) = -2\omega\cos\lambda\;t\left(V_0 - \frac12gt\right)
> $$
>
> 從 $t = 0$ 到 $t_f = \frac{2V_0}{g}$，它**從來沒有變成正的**：
>
> | 階段 | 東西方向的加速度 | 東西方向的速度 |
> |---|---|---|
> | 上升 | 向西 | 從 0 開始，越來越向西 |
> | 最高點 | 0 | 向西最快，$\dot y = -\frac{\omega\cos\lambda\,V_0^2}{g}$ |
> | 下降 | 向東 | 還是向西，慢慢減到 0 |
>
> 就像車子先加速，再煞車。煞車的時候，車子還在往前走。
>
> 所以**下降的時候，物體也在向西走**。兩段的位移一樣大，各是 $-\frac23\frac{\omega\cos\lambda\,V_0^3}{g^2}$，加起來就是 $-\frac43$。這和老師畫的「下降時向東偏」不同。
>
> 那麼自由落體為什麼偏東？因為它一開始沒有向西的速度。上拋的物體在最高點時，已經有向西的速度了。

---

## 4. 應用三：向正東斜拋

[▶ 21:09](https://youtu.be/TN0mfLTs200?t=1269)

在 $yz$ 平面裡斜拋，初速率是 $V_0$，**仰角**是 $\alpha$：

$$
\dot x\left(0\right) = 0, \qquad \dot y\left(0\right) = V_0\cos\alpha, \qquad \dot z\left(0\right) = V_0\sin\alpha
$$

迭代回去，三個方向都有柯氏力的修正：

$$
\begin{aligned}
\ddot x &\approx 2\omega V_0\cos\alpha\sin\lambda \\
\ddot y &\approx -2\omega\left(V_0\sin\alpha - gt\right)\cos\lambda \\
\ddot z &\approx -g + 2\omega V_0\cos\alpha\cos\lambda
\end{aligned}
$$

積分一次，得到速度：

$$
\boxed{\begin{aligned}
\dot x\left(t\right) &\approx 2\omega V_0\cos\alpha\sin\lambda\;t \\
\dot y\left(t\right) &\approx V_0\cos\alpha - 2\omega\left(V_0\sin\alpha\;t - \frac12gt^2\right)\cos\lambda \\
\dot z\left(t\right) &\approx V_0\sin\alpha - \left(g - 2\omega V_0\cos\alpha\cos\lambda\right)t
\end{aligned}}
$$

- **南北方向**：$\ddot x > 0$，所以**向南偏**。前兩個應用沒有這一項。
- **鉛直方向**：重力加速度好像變小了一點。

位移再積分一次就可以得到，老師沒有寫出來。

> 向東走、向南偏，就是向**右**偏。【課本補充】在北半球，水平運動的物體都會偏向運動方向的右邊；在南半球偏向左邊 (p. 398)。

---

## 5. 南半球

[▶ 34:16](https://youtu.be/TN0mfLTs200?t=2056)

前面的分量式都假設在北半球。在南緯 $\lambda$ 度，座標軸的定義一樣：$x$ 向南，$y$ 向東，$z$ 向上。地球的 $\vec\omega$ 沒有變，但分量不同：

$$
\begin{aligned}
\text{北緯 } \lambda: \quad \vec\omega &= -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z \\
\text{南緯 } \lambda: \quad \vec\omega &= -\omega\cos\lambda\,\hat e_x - \omega\sin\lambda\,\hat e_z
\end{aligned}
$$

只有 $\hat e_z$ 分量變號。所以

$$
\boxed{\text{北半球的公式} \ \xrightarrow{\ \lambda\,\to\,-\lambda\ }\ \text{南半球的公式}}
$$

**注意正負號** [▶ 38:19](https://youtu.be/TN0mfLTs200?t=2299)，兩種做法選一種：

- 用南半球的公式，$\lambda$ 代正數，例如 $24^\circ$。
- 用北半球的公式，$\lambda$ 代負數，例如 $-24^\circ$。

【口頭】柯氏力的方向在南半球「好像反一個方向」，所以北半球的熱帶氣旋反時針轉，南半球的順時針轉 [▶ 38:19](https://youtu.be/TN0mfLTs200?t=2299)。

> 以下**不是逐字稿內容**，是依公式推論的：換成 $-\lambda$ 時，**只有含 $\sin\lambda$ 的項變號**，含 $\cos\lambda$ 的項不變。所以
>
> | 運動 | 含有 | 北半球 | 南半球 |
> |---|---|---|---|
> | 自由落體 | $\cos\lambda$ | 偏東 | 偏東（一樣） |
> | 鉛直上拋來回 | $\cos\lambda$ | 偏西 | 偏西（一樣） |
> | 向東斜拋的南北偏移 | $\sin\lambda$ | 偏南 | 偏北（相反） |
>
> 熱帶氣旋是水平的運動，由 $\sin\lambda$ 的項決定，所以兩個半球相反。

---

## 6. 一頁速查表

| 運動 | 第一階的偏移 | 關鍵推導 / 物理意義 |
|---|---|---|
| 自由落體，高度 $h$ | 向東 $\frac13\omega\cos\lambda\sqrt{\frac{8h^3}{g}}$ | $t_f = \sqrt{\frac{2h}{g}}$ |
| 鉛直上拋，一個來回 | 向西 $\frac43\frac{\omega\cos\lambda\,V_0^3}{g^2}$ | $t_f = \frac{2V_0}{g}$ |
| 上拋不抵消 | 東西向的速度一直向西，落地時才回到 0 | 抵消的是速度，不是位移 |
| 向東斜拋 | $\ddot x \approx 2\omega V_0\cos\alpha\sin\lambda$，向南 | 北半球偏右 |
| 南半球 | $\lambda \to -\lambda$ | $\vec\omega$ 的 $\hat e_z$ 分量變號 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 地面參考系的柯氏力 | 第 79 集：傅科擺，證明地球在自轉 |
| — | 第 80 集起：新主題，剛體（課本第 11 章），會用到張量 |

---

## 附：本集一句話總結

> **北半球的柯氏力：落下偏東，上拋來回偏西，向東拋偏南；到南半球，把 $\lambda$ 換成 $-\lambda$。**

---

*筆記依據林立教授「理論力學（二）」10-3 錄影逐字稿（whisper large-v3-turbo，39:28）、黑板影格與 `Thornton & Marion`（5th ed.）§10.4 整理。*
