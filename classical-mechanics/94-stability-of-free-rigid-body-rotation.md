---
course: 理論力學（二）（中興大學物理系，林立）
episode: 94
lecture: 15-2（自由剛體運動的穩定性）
date: —
video: https://youtu.be/leCqg-5FLgw
notes: 課本 `Thornton & Marion` Ch. 11 §11.9 (pp. 444–447)、§11.10 (pp. 448–450)、§11.12 (pp. 460–461)
---

# 第 94 集 · 15-2：自由剛體運動的穩定性 [▶ 影片](https://youtu.be/leCqg-5FLgw)

← 上一集：[93](93-rigid-body-dynamics-prep.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[95](95-force-free-symmetric-top-rerecorded.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 94 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（43:35，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§11.9、§11.10、§11.12
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「剛體」聽成「鋼體／崗體／鋼鐵」、「微擾」聽成「圍繞」、「力矩」聽成「理矩／例句」、「$\vec\tau$」聽成「超／Tau」、「耦合」聽成「偶合」、「振盪」聽成「震盪／正道」、「小量」聽成「少量」、「主值」聽成「主持」、「一次微分」聽成「一次為分」、「精裝書」聽成「金庄書」、「質心」聽成「直心」、「初始條件」聽成「處始條件」等。老師寫黑板、不說話的時段，字幕是雜訊，沒有使用。以下正文依黑板影格還原，不再逐處標註。

> 剛體動力學的前兩個例子。**例一**：沒有外力矩的剛體，繞主值**最大**或**最小**的主軸轉動，是**穩定**的；繞主值**居中**的主軸，**不穩定**。**例二**：如果剛體還有對稱軸，角速度 $\vec\omega$ 的大小不變，並且繞著對稱軸**進動**。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 什麼是穩定](#1-什麼是穩定)
- [2. 運動方程](#2-運動方程)
- [3. 加一點微擾](#3-加一點微擾)
- [4. 結果：最大和最小穩定，居中不穩定](#4-結果最大和最小穩定居中不穩定)
- [5. 用一本書示範](#5-用一本書示範)
- [6. 例二：軸對稱的自由剛體](#6-例二軸對稱的自由剛體)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 什麼是穩定 | [▶ 00:00](https://youtu.be/leCqg-5FLgw?t=0) | §11.12 (p. 460) |
| 運動方程 | [▶ 01:31](https://youtu.be/leCqg-5FLgw?t=91) | Eq. (11.114) (p. 446) |
| 加一點微擾 | [▶ 02:36](https://youtu.be/leCqg-5FLgw?t=156) | Eqs. (11.176)–(11.177) (p. 460) |
| 解出結果 | [▶ 11:36](https://youtu.be/leCqg-5FLgw?t=696) | Eqs. (11.178)–(11.183) (p. 461) |
| 用一本書示範 | [▶ 19:30](https://youtu.be/leCqg-5FLgw?t=1170) | — |
| 例二：軸對稱的自由剛體 | [▶ 27:48](https://youtu.be/leCqg-5FLgw?t=1668) | §11.10 (pp. 448–450) |

> **符號**：座標系是**體參考系的主軸座標系**。這一集的點，例如 $\dot\omega_1$，都是 $\left(\frac{d}{dt}\right)_r$，相對於體參考系。

---

## 1. 什麼是穩定

[▶ 00:00](https://youtu.be/leCqg-5FLgw?t=0)

給系統一個小小的**微擾**，讓它稍微偏離原來的運動，然後拿掉微擾：

- 它回到原來的運動，或在附近做小振幅的振盪 $\Rightarrow$ **穩定**。
- 它越偏越遠 $\Rightarrow$ **不穩定**。

---

## 2. 運動方程

[▶ 01:31](https://youtu.be/leCqg-5FLgw?t=91)

自由剛體不受外力矩，$\vec\tau_{\text{外}} = 0$。相對於質心：

$$
\left(\frac{d\vec L_{\text{內}}}{dt}\right)_{CM} = \left(\frac{d\vec L_{\text{內}}}{dt}\right)_r + \vec\omega\times\vec L_{\text{內}} = 0
$$

選**主軸座標系**，轉動慣量是對角的，所以 $L_i = I_i\omega_i$。外積是

$$
\vec\omega\times\vec L = \left(I_3 - I_2\right)\omega_2\omega_3\,\hat e_1 + \left(I_1 - I_3\right)\omega_3\omega_1\,\hat e_2 + \left(I_2 - I_1\right)\omega_1\omega_2\,\hat e_3
$$

代入，得到三個方程式：

$$
\boxed{\begin{aligned}
I_1\dot\omega_1 + \left(I_3 - I_2\right)\omega_2\omega_3 &= 0 \\
I_2\dot\omega_2 + \left(I_1 - I_3\right)\omega_3\omega_1 &= 0 \\
I_3\dot\omega_3 + \left(I_2 - I_1\right)\omega_1\omega_2 &= 0
\end{aligned}}
$$

> 【課本補充】這就是沒有外力矩時的 **Euler 方程式**，Eq. (11.114) (p. 446)。

> **老師的問題** [▶ 06:16](https://youtu.be/leCqg-5FLgw?t=376)：為什麼要「自找麻煩」，選體參考系的主軸座標系？老師說有一個關鍵步驟可以看出原因，但是不給答案。
>
> 以下**不是逐字稿內容**，是依上面的推導推論的：關鍵是微分這一步，$\left(\frac{d}{dt}\right)_r\left(I_1\omega_1\right) = I_1\dot\omega_1$。在體參考系裡 $I_1$ 是**常數**，可以提出來。如果用慣性系，剛體一轉，轉動慣量的分量就會變，還要多微分它。選主軸，則讓九個分量只剩三個。

---

## 3. 加一點微擾

[▶ 02:36](https://youtu.be/leCqg-5FLgw?t=156)

原來的運動是繞第一主軸轉：$\vec\omega = \omega_1\hat e_1$。三個主軸都可以叫做第一主軸，所以這個討論是一般性的。

加上微擾：

$$
\vec\omega = \omega_1\hat e_1 + \lambda\,\hat e_2 + \mu\,\hat e_3, \qquad \lvert\lambda\rvert, \lvert\mu\rvert \ll \lvert\omega_1\rvert
$$

代入運動方程：

$$
\begin{aligned}
\left(I_2 - I_3\right)\lambda\mu - I_1\dot\omega_1 &= 0 \\
\left(I_3 - I_1\right)\mu\omega_1 - I_2\dot\lambda &= 0 \\
\left(I_1 - I_2\right)\omega_1\lambda - I_3\dot\mu &= 0
\end{aligned}
$$

**第一式**：$\lambda\mu$ 是二階小量，忽略。所以

$$
\dot\omega_1 \approx 0 \quad\Longrightarrow\quad \omega_1 = \omega_{10} = \text{常數}
$$

**第二、三式** [▶ 11:36](https://youtu.be/leCqg-5FLgw?t=696)：

$$
\dot\lambda = \frac{I_3 - I_1}{I_2}\,\omega_{10}\,\mu, \qquad \dot\mu = \frac{I_1 - I_2}{I_3}\,\omega_{10}\,\lambda
$$

這兩式耦合在一起。把第一個再微分一次，代入 $\dot\mu$：

$$
\boxed{\ddot\lambda = \frac{\left(I_3 - I_1\right)\left(I_1 - I_2\right)}{I_2I_3}\,\omega_{10}^2\,\lambda}
$$

---

## 4. 結果：最大和最小穩定，居中不穩定

[▶ 13:12](https://youtu.be/leCqg-5FLgw?t=792)

全部看 $\left(I_3 - I_1\right)\left(I_1 - I_2\right)$ 的正負：

| $I_1$ 是 | $I_3 - I_1$ 和 $I_1 - I_2$ | 係數 | 方程式 | 解 | 結論 |
|---|---|---|---|---|---|
| 最大 | 一負一正 | 負 | $\ddot\lambda = -\Omega_\lambda^2\lambda$ | $A\cos\Omega_\lambda t + B\sin\Omega_\lambda t$ | **穩定** |
| 最小 | 一正一負 | 負 | $\ddot\lambda = -\Omega_\lambda^2\lambda$ | $A\cos\Omega_\lambda t + B\sin\Omega_\lambda t$ | **穩定** |
| 居中 | 同號 | 正 | $\ddot\lambda = +\Omega_\lambda^2\lambda$ | $e^{\Omega_\lambda t}$ 和 $e^{-\Omega_\lambda t}$ | **不穩定** |

- **穩定**：$\lambda$ 只是振盪，不會變大。$\mu$ 由 $\dot\lambda$ 得到，也是振盪。
- **不穩定**：$e^{\Omega_\lambda t}$ 會一直變大。

這裡沒有考慮耗散，所以振幅不會變小。有耗散的話，振幅會慢慢縮小，回到原來的運動。

---

## 5. 用一本書示範

[▶ 19:30](https://youtu.be/leCqg-5FLgw?t=1170)

【口頭】老師拿一本精裝書當剛體，繞三個主軸拋轉：

| 轉軸 | 主值 | 結果 |
|---|---|---|
| 垂直封面 | 最大 | 穩定 |
| 平行長邊 | 最小 | 穩定 |
| 平行寬邊 | 居中 | **不穩定** |

> 以下**不是逐字稿內容**，是依均勻長方體的轉動慣量推論的：設書的長 $a$ > 寬 $b$ > 厚 $c$。繞某一軸的主值，是 $\frac{M}{12}$ 乘上**另外兩邊**的平方和。垂直封面的是 $\frac{M}{12}\left(a^2 + b^2\right)$，最大；平行長邊的是 $\frac{M}{12}\left(b^2 + c^2\right)$，最小；平行寬邊的是 $\frac{M}{12}\left(a^2 + c^2\right)$，居中。

**書受到重力，怎麼能叫自由剛體？** [▶ 22:05](https://youtu.be/leCqg-5FLgw?t=1325)

因為推導只用到「**外力矩**是零」，沒有用到「外力是零」。地表附近的重力場近似均勻，所以**重心和質心重合**。重力通過質心，相對於質心的力矩是零。所以示範是有效的（忽略空氣阻力）。

---

## 6. 例二：軸對稱的自由剛體

[▶ 27:48](https://youtu.be/leCqg-5FLgw?t=1668)

選 $x_3$ 軸為**對稱軸**，它一定是主軸。另外兩個主軸在垂直的平面裡，主值相等：

$$
I_1 = I_2 \equiv I \neq I_3
$$

這裡的對稱，指的是**質量分布**對稱。質量均勻時，才等於形狀對稱。

代入運動方程 [▶ 34:43](https://youtu.be/leCqg-5FLgw?t=2083)：

$$
\begin{aligned}
I_3\dot\omega_3 &= 0 \\
\left(I - I_3\right)\omega_2\omega_3 - I\dot\omega_1 &= 0 \\
\left(I_3 - I\right)\omega_3\omega_1 - I\dot\omega_2 &= 0
\end{aligned}
$$

**第一式**：$\omega_3 = \omega_{30}$，是常數，由初始條件決定。

**第二、三式**：定義

$$
\Omega \equiv \frac{I - I_3}{I}\,\omega_{30}
$$

$$
\dot\omega_1 = \Omega\,\omega_2, \qquad \dot\omega_2 = -\Omega\,\omega_1
$$

再微分一次，解除耦合：

$$
\ddot\omega_1 = -\Omega^2\omega_1, \qquad \ddot\omega_2 = -\Omega^2\omega_2
$$

解是

$$
\omega_1 = A\cos\Omega t + B\sin\Omega t, \qquad \omega_2 = C\cos\Omega t + D\sin\Omega t
$$

代回 $\dot\omega_1 = \Omega\,\omega_2$，得到 $C = B$，$D = -A$。四個常數只有兩個獨立，因為只有兩個初始條件：

$$
\boxed{\begin{aligned}
\omega_1\left(t\right) &= A\cos\Omega t + B\sin\Omega t \\
\omega_2\left(t\right) &= B\cos\Omega t - A\sin\Omega t \\
\omega_3\left(t\right) &= \omega_{30}
\end{aligned}}
$$

**大小不變**：平方相加，交叉項消掉：

$$
\lvert\vec\omega\left(t\right)\rvert^2 = A^2 + B^2 + \omega_{30}^2 = \text{常數}
$$

$\vec\omega$ 的大小不變，$x_3$ 分量也不變。所以在體參考系裡，$\vec\omega$ 繞著對稱軸 $x_3$ 做**進動**，進動的角速率是 $\lvert\Omega\rvert$。方向留到下一節課再講。

> **和課本的符號比較**：課本定義 $\Omega \equiv \frac{I_3 - I_1}{I_1}\omega_3$，Eq. (11.131) (p. 449)，和老師的**差一個負號**。大小 $\lvert\Omega\rvert$ 一樣。

> **黑板上的習題**：課本 11-23、11-31。

---

## 7. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 運動方程 | $I_1\dot\omega_1 + \left(I_3 - I_2\right)\omega_2\omega_3 = 0$，其餘輪換 | 體參考系的主軸座標系，外力矩是零 |
| 微擾的方程式 | $\ddot\lambda = \frac{\left(I_3 - I_1\right)\left(I_1 - I_2\right)}{I_2I_3}\omega_{10}^2\lambda$ | 忽略二階小量 $\lambda\mu$ |
| 主值最大或最小 | 穩定 | 係數是負的，$\lambda$ 振盪 |
| 主值居中 | 不穩定 | 係數是正的，$e^{\Omega_\lambda t}$ 變大 |
| 適用條件 | 外力矩是零，不需要外力是零 | 均勻重力通過質心 |
| 軸對稱剛體 | $\omega_3$ 和 $\lvert\vec\omega\rvert$ 都是常數 | $I_1 = I_2$ |
| 進動角速率 | $\lvert\Omega\rvert = \left\lvert\frac{I - I_3}{I}\omega_{30}\right\rvert$ | $\vec\omega$ 繞對稱軸轉 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 軸對稱自由剛體的進動 | 第 95 集：軸對稱自由剛體之運動（新錄製） |
| 有外力矩的情況 | 第 96、97 集：受外力矩的軸對稱剛體 |

---

## 附：本集一句話總結

> **沒有外力矩時，繞主值最大或最小的軸轉很穩，繞中間的軸會翻；有對稱軸時，角速度會繞著對稱軸進動。**

---

*筆記依據林立教授「理論力學（二）」15-2 錄影逐字稿（whisper large-v3-turbo，43:35）、黑板影格與 `Thornton & Marion`（5th ed.）§11.9、§11.10、§11.12 整理。*
