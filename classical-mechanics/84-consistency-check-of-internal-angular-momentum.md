---
course: 理論力學（二）（中興大學物理系，林立）
episode: 84
lecture: 12-2.5（補充說明）
date: —
video: https://youtu.be/RL1HsmlLuqQ
notes: 課本 `Thornton & Marion` Ch. 11 §11.4 (p. 420)；Ch. 10 §10.2 (pp. 388–391)
---

# 第 84 集 · 12-2.5：補充說明（內角動量的檢驗） [▶ 影片](https://youtu.be/RL1HsmlLuqQ)

← 上一集：[83](83-internal-angular-momentum-of-rigid-body-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[85](85-inertia-tensor-of-rigid-body.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 84 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（12:04，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§10.2、§11.4
> **標記說明**：
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／釣體」、「質心系」聽成「執心系／直星系／直錫系／直性系／直行系」、「慣性系」聽成「冠性系／外星系」、「自洽性」聽成「自下性／自查性／4下」、「一次微分」聽成「一次為分／尾分」、「向量積」聽成「項量積／其實」、「第 $\alpha$ 個」聽成「Dα個」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集很短，做兩件事。第一，分清楚三個參考系：**慣性系、質心系、體參考系**。第二，檢驗上次得到的內角動量，確實滿足第 10 章的公式 $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_r + \vec\omega\times\vec Q$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 三個參考系](#1-三個參考系)
- [2. 三個參考系的微分](#2-三個參考系的微分)
- [3. 檢驗內角動量](#3-檢驗內角動量)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 要檢驗什麼 | [▶ 00:30](https://youtu.be/RL1HsmlLuqQ?t=30) | Eq. (11.17) (p. 420) |
| 三個參考系 | [▶ 01:02](https://youtu.be/RL1HsmlLuqQ?t=62) | 課本沒有分開講質心系 |
| 三個參考系的微分 | [▶ 04:10](https://youtu.be/RL1HsmlLuqQ?t=250) | §10.2 (pp. 388–391) |
| 檢驗內角動量 | [▶ 06:44](https://youtu.be/RL1HsmlLuqQ?t=404) | 課本沒有 |

> **符號**：下標 $f$ 是慣性系，$CM$ 是質心系，$r$ 是體參考系（也就是轉動參考系）。

---

## 1. 三個參考系

[▶ 01:02](https://youtu.be/RL1HsmlLuqQ?t=62)

體參考系的原點，通常選在質心。這樣就很容易和**質心系**搞混，因為兩個的原點在同一點。

| 參考系 | 原點 | 相對於慣性系 |
|---|---|---|
| 慣性系 $f$ | 固定點 | — |
| 質心系 $CM$（黑板黃色） | 質心 | 只有**平移**，沒有轉動 |
| 體參考系 $r$（黑板紅色） | 質心 | 有平移，**也跟著剛體轉動** |

質心系的平移可以是等速，也可以有加速度。所以質心系**不一定**是慣性系。

---

## 2. 三個參考系的微分

[▶ 04:10](https://youtu.be/RL1HsmlLuqQ?t=250)

第 $\alpha$ 個粒子的位置：

$$
\vec r_\alpha{}' = \vec R + \vec r_\alpha \quad\Longrightarrow\quad \left(\frac{d\vec r_\alpha{}'}{dt}\right)_f = \dot{\vec R}_f + \left(\frac{d\vec r_\alpha}{dt}\right)_f
$$

在體參考系裡，剛體的粒子不會動，所以

$$
\left(\frac{d\vec r_\alpha}{dt}\right)_f = \underbrace{\left(\frac{d\vec r_\alpha}{dt}\right)_r}_{0} + \vec\omega\times\vec r_\alpha = \vec\omega\times\vec r_\alpha
$$

質心系相對於慣性系**沒有轉動**，所以同一個向量，在兩個參考系的微分相同：

$$
\boxed{\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{CM} = \left(\frac{d\vec Q}{dt}\right)_r + \vec\omega\times\vec Q}
$$

**內角動量裡的速度** $\vec\omega\times\vec r_\alpha$，因此也是粒子相對於質心系的速度。這很合理，因為內角動量本來就是相對於質心定義的。

令 $\vec Q = \vec\omega$，因為 $\vec\omega\times\vec\omega = 0$：

$$
\left(\frac{d\vec\omega}{dt}\right)_f = \left(\frac{d\vec\omega}{dt}\right)_{CM} = \left(\frac{d\vec\omega}{dt}\right)_r \equiv \dot{\vec\omega}
$$

所以 $\dot{\vec\omega}$ 不用寫是哪個參考系。

---

## 3. 檢驗內角動量

[▶ 06:44](https://youtu.be/RL1HsmlLuqQ?t=404)

**要檢驗的**：$\vec L_{\text{內}} = \sum_\alpha m_\alpha\vec r_\alpha\times\left(\vec\omega\times\vec r_\alpha\right)$ 是不是滿足

$$
\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r + \vec\omega\times\vec L_{\text{內}}
$$

**第 1 步：微分，得到三項。**

$$
\begin{aligned}
\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f ={}& \sum_\alpha m_\alpha\left(\frac{d\vec r_\alpha}{dt}\right)_f\times\left(\vec\omega\times\vec r_\alpha\right) + \sum_\alpha m_\alpha\vec r_\alpha\times\left[\vec\omega\times\left(\frac{d\vec r_\alpha}{dt}\right)_f\right] \\
&+ \sum_\alpha m_\alpha\vec r_\alpha\times\left[\left(\frac{d\vec\omega}{dt}\right)_f\times\vec r_\alpha\right]
\end{aligned}
$$

**第 2 步：代入** $\left(\frac{d\vec r_\alpha}{dt}\right)_f = \vec\omega\times\vec r_\alpha$。第一項變成 $\left(\vec\omega\times\vec r_\alpha\right)\times\left(\vec\omega\times\vec r_\alpha\right) = 0$。剩下

$$
\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f = \sum_\alpha m_\alpha\vec r_\alpha\times\left[\vec\omega\times\left(\vec\omega\times\vec r_\alpha\right)\right] + \sum_\alpha m_\alpha\vec r_\alpha\times\left(\dot{\vec\omega}\times\vec r_\alpha\right)
$$

**第 3 步：整理第一項。** 展開三重外積：

$$
\vec\omega\times\left(\vec\omega\times\vec r_\alpha\right) = \vec\omega\left(\vec\omega\cdot\vec r_\alpha\right) - \vec r_\alpha\lvert\vec\omega\rvert^2
$$

左邊乘 $\vec r_\alpha\times$，第二部分是零，因為 $\vec r_\alpha\times\vec r_\alpha = 0$。再用 $\vec r_\alpha\times\vec\omega = -\vec\omega\times\vec r_\alpha$，把 $\vec\omega$ 提到求和外面：

$$
\text{第一項} = -\,\vec\omega\times\sum_\alpha m_\alpha\vec r_\alpha\left(\vec\omega\cdot\vec r_\alpha\right)
$$

**第 4 步：加進一個零。** 因為 $\vec\omega\times\vec\omega = 0$，可以多放一項 $\vec\omega\lvert\vec r_\alpha\rvert^2$：

$$
\text{第一項} = \vec\omega\times\underbrace{\sum_\alpha m_\alpha\left[\vec\omega\lvert\vec r_\alpha\rvert^2 - \vec r_\alpha\left(\vec\omega\cdot\vec r_\alpha\right)\right]}_{\vec L_{\text{內}}} = \vec\omega\times\vec L_{\text{內}}
$$

**第 5 步：看第二項。** 在體參考系裡 $\left(\frac{d\vec r_\alpha}{dt}\right)_r = 0$，所以微分 $\vec L_{\text{內}}$ 時，只有 $\vec\omega$ 會變：

$$
\sum_\alpha m_\alpha\vec r_\alpha\times\left(\dot{\vec\omega}\times\vec r_\alpha\right) = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r
$$

兩項加起來：

$$
\boxed{\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r + \vec\omega\times\vec L_{\text{內}}}
$$

檢驗通過。

---

## 4. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 質心系 | 只跟著質心平移，不轉動 | 不一定是慣性系 |
| 體參考系 | 跟著質心平移，也跟著剛體轉動 | $\left(\frac{d\vec r_\alpha}{dt}\right)_r = 0$ |
| 任意向量的微分 | $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{CM} = \left(\frac{d\vec Q}{dt}\right)_r + \vec\omega\times\vec Q$ | 慣性系和質心系之間沒有轉動 |
| 角加速度 | $\dot{\vec\omega}$ 在三個參考系都相同 | $\vec\omega\times\vec\omega = 0$ |
| 內角動量的檢驗 | 滿足同一個公式 | 加進 $\vec\omega\times\vec\omega\lvert\vec r_\alpha\rvert^2 = 0$，湊出 $\vec L_{\text{內}}$ |

---

## 5. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三個參考系的分別 | 剛體的運動學和動力學都會用到 |
| $\left(\frac{d\vec L_{\text{內}}}{dt}\right)_f = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r + \vec\omega\times\vec L_{\text{內}}$ | 剛體的動力學 |

---

## 附：本集一句話總結

> **質心系只平移、不轉動；體參考系會跟著剛體轉。內角動量在兩者之間的微分，差了一項 $\vec\omega\times\vec L_{\text{內}}$。**

---

*筆記依據林立教授「理論力學（二）」12-2.5 錄影逐字稿（whisper large-v3-turbo，12:04）、黑板影格與 `Thornton & Marion`（5th ed.）整理。*
