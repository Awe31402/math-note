---
course: 理論力學（二）（中興大學物理系，林立）
episode: 68
lecture: 7-3（微分散射截面之計算，續）
date: —
video: https://youtu.be/Rwap4ZW1QwQ
notes: 課本 `Thornton & Marion` Ch. 9 §9.9 (pp. 366–367)
---

# 第 68 集 · 7-3：微分散射截面之計算（續） [▶ 影片](https://youtu.be/Rwap4ZW1QwQ)

← 上一集：[67](67-computing-differential-cross-section.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[69](69-rutherford-scattering-setup.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 68 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（49:10，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.9, pp. 366–367
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\psi$」聽成「普C／PuC／普希／普系／ωc／πc／ίC」、「$\phi$」聽成「費／p／V」、「$2\pi$」聽成「二排／二拍」、「散射截面」聽成「散射界面／散射解面」、「質心系」聽成「直心系／直星系／執行系／實心系」、「聯心力」聽成「聯繫力」、「軸對稱」聽成「軸隊上」、「方位角」聽成「方位照／方位叫」、「打靶」聽成「打把」、「成反比」聽成「乘反比」、「連鎖律」聽成「連鎖率」、「和差化積」聽成「核叉化機／激化核差／核差化基」、「後見之明」聽成「後見之名」、「例題」聽成「立體」等。以下正文依黑板影格還原，不再逐處標註。

> 上一集說：在折合質量系算比較容易，算完再轉回實驗室系。這一集推出**轉換公式**。兩個方向各有一個好用的式子。其中最重要的是從折合質量系轉到實驗室系：$\sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\left(x\cos\psi + \sqrt{1 - x^2\sin^2\psi}\right)^2}{\sqrt{1 - x^2\sin^2\psi}}$，$x = \frac{m_1}{m_2}$。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 聯心力時的轉換式](#1-聯心力時的轉換式)
- [2. 計算角度的微分](#2-計算角度的微分)
- [3. 從實驗室系轉到折合質量系](#3-從實驗室系轉到折合質量系)
- [4. 從折合質量系轉到實驗室系](#4-從折合質量系轉到實驗室系)
- [5. 為什麼只取正根](#5-為什麼只取正根)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 聯心力時的轉換式 | [▶ 00:00](https://youtu.be/Rwap4ZW1QwQ?t=0) | Eqs. (9.124)–(9.125) (p. 366) |
| 計算 $\frac{d\theta'}{d\psi}$ | [▶ 05:09](https://youtu.be/Rwap4ZW1QwQ?t=309) | Eqs. (9.126)–(9.127) (p. 366) |
| 實驗室系 → 折合質量系 | [▶ 20:57](https://youtu.be/Rwap4ZW1QwQ?t=1257) | 課本沒有 |
| 折合質量系 → 實驗室系 | [▶ 33:45](https://youtu.be/Rwap4ZW1QwQ?t=2025) | Eqs. (9.128)–(9.130) (p. 367) |

> **符號**（同[第 66 集](66-cross-sections-in-reduced-mass-and-cm-frames.md)）：沒有一撇是實驗室系，一撇 $'$ 是折合質量系，下標 $CM$ 是質心系。因為 $\theta_{CM} = \theta'$、$\sigma_{CM} = \sigma'$，以下只寫折合質量系。課本用 $\theta$ 和 $\sigma\left(\theta\right)$ 表示質心系。

---

## 1. 聯心力時的轉換式

[▶ 00:00](https://youtu.be/Rwap4ZW1QwQ?t=0)

上一集得到，三個參考系的 $d\sigma$ 相等：

$$
\sigma\left(\psi\right)d\Omega = \sigma'\left(\theta'\right)d\Omega' = \sigma_{CM}\left(\theta_{CM}\right)d\Omega_{CM}
$$

**補充：三個系的 $\phi$ 都相同。** $\phi$ 是在垂直於入射線的平面上繞圈的角度。三個參考系之間只沿著入射線相對運動，所以 $\phi$ 不受影響：

$$
\phi = \phi' = \phi_{CM}
$$

聯心力有軸對稱，$\sigma$ 和 $\phi$ 無關。對 $\phi$ 積分一圈，每一邊都得到 $2\pi$，可以消掉：

$$
\sigma\left(\psi\right)\sin\psi\,d\psi = \sigma'\left(\theta'\right)\sin\theta'\,d\theta'
$$

$$
\boxed{\sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\sin\theta'}{\sin\psi}\frac{d\theta'}{d\psi}}
$$

接下來的關鍵是算出 $\frac{d\theta'}{d\psi}$。

---

## 2. 計算角度的微分

[▶ 05:09](https://youtu.be/Rwap4ZW1QwQ?t=309)

用[圖解法](61-graphical-analysis-of-elastic-collisions.md)的三角形：三邊是 $\vec V_{CM}$、子彈在質心系的末速度、子彈在實驗室系的末速度 $\vec v_{1f}$。由**正弦定律**：

$$
\frac{\sin\left(\theta' - \psi\right)}{\sin\psi} = \frac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}\rvert_{CM}} = \frac{m_1}{m_2} \equiv x
$$

（$\lvert\vec v_{1f}\rvert_{CM}$ 是子彈在質心系的末速率。打靶、彈性、質心系速率和質量成反比，三個條件都用到了。）

把 $\sin\left(\theta' - \psi\right) = x\sin\psi$ 兩邊對 $\psi$ 微分：

$$
\cos\left(\theta' - \psi\right)\left(\frac{d\theta'}{d\psi} - 1\right) = x\cos\psi
$$

解出 $\frac{d\theta'}{d\psi}$，再代回 $x = \frac{\sin\left(\theta' - \psi\right)}{\sin\psi}$：

$$
\begin{aligned}
\frac{d\theta'}{d\psi} &= \frac{x\cos\psi}{\cos\left(\theta' - \psi\right)} + 1 \\
&= \frac{\sin\left(\theta' - \psi\right)\cos\psi + \cos\left(\theta' - \psi\right)\sin\psi}{\sin\psi\cos\left(\theta' - \psi\right)} \\
&= \frac{\sin\theta'}{\sin\psi\cos\left(\theta' - \psi\right)}
\end{aligned}
$$

代回第 1 節的式子：

$$
\boxed{\sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\sin^2\theta'}{\cos\left(\theta' - \psi\right)\sin^2\psi}} \qquad (*)
$$

這個式子是對的，但**不好用**：$\psi$ 和 $\theta'$ 混在一起。好用的式子，轉換因子裡應該只有一種角度。下面兩節各做一個。

---

## 3. 從實驗室系轉到折合質量系

[▶ 20:57](https://youtu.be/Rwap4ZW1QwQ?t=1257)

**目標**：轉換因子裡只留 $\theta'$，所以要把 $\sin^2\psi$ 和 $\cos\left(\theta' - \psi\right)$ 換掉。

**第一步，求 $\sin^2\psi$。** 把正弦定律的式子展開：

$$
\sin\theta'\cos\psi - \cos\theta'\sin\psi = x\sin\psi \quad\Longrightarrow\quad \sin\theta'\cos\psi = \left(x + \cos\theta'\right)\sin\psi
$$

兩邊平方，用 $\cos^2\psi = 1 - \sin^2\psi$：

$$
\sin^2\psi = \frac{\sin^2\theta'}{\sin^2\theta' + \left(x + \cos\theta'\right)^2} = \frac{\sin^2\theta'}{1 + 2x\cos\theta' + x^2}
$$

**第二步，求 $\cos\left(\theta' - \psi\right)$**（取正根，原因見[第 5 節](#5-為什麼只取正根)）：

$$
\begin{aligned}
\cos\left(\theta' - \psi\right) &= \sqrt{1 - x^2\sin^2\psi} = \sqrt{\frac{1 + 2x\cos\theta' + x^2 - x^2\sin^2\theta'}{1 + 2x\cos\theta' + x^2}} \\
&= \sqrt{\frac{\left(1 + x\cos\theta'\right)^2}{1 + 2x\cos\theta' + x^2}} = \frac{1 + x\cos\theta'}{\sqrt{1 + 2x\cos\theta' + x^2}}
\end{aligned}
$$

**第三步，代回 $(*)$**，$\sin^2\theta'$ 消掉：

$$
\boxed{\sigma'\left(\theta'\right) = \sigma\left(\psi\right)\frac{1 + x\cos\theta'}{\left(1 + 2x\cos\theta' + x^2\right)^{3/2}}, \qquad \psi = \tan^{-1}\left(\frac{\sin\theta'}{\cos\theta' + x}\right)}
$$

知道 $\sigma\left(\psi\right)$，把 $\psi$ 換成 $\theta'$，右邊就全部是 $\theta'$ 的函數。

---

## 4. 從折合質量系轉到實驗室系

[▶ 33:45](https://youtu.be/Rwap4ZW1QwQ?t=2025)

這個方向才是我們**真正要的**：先算出 $\sigma'\left(\theta'\right)$，再轉成實驗量得到的 $\sigma\left(\psi\right)$。

**第一步，求 $\frac{\sin\theta'}{\sin\psi}$。** 把 $\sin\theta'$ 寫成 $\sin\left[\left(\theta' - \psi\right) + \psi\right]$ 展開，再除以 $\sin\psi$：

$$
\frac{\sin\theta'}{\sin\psi} = \frac{\sin\left(\theta' - \psi\right)}{\sin\psi}\cos\psi + \cos\left(\theta' - \psi\right) = x\cos\psi + \cos\left(\theta' - \psi\right)
$$

> 黑板的寫法不同：先在 $\sin\left(\theta' - \psi\right) = x\sin\psi$ 的兩邊除以 $\sin\psi$、乘 $\cos\psi$，再加上 $\cos\left(\theta' - \psi\right)$，然後把左邊全部展開，一項一項消掉，剩下 $\frac{\sin\theta'}{\sin\psi}$。結果相同，課本也是這樣做 (p. 366)。

**第二步，求 $\cos\left(\theta' - \psi\right)$。** 由 $\sin\left(\theta' - \psi\right) = x\sin\psi$，取正根：

$$
\cos\left(\theta' - \psi\right) = \sqrt{1 - x^2\sin^2\psi}
$$

**第三步，代回 $(*)$**：

$$
\boxed{\sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\left(x\cos\psi + \sqrt{1 - x^2\sin^2\psi}\right)^2}{\sqrt{1 - x^2\sin^2\psi}}, \qquad \theta' = \psi + \sin^{-1}\left(x\sin\psi\right)}
$$

把 $\sigma'\left(\theta'\right)$ 裡的 $\theta'$ 換成 $\psi + \sin^{-1}\left(x\sin\psi\right)$，右邊就全部是 $\psi$ 的函數。

> 【課本補充】兩個特例 (p. 367)：
> - $m_1 = m_2$（$x = 1$）：$\sigma\left(\psi\right) = 4\cos\psi \cdot \sigma'\left(\theta' = 2\psi\right)$，Eq. (9.131)。
> - $m_1 \ll m_2$（$x \approx 0$）：$\sigma\left(\psi\right) \approx \sigma'\left(\theta' = \psi\right)$，Eq. (9.132)。靶很重，幾乎不動，兩個系就沒有差別。
>
> 非彈性碰撞也能用這些公式，只要把 $x$ 改成 $\frac{\lvert\vec V_{CM}\rvert}{\lvert\vec v_{1f}\rvert_{CM}}$，不再是 $\frac{m_1}{m_2}$（p. 367 註腳）。

---

## 5. 為什麼只取正根

老師把這一題留給大家想。

> 以下**不是逐字稿內容**，是依圖解法的三角形推論的：
> - $\theta' - \psi$ 是三角形的一個內角，在 $\vec v_{1f}$ 的尖端，對邊是 $\vec V_{CM}$。
> - $m_1 < m_2$（$x < 1$）時，$\lvert\vec V_{CM}\rvert$ 比圓的半徑短，所以它不是最長邊。短邊對的角一定是**銳角**，所以 $\cos\left(\theta' - \psi\right) > 0$，只取正根。
> - 從結果也看得出來：$x < 1$ 時，$1 + x\cos\theta'$ 永遠是正的。

> **⚠️ 適用範圍**：以下也**不是逐字稿內容**，是推論。$m_1 > m_2$（$x > 1$）時，「只取正根」**不一定對**：
> - 同一個 $\psi$ 對應兩個 $\theta'$（[第 62 集](62-target-elastic-collision-continued.md)）。過了 $\psi_{\max}$ 之後的那一個，$\theta' - \psi$ 是鈍角，要取**負根**。
> - 那一段的 $\frac{d\theta'}{d\psi}$ 是負的，$\sigma$ 是正數，所以要加絕對值。
> - 實驗室在 $\psi$ 方向量到的，是兩個 $\theta'$ 的貢獻**相加**。
>
> 課本也註明，這些公式只適用於一般的情形 $x < 1$，Eq. (9.128) 和註腳 (p. 367)。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 方位角 | $\phi = \phi' = \phi_{CM}$ | 參考系只沿入射線相對運動 |
| 聯心力的轉換 | $\sigma\left(\psi\right)\sin\psi\,d\psi = \sigma'\left(\theta'\right)\sin\theta'\,d\theta'$ | 對 $\phi$ 積分，消掉 $2\pi$ |
| 角度關係 | $\sin\left(\theta' - \psi\right) = x\sin\psi$，$x = \frac{m_1}{m_2}$ | 正弦定律 |
| 角度的微分 | $\frac{d\theta'}{d\psi} = \frac{\sin\theta'}{\sin\psi\cos\left(\theta' - \psi\right)}$ | 對 $\psi$ 微分，再用和角公式 |
| 實驗室系 → 折合質量系 | $\sigma'\left(\theta'\right) = \sigma\left(\psi\right)\frac{1 + x\cos\theta'}{\left(1 + 2x\cos\theta' + x^2\right)^{3/2}}$ | 因子只有 $\theta'$ |
| 折合質量系 → 實驗室系 | $\sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\left(x\cos\psi + \sqrt{1 - x^2\sin^2\psi}\right)^2}{\sqrt{1 - x^2\sin^2\psi}}$ | 因子只有 $\psi$ |
| 適用範圍 | $x < 1$ | $x > 1$ 要處理二對一 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 折合質量系 → 實驗室系的公式 | [第 69 集（8-1）](69-rutherford-scattering-setup.md)、第 70 集（8-2）：拉塞福散射，實際計算一個聯心力的例子 |

---

## 附：本集一句話總結

> **直接在實驗室系算不容易，所以先算 $\sigma'\left(\theta'\right)$，再乘上只和質量比、角度有關的因子，就得到 $\sigma\left(\psi\right)$。**

---

*筆記依據林立教授「理論力學（二）」7-3 錄影逐字稿（whisper large-v3-turbo，49:10）、黑板影格與 `Thornton & Marion`（5th ed.）§9.9 整理。*
