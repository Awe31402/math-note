---
course: 理論力學（二）（中興大學物理系，林立）
episode: 72
lecture: 9-1（轉動參考系之運動方程）
date: —
video: https://youtu.be/LxuxGfm8KaI
notes: 課本 `Thornton & Marion` Ch. 10 §§10.2–10.3 (pp. 388–393)
---

# 第 72 集 · 9-1：轉動參考系之運動方程 [▶ 影片](https://youtu.be/LxuxGfm8KaI)

← 上一集：[71](71-rotating-reference-frames.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[73](73-equation-of-motion-near-earth-surface.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 72 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（48:30，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§10.2–10.3, pp. 388–393
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「質點」聽成「指點／值點／直點」、「慣性系」聽成「冠信息／慣性信息／飛慣信息／固案信息」、「假想力」聽成「加響力／加上力／加小力」、「真力」聽成「真例／真理」、「時變率」聽成「識變率／實變率／十變率」、「子題」聽成「詞題」、「微分」聽成「為分／尾分」、「腳標」聽成「角標」、「外積」聽成「外期」、「離心力項」聽成「離心立項」、「柯氏力」聽成「科室裡」、「$\vec\omega$」聽成「Om」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集推出轉動參考系裡的運動方程。做法是把位置向量在慣性系裡微分兩次，再把每一項換成轉動系看到的量。結果是：$m\vec a_{rot}$ 等於**真力**，再加**四項假想力**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 重要觀念：向量和參考系](#1-重要觀念向量和參考系)
- [2. 第一次微分：速度](#2-第一次微分速度)
- [3. 第二次微分：加速度](#3-第二次微分加速度)
- [4. 轉動參考系的運動方程](#4-轉動參考系的運動方程)
- [5. 四項假想力](#5-四項假想力)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 目標、重要觀念 | [▶ 00:00](https://youtu.be/LxuxGfm8KaI?t=0) | 課本沒有 |
| 複習：第一次微分 | [▶ 11:35](https://youtu.be/LxuxGfm8KaI?t=695) | Eqs. (10.1), (10.12), (10.14)–(10.17) (pp. 388–391) |
| 第二次微分 | [▶ 22:49](https://youtu.be/LxuxGfm8KaI?t=1369) | Eqs. (10.19)–(10.22) (pp. 391–392) |
| $\dot{\vec\omega}$ 在兩個系相同 | [▶ 33:14](https://youtu.be/LxuxGfm8KaI?t=1994) | Eq. (10.13) (p. 390) |
| 運動方程和假想力 | [▶ 39:00](https://youtu.be/LxuxGfm8KaI?t=2340) | Eqs. (10.23)–(10.25) (p. 392) |

> **符號**（照課本第 10 章，和前面講散射時不同）：
> - **有一撇** $'$ 是**慣性系**，沒有一撇是**轉動系**。
> - 下標 $f$（fixed）：相對於慣性系。課本把慣性系叫「固定系」。
> - 下標 $rot$（rotating）：相對於轉動系。課本寫 $r$。
> - $\vec r'$：質點在慣性系的位置向量。$\vec r$：質點在轉動系的位置向量。
> - $\vec R$：轉動系的原點在慣性系的位置向量。
> - $\vec\omega$：轉動系相對於慣性系的角速度。

---

## 1. 重要觀念：向量和參考系

[▶ 01:08](https://youtu.be/LxuxGfm8KaI?t=68)

**觀念一：向量定義清楚之後，就不依賴座標系。** 但也可以把它寫成任何一個座標系的分量：

$$
\vec A = A_1'\hat e_1' + A_2'\hat e_2' + A_3'\hat e_3' = A_1\hat e_1 + A_2\hat e_2 + A_3\hat e_3
$$

**觀念二：向量的「變化率」要說明是相對於誰。** 同一個 $\vec A$ 有兩個變化率：

$$
\left(\frac{d\vec A}{dt}\right)_f, \qquad \left(\frac{d\vec A}{dt}\right)_{rot}
$$

它們一般不相等。但每一個都是新的向量，定義清楚之後，也不依賴座標系。

（$dt$ 不用分是誰的。古典力學的時間是絕對的，所有參考系共用一個。）

**觀念三：可以再微分一次。** 每次都有兩種選擇，所以有四個新的向量：

| 第一次相對於 | 第二次相對於 | 寫法 | 物理意義 |
|---|---|---|---|
| 慣性系 | 慣性系 | $\left(\frac{d}{dt}\left(\frac{d\vec A}{dt}\right)_f\right)_f$ | 有 |
| 慣性系 | 轉動系 | $\left(\frac{d}{dt}\left(\frac{d\vec A}{dt}\right)_f\right)_{rot}$ | 可能沒有 |
| 轉動系 | 慣性系 | $\left(\frac{d}{dt}\left(\frac{d\vec A}{dt}\right)_{rot}\right)_f$ | 可能沒有 |
| 轉動系 | 轉動系 | $\left(\frac{d}{dt}\left(\frac{d\vec A}{dt}\right)_{rot}\right)_{rot}$ | 有 |

四個在數學上都有清楚的定義。混合的兩個，老師說可能沒有物理意義，但推導的過程會用到第三個。

---

## 2. 第一次微分：速度

[▶ 11:35](https://youtu.be/LxuxGfm8KaI?t=695)

看圖，三個位置向量的關係是

$$
\vec r' = \vec r + \vec R
$$

兩邊相對於**慣性系**微分，再用上一集的結果 $\left(\frac{d\vec r}{dt}\right)_f = \left(\frac{d\vec r}{dt}\right)_{rot} + \vec\omega\times\vec r$：

$$
\left(\frac{d\vec r'}{dt}\right)_f = \left(\frac{d\vec r}{dt}\right)_{rot} + \vec\omega\times\vec r + \left(\frac{d\vec R}{dt}\right)_f
$$

換成速度的符號：

$$
\boxed{\vec V_f = \vec V_{rot} + \vec\omega\times\vec r + \dot{\vec R}_f}
$$

- $\vec V_f$：質點相對於慣性系的速度。
- $\vec V_{rot}$：質點相對於轉動系的速度。
- $\dot{\vec R}_f$：轉動系的原點相對於慣性系的速度。

**其他向量** $\vec Q$（速度、角動量、力……）沒有參考點的問題，所以沒有 $\dot{\vec R}_f$ 這一項 [▶ 16:49](https://youtu.be/LxuxGfm8KaI?t=1009)：

$$
\boxed{\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{rot} + \vec\omega\times\vec Q}
$$

> 以下**不是逐字稿內容**，是依上面兩個式子推論的：$\vec r$ 自己也滿足 $\vec Q$ 的公式。多出 $\dot{\vec R}_f$，是因為等號左邊是 $\vec r'$，不是 $\vec r$，兩個向量從不同的原點出發。

---

## 3. 第二次微分：加速度

[▶ 22:49](https://youtu.be/LxuxGfm8KaI?t=1369)

把 $\vec V_f$ 的式子再相對於**慣性系**微分一次。$\vec\omega\times\vec r$ 要用乘積的微分法則，得到兩項：

$$
\left(\frac{d\vec V_f}{dt}\right)_f = \left(\frac{d\vec V_{rot}}{dt}\right)_f + \left(\dot{\vec\omega}\right)_f\times\vec r + \vec\omega\times\left(\frac{d\vec r}{dt}\right)_f + \ddot{\vec R}_f
$$

右邊有三個地方要換成轉動系的量。

**(1)** $\vec V_{rot}$ 不是位置向量，用 $\vec Q$ 的公式：

$$
\left(\frac{d\vec V_{rot}}{dt}\right)_f = \left(\frac{d\vec V_{rot}}{dt}\right)_{rot} + \vec\omega\times\vec V_{rot} = \vec a_{rot} + \vec\omega\times\vec V_{rot}
$$

**(2)** $\vec r$ 的變化率：

$$
\left(\frac{d\vec r}{dt}\right)_f = \vec V_{rot} + \vec\omega\times\vec r
$$

**(3)** $\vec\omega$ 也用 $\vec Q$ 的公式 [▶ 33:14](https://youtu.be/LxuxGfm8KaI?t=1994)：

$$
\left(\frac{d\vec\omega}{dt}\right)_f = \left(\frac{d\vec\omega}{dt}\right)_{rot} + \underbrace{\vec\omega\times\vec\omega}_{=\,0} = \left(\frac{d\vec\omega}{dt}\right)_{rot}
$$

$\dot{\vec\omega}$ 在兩個系**一樣**，所以下標可以省略。

全部代入：

$$
\vec a_f = \vec a_{rot} + \vec\omega\times\vec V_{rot} + \dot{\vec\omega}\times\vec r + \vec\omega\times\left(\vec V_{rot} + \vec\omega\times\vec r\right) + \ddot{\vec R}_f
$$

$\vec\omega\times\vec V_{rot}$ 出現**兩次**，合併成 2 倍：

$$
\boxed{\vec a_f = \vec a_{rot} + \vec\omega\times\left(\vec\omega\times\vec r\right) + 2\,\vec\omega\times\vec V_{rot} + \dot{\vec\omega}\times\vec r + \ddot{\vec R}_f}
$$

> 係數 2 的來源：一次來自 $\vec V_{rot}$ 的微分，一次來自 $\vec r$ 的微分。

---

## 4. 轉動參考系的運動方程

[▶ 39:00](https://youtu.be/LxuxGfm8KaI?t=2340)

牛頓第二定律在慣性系成立：$m\vec a_f = \vec F$，$\vec F$ 是**真力**的總和。把上式乘 $m$，再把 $m\vec a_{rot}$ 以外的項移到另一邊：

$$
\boxed{m\vec a_{rot} = \vec F - m\,\vec\omega\times\left(\vec\omega\times\vec r\right) - 2m\,\vec\omega\times\vec V_{rot} - m\,\dot{\vec\omega}\times\vec r - m\ddot{\vec R}_f}
$$

右邊第一項是真力，後面四項都是**假想力（fictitious force）**。老師說：「四假一真」。

> 老師抄到下一行時漏了 $\dot{\vec\omega}\times\vec r$ 這一項，後來用紅筆補上 [▶ 42:09](https://youtu.be/LxuxGfm8KaI?t=2529)。上面是補完之後的式子。

---

## 5. 四項假想力

[▶ 43:09](https://youtu.be/LxuxGfm8KaI?t=2589)

老師先簡單介紹，下一節課再仔細分析。

| 假想力 | 名稱 | 什麼時候出現 |
|---|---|---|
| $-m\ddot{\vec R}_f$ | 平移加速度造成的力 | 轉動系的原點有加速度。高中和大一學的就是這一項，方向和加速度相反 |
| $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$ | 離心力（centrifugal force） | 參考系在轉動 |
| $-m\,\dot{\vec\omega}\times\vec r$ | 老師沒有給名稱 | 轉動不均勻：$\vec\omega$ 的大小或方向改變 |
| $-2m\,\vec\omega\times\vec V_{rot}$ | 柯氏力（Coriolis force） | 質點相對於轉動系**有速度** |

【口頭】柯氏力可以解釋熱帶氣旋的方向：北半球都是反時針，南半球都是順時針 [▶ 45:14](https://youtu.be/LxuxGfm8KaI?t=2714)。

> 【課本補充】(pp. 392–393)
> - 離心力向外，離開轉軸。$\vec\omega\perp\vec r$ 時，大小是 $m\omega^2r$。
> - 柯氏力和速度成正比，質點不動就沒有柯氏力。
> - 這些不是一般意義的力。我們想在非慣性系裡也用「$F = ma$」的形式，才加上它們。
> - 課本把右邊全部合起來叫**有效力** $\vec F_{\text{eff}} = m\vec a_{rot}$，Eq. (10.25)。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 一般向量 | $\left(\frac{d\vec Q}{dt}\right)_f = \left(\frac{d\vec Q}{dt}\right)_{rot} + \vec\omega\times\vec Q$ | 變化率要說明相對於誰 |
| 位置 | $\vec r' = \vec r + \vec R$ | 兩個原點不同 |
| 速度 | $\vec V_f = \vec V_{rot} + \vec\omega\times\vec r + \dot{\vec R}_f$ | 相對於慣性系微分一次 |
| 角加速度 | $\left(\dot{\vec\omega}\right)_f = \left(\dot{\vec\omega}\right)_{rot}$ | $\vec\omega\times\vec\omega = 0$ |
| 加速度 | $\vec a_f = \vec a_{rot} + \vec\omega\times\left(\vec\omega\times\vec r\right) + 2\,\vec\omega\times\vec V_{rot} + \dot{\vec\omega}\times\vec r + \ddot{\vec R}_f$ | 2 倍來自兩個相同的項 |
| 運動方程 | $m\vec a_{rot} = \vec F$ 減去四項 | 一個真力，四個假想力 |
| 離心力 | $-m\,\vec\omega\times\left(\vec\omega\times\vec r\right)$ | 向外 |
| 柯氏力 | $-2m\,\vec\omega\times\vec V_{rot}$ | 有相對速度才有 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 四項假想力 | 第 73–74 集：用在地球表面，寫出地表附近的運動方程 |
| 轉動參考系 | 剛體的轉動（課本第 11 章） |

---

## 附：本集一句話總結

> **在慣性系裡把位置微分兩次，換成轉動系的量，再搬到右邊，就得到「一個真力加四個假想力」。**

---

*筆記依據林立教授「理論力學（二）」9-1 錄影逐字稿（whisper large-v3-turbo，48:30）、黑板影格與 `Thornton & Marion`（5th ed.）§§10.2–10.3 整理。*
