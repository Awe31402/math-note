---
course: 理論力學（二）（中興大學物理系，林立）
episode: 70
lecture: 8-2（拉塞福散射，續）
date: —
video: https://youtu.be/5xVr-mhZnCU
notes: 課本 `Thornton & Marion` Ch. 9 §9.10 (pp. 369–371)
---

# 第 70 集 · 8-2：拉塞福散射（續） [▶ 影片](https://youtu.be/5xVr-mhZnCU)

← 上一集：[69](69-rutherford-scattering-setup.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[71](71-rotating-reference-frames.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 70 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（54:02，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.10, pp. 369–371
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉塞福」聽成「拉薩弗／拉塞浦／拉瑟斧」、「庫倫靜電力」聽成「酷輪靜電力」、「散射截面」聽成「散射界面／散射節面」、「聯心力」聽成「試煉性力／連心力」、「同性電荷」聽成「重慶電荷」、「$r_{\min}$」聽成「r面／二min／R mean」、「上下限」聽成「上下線」、「餘角公式」聽成「魚角公式／余教公式」、「連鎖律」聽成「連鎖率」、「長程力」聽成「長城力」、「正無窮大」聽成「正無重大」等。以下正文依黑板影格還原，不再逐處標註。

> 這一集把拉塞福散射算完。先做積分，得到撞擊參數和散射角的關係 $b = \frac{k}{2K_0'}\cot\frac{\theta'}{2}$，再得到微分散射截面 $\sigma'\left(\theta'\right) = \frac{k^2}{16K_0'^2}\frac{1}{\sin^4\left(\theta'/2\right)}$。總散射截面是**無限大**，因為庫倫力是長程力。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 列出前半段的積分](#1-列出前半段的積分)
- [2. 求最近距離](#2-求最近距離)
- [3. 做積分](#3-做積分)
- [4. 撞擊參數和散射角的關係](#4-撞擊參數和散射角的關係)
- [5. 微分散射截面](#5-微分散射截面)
- [6. 總散射截面](#6-總散射截面)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 列出積分 | [▶ 00:00](https://youtu.be/5xVr-mhZnCU?t=0) | Eqs. (9.136)–(9.137) (p. 369) |
| 求 $r_{\min}$ | [▶ 07:43](https://youtu.be/5xVr-mhZnCU?t=463) | 課本沒有寫出 |
| 做積分 | [▶ 14:01](https://youtu.be/5xVr-mhZnCU?t=841) | Eq. (9.138) (p. 369)，課本只寫結果 |
| $b$ 和 $\theta'$ 的關係 | [▶ 39:45](https://youtu.be/5xVr-mhZnCU?t=2385) | Eq. (9.139) (p. 370) |
| 微分散射截面 | [▶ 46:38](https://youtu.be/5xVr-mhZnCU?t=2798) | Eq. (9.140) (p. 370) |
| 總散射截面 | [▶ 50:03](https://youtu.be/5xVr-mhZnCU?t=3003) | Eq. (9.143) (p. 371) |

> **符號**：全部在**折合質量系**裡計算，靶固定在原點。
> - $\theta'$：散射角。$\Theta$：子彈位置的方位角（從 $z$ 軸量起）。兩者不同。
> - $\Theta_0$：子彈最靠近靶（$r = r_{\min}$）時的 $\Theta$。
> - $K_0'$：折合質量系的初動能，$K_0' = \frac12\mu\lvert\vec v_{1i}\rvert^2$。課本寫 $T_0'$。
> - $b$：撞擊參數。$k$：力的強度，排斥時 $k > 0$。

---

## 1. 列出前半段的積分

[▶ 00:00](https://youtu.be/5xVr-mhZnCU?t=0)

**拉塞福散射**：兩個點電荷之間的庫倫靜電力造成的散射。同性電荷互相排斥：

$$
U\left(r\right) = \frac{k}{r}, \qquad k > 0
$$

軌道對「離靶最近的那一點」左右對稱，所以只算**前半段**就夠了。上一集得到三件事：

$$
l = b\sqrt{2\mu K_0'}, \qquad E = K_0', \qquad \Theta_0 = \frac{\pi - \theta'}{2} + \theta' = \frac{\pi + \theta'}{2}
$$

（$E$ 守恆，等於初始值。一開始距離無限遠，位能是零，靶不動，所以只有子彈的動能。）

前半段 $r$ 變小，$\Theta$ 也變小，所以取正號：

$$
d\Theta = \frac{l/r^2}{\sqrt{2\mu\left[E - \frac{k}{r} - \frac{l^2}{2\mu r^2}\right]}}\,dr = \frac{b\sqrt{2\mu K_0'}/r^2}{\sqrt{2\mu\left[K_0' - \frac{k}{r} - \frac{b^2K_0'}{r^2}\right]}}\,dr
$$

兩邊積分。$\Theta$ 從 $\pi$ 到 $\Theta_0$，$r$ 從 $\infty$ 到 $r_{\min}$。兩邊的上下限都顛倒，負號互相消掉；$\sqrt{2\mu K_0'}$ 也消掉。左邊是 $\pi - \Theta_0 = \frac{\pi - \theta'}{2}$：

$$
\boxed{\frac{\pi - \theta'}{2} = \int_{r_{\min}}^{\infty}\frac{b/r^2}{\sqrt{1 - \frac{k}{K_0' r} - \frac{b^2}{r^2}}}\,dr}
$$

要做這個積分，先要知道 $r_{\min}$。

> 老師先把一個 $r$ 乘進根號裡，後來說沒有必要，改回上面的形式 [▶ 12:58](https://youtu.be/5xVr-mhZnCU?t=778)。課本 Eq. (9.137) 用的是乘進去的形式，兩者相等。

---

## 2. 求最近距離

[▶ 07:43](https://youtu.be/5xVr-mhZnCU?t=463)

用能量守恆。在 $r = r_{\min}$ 的瞬間 $\dot r = 0$：

$$
K_0' = E = \frac12\mu\dot r^2 + \frac{l^2}{2\mu r^2} + \frac{k}{r} = 0 + \frac{b^2K_0'}{r_{\min}^2} + \frac{k}{r_{\min}}
$$

兩邊乘 $r_{\min}^2$，整理成二次方程式：

$$
K_0' r_{\min}^2 - k\,r_{\min} - b^2K_0' = 0
$$

$$
\boxed{r_{\min} = \frac{k + \sqrt{k^2 + 4b^2K_0'^2}}{2K_0'}}
$$

根號比 $k$ 大，取負號會得到負的距離，所以**只取正號**。

> **黑板筆誤**：二次方程式的最後一項，黑板寫成 $bK_0'$，漏了平方，應該是 $b^2K_0'$。下一行的 $r_{\min}$ 是對的。

---

## 3. 做積分

### 3.1 第一次變數變換

[▶ 14:01](https://youtu.be/5xVr-mhZnCU?t=841)

令 $u = \frac{1}{r}$，$du = -\frac{dr}{r^2}$。$r = \infty$ 對應 $u = 0$，$r = r_{\min}$ 對應 $u = \frac{1}{r_{\min}}$。負號用來顛倒上下限：

$$
\frac{\pi - \theta'}{2} = \int_0^{1/r_{\min}}\frac{b\,du}{\sqrt{1 - \frac{k}{K_0'}u - b^2u^2}}
$$

### 3.2 配成完全平方

[▶ 18:24](https://youtu.be/5xVr-mhZnCU?t=1104)

在根號裡加上再減去同一項 $\frac{k^2}{4K_0'^2b^2}$：

$$
1 - \frac{k}{K_0'}u - b^2u^2 = \left(1 + \frac{k^2}{4K_0'^2b^2}\right) - b^2\left(u + \frac{k}{2K_0'b^2}\right)^2
$$

把常數 $1 + \frac{k^2}{4K_0'^2b^2}$ 提到根號外：

$$
\frac{\pi - \theta'}{2} = \frac{b}{\sqrt{1 + \frac{k^2}{4K_0'^2b^2}}}\int_0^{1/r_{\min}}\frac{du}{\sqrt{1 - \frac{b^2}{1 + \frac{k^2}{4K_0'^2b^2}}\left(u + \frac{k}{2K_0'b^2}\right)^2}}
$$

### 3.3 第二次變數變換

[▶ 23:40](https://youtu.be/5xVr-mhZnCU?t=1420)

$$
u' = \frac{b}{\sqrt{1 + \frac{k^2}{4K_0'^2b^2}}}\left(u + \frac{k}{2K_0'b^2}\right)
$$

$du'$ 剛好把前面的常數吸收掉：

$$
\frac{\pi - \theta'}{2} = \int_{u_1}^{u_2}\frac{du'}{\sqrt{1 - u'^2}}
$$

**下限 $u_1$**：代入 $u = 0$。

$$
u_1 = \frac{b}{\sqrt{1 + \frac{k^2}{4K_0'^2b^2}}}\cdot\frac{k}{2K_0'b^2} = \frac{k}{\sqrt{k^2 + 4K_0'^2b^2}}
$$

**上限 $u_2$**：代入 $u = \frac{1}{r_{\min}}$ [▶ 30:50](https://youtu.be/5xVr-mhZnCU?t=1850)。先把 $\frac{1}{r_{\min}}$ 的分母有理化：

$$
\frac{1}{r_{\min}} = \frac{2K_0'}{k + \sqrt{k^2 + 4K_0'^2b^2}} = \frac{\sqrt{k^2 + 4K_0'^2b^2} - k}{2K_0'b^2}
$$

加上 $\frac{k}{2K_0'b^2}$，含 $k$ 的項消掉：

$$
u_2 = \frac{b}{\sqrt{1 + \frac{k^2}{4K_0'^2b^2}}}\cdot\frac{\sqrt{k^2 + 4K_0'^2b^2}}{2K_0'b^2} = 1
$$

【口頭】算了一大堆，上限就是 1。老師說：「有沒有受騙上當的感覺？」

---

## 4. 撞擊參數和散射角的關係

[▶ 37:17](https://youtu.be/5xVr-mhZnCU?t=2237)

$$
\frac{\pi - \theta'}{2} = \left[-\cos^{-1}u'\right]_{u_1}^{1} = 0 + \cos^{-1}\left(\frac{k}{\sqrt{k^2 + 4K_0'^2b^2}}\right)
$$

兩邊取 $\cos$：

$$
\cos\left(\frac{\pi - \theta'}{2}\right) = \sin\frac{\theta'}{2} = \frac{k}{\sqrt{k^2 + 4K_0'^2b^2}}
$$

畫一個直角三角形 [▶ 39:45](https://youtu.be/5xVr-mhZnCU?t=2385)：角 $\frac{\pi - \theta'}{2}$ 的鄰邊是 $k$，斜邊是 $\sqrt{k^2 + 4K_0'^2b^2}$，所以對邊是 $2K_0'b$。因此

$$
\tan\left(\frac{\pi - \theta'}{2}\right) = \cot\frac{\theta'}{2} = \frac{2K_0'b}{k}
$$

$$
\boxed{b = \frac{k}{2K_0'}\cot\frac{\theta'}{2}}
$$

這就是我們要的關係。$b$ 越大（離靶越遠），$\theta'$ 越小（偏得越少）。

---

## 5. 微分散射截面

[▶ 43:09](https://youtu.be/5xVr-mhZnCU?t=2589)

對 $\theta'$ 微分：

$$
\frac{db}{d\theta'} = -\frac{k}{4K_0'}\frac{1}{\sin^2\left(\theta'/2\right)} < 0
$$

排斥力果然是負的，所以公式裡要取絕對值。代入 $\sigma' = \frac{b}{\sin\theta'}\left\lvert\frac{db}{d\theta'}\right\rvert$，再用 $\sin\theta' = 2\sin\frac{\theta'}{2}\cos\frac{\theta'}{2}$：

$$
\sigma'\left(\theta'\right) = \frac{\frac{k}{2K_0'}\cot\frac{\theta'}{2}}{2\sin\frac{\theta'}{2}\cos\frac{\theta'}{2}}\cdot\frac{k}{4K_0'}\frac{1}{\sin^2\left(\theta'/2\right)}
$$

$$
\boxed{\sigma'\left(\theta'\right) = \sigma_{CM}\left(\theta_{CM} = \theta'\right) = \frac{k^2}{16K_0'^2}\frac{1}{\sin^4\left(\theta'/2\right)}}
$$

這就是**拉塞福散射公式（Rutherford scattering formula）**。

要得到實驗室系的 $\sigma\left(\psi\right)$，把它代入[第 68 集](68-computing-differential-cross-section-continued.md#4-從折合質量系轉到實驗室系)的第二個轉換式。老師沒有寫出結果。

> 【課本補充】(pp. 370–371)
> - 公式裡是 $k^2$，和 $k$ 的正負無關。所以**吸引力和排斥力的結果一樣**。
> - 量子力學算庫倫散射，得到完全相同的公式。
> - 這個公式後來由蓋革（Geiger）和馬斯登（Marsden）用 $\alpha$ 粒子和重原子核的實驗證實。
> - $m_1 = m_2$ 時，$K_0' = \frac12T_0$（$T_0$ 是實驗室系的初動能），實驗室系的結果是 $\sigma\left(\psi\right) = \frac{k^2}{T_0^2}\frac{\cos\psi}{\sin^4\psi}$，Eq. (9.142)。

---

## 6. 總散射截面

[▶ 50:03](https://youtu.be/5xVr-mhZnCU?t=3003)

三個參考系的總散射截面相等，所以在折合質量系算就好。對 $\phi'$ 積分得到 $2\pi$：

$$
\begin{aligned}
\sigma_{\text{tot}} &= \int\sigma'\left(\theta'\right)d\Omega' = 2\pi\frac{k^2}{16K_0'^2}\int_0^{\pi}\frac{2\sin\frac{\theta'}{2}\cos\frac{\theta'}{2}}{\sin^4\left(\theta'/2\right)}\,d\theta' \\
&= 4\pi\left(\frac{k}{4K_0'}\right)^2\int_0^{\pi}\frac{\cos\left(\theta'/2\right)}{\sin^3\left(\theta'/2\right)}\,d\theta' \\
&= 4\pi\left(\frac{k}{4K_0'}\right)^2\left[-\frac{1}{\sin^2\left(\theta'/2\right)}\right]_0^{\pi} \longrightarrow +\infty
\end{aligned}
$$

上限 $\theta' = \pi$ 給 $-1$。下限 $\theta' = 0$ 發散。所以

$$
\boxed{\sigma_{\text{tot}} = +\infty}
$$

**意思**：庫倫力是**長程力**。不管子彈離靶多遠，都會被偏折一點點，所以每一顆子彈都算「被散射」。

【口頭】老師的看法：要分辨短程力和長程力，最直觀的方法是看總散射截面 [▶ 53:02](https://youtu.be/5xVr-mhZnCU?t=3182)。

- 有限 → 短程力。
- 無限大 → 長程力。

> 【課本補充】真正的原子核外面有電子，會遮住核的電場，所以位能在遠處很快變小，不再是純粹的 $\frac{1}{r}$ (p. 371)。

> 以下**不是逐字稿內容**，是依 $\sigma$ 的定義推論的：在古典力學裡，$\sigma_{\text{tot}} = \pi b_{\max}^2$，$b_{\max}$ 是還會被偏折的最大撞擊參數。只要力在遠處沒有完全變成零，再小的偏折也算散射，$\sigma_{\text{tot}}$ 就是無限大。所以嚴格來說，古典的 $\sigma_{\text{tot}}$ 有限，表示力在某個距離之外**完全是零**，例如硬球（課本 Example 9.11，$\sigma_{\text{tot}} = \pi\left(R_1 + R_2\right)^2$）。很快變小但不是零的力，要用量子力學算，才可能得到有限的值。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 位能 | $U = \frac{k}{r}$，$k > 0$ | 同性電荷，排斥 |
| 前半段的積分 | $\frac{\pi - \theta'}{2} = \int_{r_{\min}}^{\infty}\frac{b/r^2}{\sqrt{1 - \frac{k}{K_0'r} - \frac{b^2}{r^2}}}\,dr$ | 代入 $l = b\sqrt{2\mu K_0'}$、$E = K_0'$ |
| 最近距離 | $r_{\min} = \frac{k + \sqrt{k^2 + 4b^2K_0'^2}}{2K_0'}$ | $\dot r = 0$，距離是正的 |
| 積分技巧 | $u = \frac1r$，配方，再換成 $u'$ | 上限變成 1 |
| 撞擊參數 | $b = \frac{k}{2K_0'}\cot\frac{\theta'}{2}$ | 直角三角形 |
| 拉塞福公式 | $\sigma'\left(\theta'\right) = \frac{k^2}{16K_0'^2}\frac{1}{\sin^4\left(\theta'/2\right)}$ | $\sigma' = \frac{b}{\sin\theta'}\left\lvert\frac{db}{d\theta'}\right\rvert$ |
| 總散射截面 | $\sigma_{\text{tot}} = +\infty$ | $\theta' \to 0$ 發散；長程力 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 散射這個主題 | 到這一集告一段落。下一集（[第 71 集](71-rotating-reference-frames.md)）換新主題：轉動參考系 |

---

## 附：本集一句話總結

> **算出 $b = \frac{k}{2K_0'}\cot\frac{\theta'}{2}$，就得到拉塞福公式 $\frac{1}{\sin^4\left(\theta'/2\right)}$；總散射截面無限大，因為庫倫力是長程力。**

---

*筆記依據林立教授「理論力學（二）」8-2 錄影逐字稿（whisper large-v3-turbo，54:02）、黑板影格與 `Thornton & Marion`（5th ed.）§9.10 整理。*
