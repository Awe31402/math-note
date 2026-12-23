---
course: 理論力學（二）（中興大學物理系，林立）
episode: 74
lecture: 9-3（地表附近之運動方程，續）
date: —
video: https://youtu.be/4yl9v_pLgcc
notes: 課本 `Thornton & Marion` Ch. 10 §10.4 (pp. 395–397)
---

# 第 74 集 · 9-3：地表附近之運動方程（續） [▶ 影片](https://youtu.be/4yl9v_pLgcc)

← 上一集：[73](73-equation-of-motion-near-earth-surface.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[75](75-midterm-exam-review.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 74 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:42，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§10.4, pp. 395–397
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「柯氏力項」聽成「科式理想／科室理項／科勢力」、「離心力項」聽成「離心立項」、「子午線」聽成「子物線／子五線」、「台中市」聽成「台中式」、「質點」聽成「指點／值點／尺點」、「地心」聽成「低心／地球球星」、「弧度」聽成「金弧度」、「微分」聽成「為分／尾分」、「常向量」聽成「長項量」、「微擾」聽成「圍繞」、「後見之明」聽成「後鍵致命」、「鉛直」聽成「先直」、「量綱」聽成「量剛」、「數量級」聽成「數量齊」、「近似」聽成「進次」等。以下正文依黑板影格還原，不再逐處標註。

> 上一集把座標系放在地球表面。這一集把運動方程的每一項寫成**南、東、上**三個分量，再比較大小。結論：重力最大；$\omega^2R_E$ 項和柯氏力大約是重力的千分之幾；含 $\vec r$ 的離心力小到可以忽略。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 原點的加速度](#1-原點的加速度)
- [2. 離心力項](#2-離心力項)
- [3. 柯氏力項和真力](#3-柯氏力項和真力)
- [4. 完整的運動方程](#4-完整的運動方程)
- [5. 各項比大小](#5-各項比大小)
- [6. 近似的運動方程](#6-近似的運動方程)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| $\ddot{\vec R}_f$ 的分量 | [▶ 00:00](https://youtu.be/4yl9v_pLgcc?t=0) | Eq. (10.31) (p. 396)，課本用外積表示 |
| $\vec\omega\times\left(\vec\omega\times\vec r\right)$ 的分量 | [▶ 03:38](https://youtu.be/4yl9v_pLgcc?t=218) | 課本沒有寫分量 |
| $\vec\omega\times\vec V_{rot}$ 和 $\vec a_f$ | [▶ 11:55](https://youtu.be/4yl9v_pLgcc?t=715) | Eqs. (10.29)–(10.30) (pp. 395–396) |
| 完整的運動方程 | [▶ 20:23](https://youtu.be/4yl9v_pLgcc?t=1223) | Eq. (10.32) (p. 396) |
| 各項比大小 | [▶ 29:02](https://youtu.be/4yl9v_pLgcc?t=1742) | pp. 396–397 |
| 近似 | [▶ 43:28](https://youtu.be/4yl9v_pLgcc?t=2608) | Eqs. (10.33)–(10.34) (pp. 396–397) |

> **符號**
> - 慣性系 $x'y'z'$：原點在地心，$z'$ 軸指向北極，不跟著地球轉。
> - 地面參考系 $xyz$（轉動系，老師叫「紅系」）：原點在地表，例如台中市。
> - $\hat e_x$ 指向**南方**，$\hat e_y$ 指向**東方**，$\hat e_z$ 指向**頭頂上方**。
> - $\lambda$：北緯緯度。台中市約 $24^\circ$。
> - $R_E$：地球半徑。$\omega$：地球自轉的角速率。
> - $\left(\dot x\right)_r$：$x$ 相對於轉動系的時間變化率，$r$ 代表 $rot$。
>
> 上一集的結果：$\vec\omega = -\omega\cos\lambda\,\hat e_x + \omega\sin\lambda\,\hat e_z$，$\vec R = R_E\,\hat e_z$，$\dot{\vec\omega} = 0$。

---

## 1. 原點的加速度

[▶ 00:00](https://youtu.be/4yl9v_pLgcc?t=0)

上一集在慣性系算出

$$
\ddot{\vec R}_f = -\omega^2R_E\cos\lambda\left(\cos\omega t\,\hat e_x' + \sin\omega t\,\hat e_y'\right)
$$

現在換成地面參考系的分量。看圖：台中市跟著地球自轉，繞 $z'$ 軸做**圓周運動**，半徑是 $R_E\cos\lambda$。所以 $\ddot{\vec R}_f$ 就是向心加速度：

- 大小是 $\omega^2R_E\cos\lambda$。
- 方向垂直指向 $z'$ 軸。

把它投影到地面參考系：

- 和 $-\hat e_z$ 的夾角是 $\lambda$，分量乘 $\cos\lambda$。
- 和 $-\hat e_x$ 的夾角是 $90^\circ - \lambda$，分量乘 $\sin\lambda$。
- 沒有 $\hat e_y$ 分量。

$$
\boxed{\ddot{\vec R}_f = -\omega^2R_E\cos\lambda\left(\sin\lambda\,\hat e_x + \cos\lambda\,\hat e_z\right)}
$$

---

## 2. 離心力項

[▶ 03:38](https://youtu.be/4yl9v_pLgcc?t=218)

質點在地面參考系的位置是 $\vec r = x\,\hat e_x + y\,\hat e_y + z\,\hat e_z$。用三重外積公式：

$$
\vec\omega\times\left(\vec\omega\times\vec r\right) = \left(\vec\omega\cdot\vec r\right)\vec\omega - \omega^2\vec r
$$

其中

$$
\vec\omega\cdot\vec r = -\omega x\cos\lambda + \omega z\sin\lambda
$$

代入，每個分量分開整理：

$$
\begin{aligned}
\hat e_x &: \quad -\omega\cos\lambda\left(-\omega x\cos\lambda + \omega z\sin\lambda\right) - \omega^2x = -\omega^2\left(x\sin^2\lambda + z\sin\lambda\cos\lambda\right) \\
\hat e_y &: \quad -\omega^2y \\
\hat e_z &: \quad \omega\sin\lambda\left(-\omega x\cos\lambda + \omega z\sin\lambda\right) - \omega^2z = -\omega^2\left(z\cos^2\lambda + x\sin\lambda\cos\lambda\right)
\end{aligned}
$$

合起來：

$$
\boxed{\vec\omega\times\left(\vec\omega\times\vec r\right) = -\omega^2\left[\left(x\sin^2\lambda + z\sin\lambda\cos\lambda\right)\hat e_x + y\,\hat e_y + \left(z\cos^2\lambda + x\sin\lambda\cos\lambda\right)\hat e_z\right]}
$$

---

## 3. 柯氏力項和真力

### 3.1 柯氏力項

[▶ 11:55](https://youtu.be/4yl9v_pLgcc?t=715)

先不管 $-2m$，只算 $\vec\omega\times\vec V_{rot}$：

$$
\vec\omega\times\vec V_{rot} = \begin{vmatrix} \hat e_x & \hat e_y & \hat e_z \\ -\omega\cos\lambda & 0 & \omega\sin\lambda \\ \left(\dot x\right)_r & \left(\dot y\right)_r & \left(\dot z\right)_r \end{vmatrix}
$$

$$
\boxed{\vec\omega\times\vec V_{rot} = -\omega\left(\dot y\right)_r\sin\lambda\,\hat e_x + \left[\omega\left(\dot x\right)_r\sin\lambda + \omega\left(\dot z\right)_r\cos\lambda\right]\hat e_y - \omega\left(\dot y\right)_r\cos\lambda\,\hat e_z}
$$

### 3.2 真力

[▶ 14:26](https://youtu.be/4yl9v_pLgcc?t=866)

$\vec a_f$ 是質點相對於慣性系的加速度，等於真力除以 $m$：

$$
\vec a_f = \frac{\vec F}{m} = \vec g + \text{其他} = -g\,\hat e_z + \text{其他}
$$

- $\vec g$ 是地球的萬有引力造成的，指向地心，大小約 $9.8\ \text{m/s}^2$。
- 「其他」是人為加上去的力，例如彈簧。月球、太陽的引力已經忽略。

---

## 4. 完整的運動方程

[▶ 20:23](https://youtu.be/4yl9v_pLgcc?t=1223)

$\dot{\vec\omega} = 0$，所以少一項：

$$
\vec a_{rot} = \vec a_f - \ddot{\vec R}_f - \vec\omega\times\left(\vec\omega\times\vec r\right) - 2\,\vec\omega\times\vec V_{rot}
$$

把前面的結果全部代入：

$$
\begin{aligned}
\vec a_{rot} = \ &\hat e_x\left\{\omega^2R_E\cos\lambda\sin\lambda + \omega^2\left(x\sin^2\lambda + z\sin\lambda\cos\lambda\right) + 2\omega\left(\dot y\right)_r\sin\lambda\right\} \\
+\ &\hat e_y\left\{\omega^2y - 2\omega\left(\dot x\right)_r\sin\lambda - 2\omega\left(\dot z\right)_r\cos\lambda\right\} \\
+\ &\hat e_z\left\{-g + \omega^2R_E\cos^2\lambda + \omega^2\left(z\cos^2\lambda + x\sin\lambda\cos\lambda\right) + 2\omega\left(\dot y\right)_r\cos\lambda\right\} + \text{其他}
\end{aligned}
$$

怎麼看出每一項從哪裡來 [▶ 22:43](https://youtu.be/4yl9v_pLgcc?t=1363)：

| 項的樣子 | 來源 |
|---|---|
| 有 $\left(\dot x\right)_r$、$\left(\dot y\right)_r$、$\left(\dot z\right)_r$，只乘**一個** $\lambda$ 的三角函數 | 柯氏力 |
| 有 $\omega^2$ 和 $x$、$y$、$z$ | 離心力 |
| 有 $\omega^2R_E$ | 原點的加速度 $\ddot{\vec R}_f$ |
| $-g$ | 真力（重力） |

式子很複雜，因為轉動參考系是高度的非慣性系。如果 $\vec\omega = 0$，就只剩下原點加速度的項，回到高中學的情況。

---

## 5. 各項比大小

[▶ 29:02](https://youtu.be/4yl9v_pLgcc?t=1742)

**地球自轉的角速率**：一天轉一圈。

$$
\omega = \frac{2\pi}{24\times60\times60\ \text{s}} \approx 7\times10^{-5}\ \text{rad/s}
$$

逐項估計：

| 項 | 怎麼估 | 大小（$\text{m/s}^2$） | 判斷 |
|---|---|---|---|
| 重力 $g$ | — | $9.8$ | 最大 |
| $\omega^2R_E$ | $R_E \approx 6300\ \text{km}$ | $3\times10^{-2}$ | 小 |
| 柯氏力 $\omega V_{rot}$（沒乘 2） | $V_{rot} \approx 300\ \text{m/s}$，夾角 $90^\circ$ | $2\times10^{-2}$ | 小 |
| 離心力 $\omega^2r$ | $r$ 從 $1\ \text{m}$ 到 $1\ \text{km}$ | $5\times10^{-9}$ 到 $5\times10^{-6}$ | 可以忽略 |

> **黑板筆誤**：
> - 離心力的下限，黑板寫 $5\times10^{-10}$。用 $\omega^2 \approx 5\times10^{-9}\ \text{s}^{-2}$ 乘 $1\ \text{m}$，應該是 $5\times10^{-9}$。
> - $V_{rot}$ 的單位，黑板寫「公尺/秒$^2$」，應該是「公尺/秒」。

**兩個提醒**：

1. 離心力的 $r$ 是質點到**地面原點**的距離，**不是**地球半徑 [▶ 30:36](https://youtu.be/4yl9v_pLgcc?t=1836)。
2. 柯氏力的估計用了兩個假設：夾角 $90^\circ$，速率約 $300\ \text{m/s}$。選這個速率，是因為我們想研究大氣流動和熱帶氣旋。如果實際的問題不是這樣，要重新估計 [▶ 32:44](https://youtu.be/4yl9v_pLgcc?t=1964)。

【口頭】寫這種長式子，最好先檢查**量綱**。這裡沒有乘 $m$，所以每一項都應該是加速度 [▶ 35:32](https://youtu.be/4yl9v_pLgcc?t=2132)。

【口頭】**體重計顯示的不是真正的體重** [▶ 39:33](https://youtu.be/4yl9v_pLgcc?t=2373)：體重計量到的是重力和 $\omega^2R_E$ 項合起來的結果，比真正的重力小一點。

> 【課本補充】$\omega^2R_E = 0.034\ \text{m/s}^2$，約是 $g$ 的 $0.35\%$ (p. 397)。

---

## 6. 近似的運動方程

[▶ 43:28](https://youtu.be/4yl9v_pLgcc?t=2608)

想研究地表附近的**柯氏力效應**時：

- 柯氏力：當然要留。
- 含 $\vec r$ 的離心力：忽略。
- $\omega^2R_E$ 項：照道理應該和 $\vec g$ 合併成有效重力 $\vec g_{\text{eff}}$，老師這裡先不寫。

$$
\boxed{\vec a_{rot} \approx \vec g - 2\,\vec\omega\times\vec V_{rot}}
$$

（沒有「其他」力的時候。）

把 $g$ 提出來，第一項的大小是 1，第二項的大小大約是 $\frac{2\omega V_{rot}}{g}$。所以有一個**小參數**，可以用來做微擾展開（perturbation expansion）：

$$
\frac{\omega V_{rot}}{g} \ll 1
$$

用第 5 節的數字，$\frac{\omega V_{rot}}{g} \approx \frac{2\times10^{-2}}{9.8} \approx 2\times10^{-3}$。

> 【課本補充】課本把 $\vec g$ 直接定義成合併之後的有效重力 (Eq. 10.33)：
> $$
> \vec g = \vec g_0 - \vec\omega\times\left[\vec\omega\times\left(\vec r + \vec R\right)\right]
> $$
> $\vec g_0$ 是純粹的萬有引力。因為離心力，鉛垂線的方向和指向地心的方向有一點點不同。這樣寫，運動方程就是 $\vec F_{\text{eff}} = \vec S + m\vec g - 2m\,\vec\omega\times\vec V_{rot}$，$\vec S$ 是其他的力，Eq. (10.34) (p. 397)。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 地面座標軸 | $\hat e_x$ 南、$\hat e_y$ 東、$\hat e_z$ 上 | 右手系 |
| 原點的加速度 | $\ddot{\vec R}_f = -\omega^2R_E\cos\lambda\left(\sin\lambda\,\hat e_x + \cos\lambda\,\hat e_z\right)$ | 半徑 $R_E\cos\lambda$ 的圓周運動 |
| 離心力項 | $\vec\omega\times\left(\vec\omega\times\vec r\right) = \left(\vec\omega\cdot\vec r\right)\vec\omega - \omega^2\vec r$ | 三重外積公式 |
| 柯氏力項 | $-2\,\vec\omega\times\vec V_{rot}$ 的東向分量是 $-2\omega\left[\left(\dot x\right)_r\sin\lambda + \left(\dot z\right)_r\cos\lambda\right]$ | 行列式展開 |
| 地球角速率 | $\omega \approx 7\times10^{-5}\ \text{rad/s}$ | 一天一圈 |
| 大小順序 | $g \gg \omega^2R_E \sim \omega V_{rot} \gg \omega^2r$ | $9.8$；$10^{-2}$；$10^{-6}$ 以下 |
| 近似方程 | $\vec a_{rot} \approx \vec g - 2\,\vec\omega\times\vec V_{rot}$ | 忽略 $\omega^2$ 的項 |
| 小參數 | $\frac{\omega V_{rot}}{g}$ | 微擾展開 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\vec a_{rot} \approx \vec g - 2\,\vec\omega\times\vec V_{rot}$ | 第 76–78 集：柯氏力效應 |

---

## 附：本集一句話總結

> **在地面上，重力最大，柯氏力只有重力的千分之幾；要看柯氏力的效應，用 $\vec a_{rot} \approx \vec g - 2\,\vec\omega\times\vec V_{rot}$ 就夠了。**

---

*筆記依據林立教授「理論力學（二）」9-3 錄影逐字稿（whisper large-v3-turbo，45:42）、黑板影格與 `Thornton & Marion`（5th ed.）§10.4 整理。*
