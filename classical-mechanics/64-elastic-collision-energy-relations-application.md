---
course: 理論力學（二）（中興大學物理系，林立）
episode: 64
lecture: 6-2（二粒子打靶彈性碰撞之應用，續）
date: —
video: https://youtu.be/7lqGcyUhM5g
notes: 課本 `Thornton & Marion` Ch. 9 §9.7 (pp. 352–355)
---

# 第 64 集 · 6-2：二粒子打靶彈性碰撞之應用（續） [▶ 影片](https://youtu.be/7lqGcyUhM5g)

← 上一集：[63](63-elastic-collision-energy-relations.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[65](65-inelastic-collisions-and-differential-cross-section.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 64 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（45:59，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.7, pp. 352–355
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\psi$」聽成「PuC／PoC／普系／普希／普世／普碎／ωc／Φ斯／Π」、「$\zeta$」聽成「Zeta」、「末動能」聽成「沒動能／磨動能／莫動能」、「末態」聽成「墨態」、「質心系」聽成「直行系」、「靶」聽成「把／拔／吧」、「打靶」聽成「打把／打板」、「套公式」聽成「逃公式」、「正負號」聽成「正复號／正符號」、「取負號」聽成「取符號」、「完全平方」聽成「完成平方」、「未知待解」聽成「未知代解」、「圖解法」聽成「竹接發」、「牛頓力學」聽成「牛轉力學」、「式子」聽成「柿子」等。以下正文依黑板影格還原，不再逐處標註。

> 把上一集的 $\theta$ 換成實驗室量得到的 $\psi$，得到子彈末動能的公式。加上其他四條，一共**五個公式**。應用：用已知的子彈去打未知的靶，量子彈的末動能，就能**算出靶的質量 $m_2$**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 把質心系的角度換成實驗室的角度](#1-把質心系的角度換成實驗室的角度)
- [2. 子彈的末動能](#2-子彈的末動能)
- [3. 正負號怎麼選](#3-正負號怎麼選)
- [4. 第五個公式](#4-第五個公式)
- [5. 五個公式總整理](#5-五個公式總整理)
- [6. 應用：量出靶的質量](#6-應用量出靶的質量)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 用 $\psi$ 表示 $\cos\theta$ | [▶ 00:31](https://youtu.be/7lqGcyUhM5g?t=31) | 課本沒有寫過程 |
| 子彈末動能公式 (iii) | [▶ 09:13](https://youtu.be/7lqGcyUhM5g?t=553) | Eq. (9.87b) (p. 354) |
| 正負號 | [▶ 20:25](https://youtu.be/7lqGcyUhM5g?t=1225) | §9.7 (p. 354) |
| 公式 (v) | [▶ 28:11](https://youtu.be/7lqGcyUhM5g?t=1691) | Eq. (9.90) (p. 354) |
| 五個公式總整理 | [▶ 34:45](https://youtu.be/7lqGcyUhM5g?t=2085) | Eqs. (9.80)–(9.90) (pp. 353–354) |
| 應用 | [▶ 36:18](https://youtu.be/7lqGcyUhM5g?t=2178) | §9.7 (pp. 354–355) |

---

## 1. 把質心系的角度換成實驗室的角度

[▶ 00:31](https://youtu.be/7lqGcyUhM5g?t=31)

[上一集](63-elastic-collision-energy-relations.md)得到（$KE_i$ 是實驗室系的初始總動能）：

$$
\frac{KE_{1f}}{KE_i} = 1 - \frac{2m_1m_2}{\left(m_1 + m_2\right)^2}\left(1 - \cos\theta\right)
$$

但 $\theta$ 是質心系的角度，實驗量不到，要換成 $\psi$。從兩個角度的關係出發：

$$
\frac{\sin\psi}{\cos\psi} = \frac{\sin\theta}{\cos\theta + \frac{m_1}{m_2}} \quad\Longrightarrow\quad \sin\psi\left(\cos\theta + \frac{m_1}{m_2}\right) = \cos\psi\sin\theta
$$

兩邊平方，用 $\sin^2\theta = 1 - \cos^2\theta$，整理成 $\cos\theta$ 的**二次方程**：

$$
\cos^2\theta + 2\frac{m_1}{m_2}\sin^2\psi\cos\theta + \frac{m_1^2}{m_2^2}\sin^2\psi - \cos^2\psi = 0
$$

代入二次方程的公式解：

$$
\cos\theta = -\frac{m_1}{m_2}\sin^2\psi \pm \sqrt{\frac{m_1^2}{m_2^2}\sin^4\psi - \frac{m_1^2}{m_2^2}\sin^2\psi + \cos^2\psi}
$$

根號裡，用 $\sin^4\psi - \sin^2\psi = -\sin^2\psi\cos^2\psi$，提出 $\cos^2\psi$：

$$
\boxed{\cos\theta = -\frac{m_1}{m_2}\sin^2\psi \pm \cos\psi\sqrt{1 - \frac{m_1^2}{m_2^2}\sin^2\psi}}
$$

> $\psi$ 在 $0$ 到 $\pi$ 之間，$\cos\psi$ 可正可負。這裡提出來的是 $\cos\psi$ 本身，**不是**它的絕對值，所以它自己帶著正負號，和前面的 $\pm$ 是兩回事。

---

## 2. 子彈的末動能

[▶ 09:13](https://youtu.be/7lqGcyUhM5g?t=553)

把 $\cos\theta$ 代入：

$$
\begin{aligned}
\frac{KE_{1f}}{KE_i} &= \frac{1}{\left(m_1 + m_2\right)^2}\left[m_1^2 + m_2^2 - 2m_1^2\sin^2\psi \pm 2m_1m_2\cos\psi\sqrt{1 - \frac{m_1^2}{m_2^2}\sin^2\psi}\right] \\
&= \frac{m_1^2}{\left(m_1 + m_2\right)^2}\left[1 + \frac{m_2^2}{m_1^2} - 2\sin^2\psi \pm 2\cos\psi\sqrt{\frac{m_2^2}{m_1^2} - \sin^2\psi}\right]
\end{aligned}
$$

把其中一個 $-\sin^2\psi$ 寫成 $-\left(1 - \cos^2\psi\right)$，就和前面的 $1$ 消掉：

$$
\frac{KE_{1f}}{KE_i} = \frac{m_1^2}{\left(m_1 + m_2\right)^2}\left[\cos^2\psi \pm 2\cos\psi\sqrt{\frac{m_2^2}{m_1^2} - \sin^2\psi} + \left(\frac{m_2^2}{m_1^2} - \sin^2\psi\right)\right]
$$

括號裡剛好是**完全平方**：

$$
\boxed{\frac{KE_{1f}}{KE_i} = \frac{m_1^2}{\left(m_1 + m_2\right)^2}\left(\cos\psi \pm \sqrt{\frac{m_2^2}{m_1^2} - \sin^2\psi}\right)^2} \qquad \text{(iii)}
$$

右邊的角度終於是實驗室系的 $\psi$ 了。

---

## 3. 正負號怎麼選

[▶ 20:25](https://youtu.be/7lqGcyUhM5g?t=1225)

| 情況 | $\theta$ 和 $\psi$ | $\pm$ 怎麼選 |
|---|---|---|
| $m_1 < m_2$（子彈較輕） | 一對一，都從 $0$ 到 $\pi$ | **只能取 $+$** |
| $m_1 > m_2$（子彈較重） | 二對一，$\psi$ 從 $0$ 到 $\psi_{\max}$ 再回到 $0$ | **兩個都可以** |

**為什麼 $m_1 < m_2$ 只能取 $+$？** 用 $\psi = \pi$ 檢查，這時 $\theta$ 也要是 $\pi$，所以 $\cos\theta = -1$：

- 取 $+$：$\cos\theta = 0 + \cos\pi = -1$，對。
- 取 $-$：$\cos\theta = 0 - \cos\pi = +1$，不對。

$m_1 > m_2$ 時，同一個 $\psi$ 對應兩個 $\theta$，所以兩個符號各對應一個。這裡黑板寫的是 $\psi_{\max} = \sin^{-1}\left(\frac{m_2}{m_1}\right)$，和課本相同，也等於更正了[第 62 集](62-target-elastic-collision-continued.md#1-情況二的最大散射角)黑板上的 $\tan^{-1}$。

> 以下**不是逐字稿內容**，是依 (iii) 式推論的：$m_1 = m_2$ 時，根號變成 $\cos\psi$（這時 $0 \le \psi \le \frac{\pi}{2}$）。取 $+$ 得到 $\frac{KE_{1f}}{KE_i} = \cos^2\psi$，和課本 Eq. (9.89a) (p. 354) 相同。取 $-$ 得到 $0$，對應正面對撞後子彈停下來。

---

## 4. 第五個公式

[▶ 28:11](https://youtu.be/7lqGcyUhM5g?t=1691)

從速度的向量圖，看垂直於入射方向的分量：

$$
\begin{cases}
\lvert\vec v_{1f}\rvert\sin\psi = \lvert\vec v_{1f}{}'\rvert\sin\theta \\
\lvert\vec v_{2f}\rvert\sin\zeta = \lvert\vec v_{2f}{}'\rvert\sin\left(\pi - \theta\right) = \lvert\vec v_{2f}{}'\rvert\sin\theta
\end{cases}
$$

兩式相除。質心系裡速率和質量成反比：

$$
\frac{\lvert\vec v_{1f}\rvert\sin\psi}{\lvert\vec v_{2f}\rvert\sin\zeta} = \frac{\lvert\vec v_{1f}{}'\rvert}{\lvert\vec v_{2f}{}'\rvert} = \frac{m_2}{m_1}
$$

再用 $\lvert\vec v_{1f}\rvert = \sqrt{\frac{2KE_{1f}}{m_1}}$、$\lvert\vec v_{2f}\rvert = \sqrt{\frac{2KE_{2f}}{m_2}}$ 換成動能：

$$
\boxed{\sqrt{\frac{m_1KE_{1f}}{m_2KE_{2f}}} = \frac{\sin\zeta}{\sin\psi}} \qquad \text{(v)}
$$

---

## 5. 五個公式總整理

[▶ 34:45](https://youtu.be/7lqGcyUhM5g?t=2085)

| 編號 | 參考系 | 公式 |
|---|---|---|
| (i) | 質心系，子彈 | $KE_{1f}{}' = \left(\frac{m_2}{m_1 + m_2}\right)^2KE_i$ |
| (ii) | 質心系，靶 | $KE_{2f}{}' = \frac{m_1m_2}{\left(m_1 + m_2\right)^2}KE_i$ |
| (iii) | 實驗室系，子彈 | $KE_{1f} = \left(\frac{m_1}{m_1 + m_2}\right)^2\left(\cos\psi \pm \sqrt{\frac{m_2^2}{m_1^2} - \sin^2\psi}\right)^2KE_i$ |
| (iv) | 實驗室系，靶 | $KE_{2f} = \frac{4m_1m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta \cdot KE_i$ |
| (v) | 實驗室系 | $\sqrt{\frac{m_1KE_{1f}}{m_2KE_{2f}}} = \frac{\sin\zeta}{\sin\psi}$ |

注意：$KE_i$ 一律是**實驗室系**的初始總動能，(i)、(ii) 也一樣。

> **黑板漏字**：總整理的黑板上，(iii) 式的大括號**漏了平方**。前面推導的黑板有寫，課本 Eq. (9.87b) (p. 354) 也有。

---

## 6. 應用：量出靶的質量

[▶ 36:18](https://youtu.be/7lqGcyUhM5g?t=2178)

想知道某種物質的性質，就把它做成**靶**，用已經很了解的粒子當**子彈**去打。(iii) 式裡：

| 量 | 怎麼知道 |
|---|---|
| $KE_i$ | 子彈是我打的，已知 |
| $m_1$ | 子彈是我挑的，已知 |
| $\psi$ | 探測器放在哪個角度，由我選 |
| $KE_{1f}$ | 探測器量到的 |
| $m_2$ | **唯一的未知數，可以算出來** |

> 以下**不是逐字稿內容**，是把老師舉的例子 $\psi = \frac{\pi}{2}$ 代入 (iii) 推論的。這時 $\cos\psi = 0$，而且要 $m_2 > m_1$ 才量得到子彈：
> $$\frac{KE_{1f}}{KE_i} = \frac{m_1^2}{\left(m_1 + m_2\right)^2}\left(\frac{m_2^2}{m_1^2} - 1\right) = \frac{m_2 - m_1}{m_2 + m_1} \quad\Longrightarrow\quad m_2 = m_1\frac{KE_i + KE_{1f}}{KE_i - KE_{1f}}$$
> 例如 $m_2 = 2m_1$ 時，$\frac{KE_{1f}}{KE_i} = \frac{1}{3}$，和課本 Fig. 9-15 (p. 355) 的圖相符。

**要先確定是彈性碰撞**：[▶ 40:58](https://youtu.be/7lqGcyUhM5g?t=2458) 公式是在彈性碰撞的條件下推出來的，但實驗者不能控制碰撞是不是彈性。老師的檢查方法是：

1. 同時量子彈的 $\psi$、$KE_{1f}$，和靶的 $\zeta$、$KE_{2f}$。
2. 用 (iii) 算一次 $m_2$，用 (iv) 再算一次。
3. 兩個 $m_2$ 相同，才能相信是彈性碰撞，這個 $m_2$ 才能用。

老師原本想用 (v) 來檢查，但馬上發現 $m_2$ 還不知道，所以改用 (iii) 和 (iv)。

> 以下**不是逐字稿內容**，是依動量守恆推論的：老師說 (v) 也只在彈性碰撞時成立，但其實**非彈性碰撞也成立**（只要兩個粒子的種類和質量都沒變）。因為 $\sqrt{2mKE}$ 就是動量的大小，(v) 式等於 $\lvert\vec p_{1f}\rvert\sin\psi = \lvert\vec p_{2f}\rvert\sin\zeta$，也就是垂直方向的**動量守恆**。所以：
> - (v) **不能**用來檢查是不是彈性碰撞，但可以用來算 $m_2$。
> - 最直接的檢查是看動能守不守恆：$KE_{1f} + KE_{2f}$ 是不是等於 $KE_i$。

【口頭】對撞、非彈性碰撞也能推出類似的公式，只是更複雜。

> 【課本補充】靶裡如果有好幾種質量，同一個角度會量到**好幾群**不同能量的子彈，每一群對應一個 $m_2$。這個方法可以分析材料的成分，例如空氣污染物 (pp. 354–355)。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| $\theta$ 換成 $\psi$ | $\cos\theta = -\frac{m_1}{m_2}\sin^2\psi \pm \cos\psi\sqrt{1 - \frac{m_1^2}{m_2^2}\sin^2\psi}$ | $\tan\psi$ 的關係式平方，解二次方程 |
| 子彈的末動能 | $\frac{KE_{1f}}{KE_i} = \frac{m_1^2}{\left(m_1 + m_2\right)^2}\left(\cos\psi \pm \sqrt{\frac{m_2^2}{m_1^2} - \sin^2\psi}\right)^2$ | 湊成完全平方 |
| 正負號 | $m_1 < m_2$ 只取 $+$；$m_1 > m_2$ 都可以 | 用 $\psi = \pi$ 檢查；二對一 |
| 靶的末動能 | $\frac{KE_{2f}}{KE_i} = \frac{4m_1m_2}{\left(m_1 + m_2\right)^2}\cos^2\zeta$ | 上一集的結果 |
| 公式 (v) | $\sqrt{\frac{m_1KE_{1f}}{m_2KE_{2f}}} = \frac{\sin\zeta}{\sin\psi}$ | 垂直分量相除，等於動量守恆 |
| 應用 | 量 $KE_{1f}$，算出 $m_2$ | 要先確定是彈性碰撞 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\psi$ 和 $\theta$ 的換算 | [第 65 集（6-3）](65-inelastic-collisions-and-differential-cross-section.md)起：微分散射截面 |

---

## 附：本集一句話總結

> **把 $\theta$ 換成量得到的 $\psi$，就能用子彈的末動能，算出靶的質量。**

---

*筆記依據林立教授「理論力學（二）」6-2 錄影逐字稿（whisper large-v3-turbo，45:59）、黑板影格與 `Thornton & Marion`（5th ed.）§9.7 整理。*
