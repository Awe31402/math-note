---
course: 理論力學（二）（中興大學物理系，林立）
episode: 76
lecture: 10-2（柯氏力效應）
date: —
video: https://youtu.be/LJpeyoKfREs
notes: 課本 `Thornton & Marion` Ch. 10 §10.4 (pp. 395–401)
---

# 第 76 集 · 10-2：柯氏力效應 [▶ 影片](https://youtu.be/LJpeyoKfREs)

← 上一集：[75](75-midterm-exam-review.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[77](77-coriolis-force-effects-rerecorded.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 76 集
> **講者**：林立教授
> **來源**：YouTube 錄影（39:17）的**黑板影格**＋ 前 4 分鐘逐字稿 ＋ 課本 `Thornton & Marion`（5th ed.）§10.4, pp. 395–401
> **標記說明**：
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> **⚠️ 這部影片約 4 分鐘後就沒有聲音。** 老師因此重錄了同一課，就是第 77 集（10-2.5）。老師說，這部的畫面是好的，還是可以看黑板學習。
>
> 所以本篇 4 分鐘以後的內容，**依黑板影格**寫。黑板沒寫的說明，標明是取自第 77 集。**想聽講解，請看第 77 集。**

> ⚠️ 逐字稿缺字（前 4 分鐘）：whisper 將「柯氏力項」聽成「科式粒項／科勢力上」、「非慣性系」聽成「飛冠性系」、「自轉」聽成「次轉」、「數量級」聽成「準備值／負量級」、「1 公尺」聽成「一公點」、「地心」聽成「地球球星」、「經度」聽成「金度」、「位置向量」聽成「位置上量」等。4 分鐘以後的字幕全是雜訊，沒有使用。

> 這一集用**迭代近似**求解地表附近的運動方程：先忽略柯氏力，解出第零階的速度；再代回去，得到第一階的結果。第一個應用是自由落體：東西不是垂直落下，會**稍微偏東**，$y\left(t\right) = y\left(0\right) + \frac13\omega g\cos\lambda\,t^3$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 複習：各項比大小](#1-複習各項比大小)
- [2. 只留柯氏力](#2-只留柯氏力)
- [3. 迭代近似](#3-迭代近似)
- [4. 應用一：自由落體](#4-應用一自由落體)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 複習：各項比大小 | [▶ 00:00](https://youtu.be/LJpeyoKfREs?t=0) | pp. 396–397 |
| 只留柯氏力，寫成分量 | [▶ 08:00](https://youtu.be/LJpeyoKfREs?t=480)（無聲） | Eq. (10.34) (p. 397)、Example 10.3 (p. 400) |
| 迭代近似 | [▶ 23:00](https://youtu.be/LJpeyoKfREs?t=1380)（無聲） | 課本直接取近似 (p. 400) |
| 應用一：自由落體 | [▶ 32:00](https://youtu.be/LJpeyoKfREs?t=1920)（無聲） | Example 10.3 (pp. 399–401) |

> **符號**（同[第 74 集](74-equation-of-motion-near-earth-surface-continued.md)）：$x$ 向南、$y$ 向東、$z$ 向上；$\lambda$ 是北緯緯度。這一集起，黑板把下標 $rot$ 簡寫成 $r$：$\vec a_r$、$\vec V_r$。$\dot x$、$\ddot x$ 的點，都是**相對於轉動系**的時間變化率。

---

## 1. 複習：各項比大小

[▶ 00:00](https://youtu.be/LJpeyoKfREs?t=0)

$$
\vec a_r = \vec a_f - \ddot{\vec R}_f - \underbrace{\dot{\vec\omega}\times\vec r}_{\approx\,0} - \vec\omega\times\left(\vec\omega\times\vec r\right) - 2\,\vec\omega\times\vec V_r
$$

| 項 | 大小（$\text{m/s}^2$） | 前提 |
|---|---|---|
| (1) 重力 $g$ | $9.8$ | — |
| (2) $\omega^2R_E$ | $3\times10^{-2}$ | — |
| (3) 離心力 $\lvert\vec\omega\times\left(\vec\omega\times\vec r\right)\rvert$ | $5\times10^{-9}$ 到 $5\times10^{-6}$ | $r$ 是 $1\ \text{m}$ 到 $1\ \text{km}$ |
| (4) 柯氏力 $\lvert\vec\omega\times\vec V_r\rvert$（沒乘 2） | $2\times10^{-2}$ | $V_r \approx 300\ \text{m/s}$ |

老師再次提醒：(3) 和 $r$ 有關，(4) 和 $V_r$ 有關。前提不對，就要重新估計。物體越慢，柯氏力越小。

> **黑板筆誤**：(3) 的下限，黑板寫 $5\times10^{-10}$，應該是 $5\times10^{-9}$，見[第 74 集](74-equation-of-motion-near-earth-surface-continued.md#5-各項比大小)。

---

## 2. 只留柯氏力

[▶ 08:00](https://youtu.be/LJpeyoKfREs?t=480)（無聲，依黑板）

想看柯氏力的效應，就把其他假想力忽略：

$$
\vec a_r \approx \vec g - 2\,\vec\omega\times\vec V_r
$$

黑板用紅筆寫：「有一個可以用來做微擾展開的小參數」$\frac{\omega V_r}{g}$。

寫成地面參考系的分量：

$$
\vec a_r \approx -g\,\hat e_z - 2\begin{vmatrix} \hat e_x & \hat e_y & \hat e_z \\ -\omega\cos\lambda & 0 & \omega\sin\lambda \\ \dot x & \dot y & \dot z \end{vmatrix}
$$

$$
\boxed{\begin{aligned}
\ddot x &= 2\omega\dot y\sin\lambda && \text{（第一階）} \\
\ddot y &= -2\omega\left(\dot x\sin\lambda + \dot z\cos\lambda\right) && \text{（第一階）} \\
\ddot z &= -g + 2\omega\dot y\cos\lambda && \text{（第零階 + 第一階）}
\end{aligned}}
$$

「第幾階」是指含有幾個小參數 $\frac{\omega V_r}{g}$。有一個 $\omega$ 就是第一階。

---

## 3. 迭代近似

[▶ 23:00](https://youtu.be/LJpeyoKfREs?t=1380)（無聲，依黑板）

三個方程式互相牽連，不好直接解，所以分兩步做。

**第一步：第零階近似。** 把含 $\omega$ 的項全部丟掉：

$$
\ddot x \approx 0, \quad \ddot y \approx 0, \quad \ddot z \approx -g
\quad\Longrightarrow\quad
\begin{cases} \dot x\left(t\right) = \dot x\left(0\right) \\ \dot y\left(t\right) = \dot y\left(0\right) \\ \dot z\left(t\right) = \dot z\left(0\right) - gt \end{cases}
$$

**第二步：迭代回去。** 把第零階的速度，代進原方程式的右邊：

$$
\boxed{\begin{aligned}
\ddot x &\approx 2\omega\,\dot y\left(0\right)\sin\lambda \\
\ddot y &\approx -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right] \\
\ddot z &\approx -g + 2\omega\,\dot y\left(0\right)\cos\lambda
\end{aligned}}
$$

右邊只剩下初速度和 $t$，可以直接積分。這是準確到**第一階** $\left(\frac{\omega V_r}{g}\right)^1$ 的結果。

> **為什麼可以這樣做？**（取自第 77 集的講解）右邊的速度前面已經有一個 $\omega$。所以代入第零階的速度，算出來就是第一階的項。速度的誤差是第一階，再乘 $\omega$，只影響第二階。這個做法的數學本質，就是**泰勒展開**。

---

## 4. 應用一：自由落體

[▶ 32:00](https://youtu.be/LJpeyoKfREs?t=1920)（無聲，依黑板）

質點沿鉛直方向運動，所以 $\dot x\left(0\right) = \dot y\left(0\right) = 0$。自由落體的初速度是零，所以 $\dot z\left(0\right) = 0$。

代入第 3 節的式子，再積分兩次：

| 方向 | 加速度 | 速度 | 位置 |
|---|---|---|---|
| 南 $x$ | $\ddot x \approx 0$ | $\dot x \approx 0$ | $x\left(t\right) = x\left(0\right)$ |
| 東 $y$ | $\ddot y \approx 2\omega gt\cos\lambda$ | $\dot y \approx \omega g\cos\lambda\,t^2$ | $y\left(t\right) = y\left(0\right) + \frac13\omega g\cos\lambda\,t^3$ |
| 上 $z$ | $\ddot z \approx -g$ | $\dot z \approx -gt$ | $z\left(t\right) = z\left(0\right) - \frac12gt^2$ |

$$
\boxed{y\left(t\right) - y\left(0\right) = \frac13\omega g\cos\lambda\,t^3 > 0 \quad\text{（向東偏）}}
$$

- 鉛直方向和高中學的自由落體一樣。
- 柯氏力出現在**東西方向**：物體落下時**向東偏**。
- 南北方向沒有偏移，但這只是第一階的結果。老師在第 77 集說，算到第二階，會發現有向南的偏移。

> **為什麼向東？** 以下**不是逐字稿內容**，是推論的，用慣性系的角度看：高處離地軸比較遠，跟著地球轉的速度比地面快一點。放手之後，物體保留這個比較快的向東速度，所以落地時跑到正下方的東邊。

> 【課本補充】從高度 $h$ 落下，向東偏移 $d = \frac13\omega\cos\lambda\sqrt{\frac{8h^3}{g}}$，Eq. (10.35)。在緯度 $45^\circ$ 從 $100\ \text{m}$ 落下，大約偏 $1.55\ \text{cm}$（不計空氣阻力）(p. 401)。

---

## 5. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 近似的運動方程 | $\vec a_r \approx \vec g - 2\,\vec\omega\times\vec V_r$ | 忽略 $\omega^2$ 的項 |
| 小參數 | $\frac{\omega V_r}{g}$ | 柯氏力和重力的比 |
| 迭代近似 | 先解第零階速度，再代回右邊 | 本質是泰勒展開 |
| 第零階速度 | $\dot x\left(0\right)$、$\dot y\left(0\right)$、$\dot z\left(0\right) - gt$ | 沒有柯氏力的運動 |
| 第一階向東加速度 | $\ddot y \approx -2\omega\left[\dot x\left(0\right)\sin\lambda + \left(\dot z\left(0\right) - gt\right)\cos\lambda\right]$ | 右邊只有初速度和 $t$ |
| 自由落體 | $y\left(t\right) = y\left(0\right) + \frac13\omega g\cos\lambda\,t^3$ | 向東偏 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 同一課，有聲音的版本 | 第 77 集：用泰勒展開重新講解迭代近似 |
| 自由落體的向東偏移 | 第 78 集：算出落下高度 $h$ 的偏移量，再講鉛直上拋、斜拋、南半球 |

---

## 附：本集一句話總結

> **先當作沒有柯氏力，解出速度，再代回去算一次，就得到：自由落體會稍微偏東。**

---

*筆記依據林立教授「理論力學（二）」10-2 錄影（39:17）的黑板影格、前 4 分鐘逐字稿，與 `Thornton & Marion`（5th ed.）§10.4 整理；4 分鐘後影片沒有聲音，補充說明取自 10-2.5（第 77 集）。*
