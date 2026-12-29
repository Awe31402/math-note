---
course: 理論力學（一）（中興大學物理系，林立）
episode: 18
lecture: 6-2（一維簡諧振子之驅迫振盪）
date: —
video: https://youtu.be/daWgepxTwlc
notes: 課本 `Thornton & Marion` Ch. 3 §3.6 (pp. 117–119)
---

# 第 18 集 · 6-2：一維簡諧振子之驅迫振盪 [▶ 影片](https://youtu.be/daWgepxTwlc)

← 上一集：[17](17-damped-harmonic-oscillator-natural-oscillations.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[19](19-complex-method-fourier-driving-and-average-power.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 18 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（47:25，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§3.6, pp. 117–119
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「簡諧振子」聽成「經理系學的認知／解析震子／解架症子／剪血震子」、「簡諧振盪」聽成「減協正蕩／解決正當／減邪正當」、「驅迫力」聽成「驅破力」、「振幅」聽成「正伏」、「齊次／非齊次」聽成「其次／非其次」、「阻尼」聽成「阻泥」、「猜解」聽成「猜減／拆解／菜式」、「有阻尼」聽成「有主名」、「對應項」聽成「最應向／對應像」、「相位」聽成「上位／尚未疑」、「小撇步」聽成「小姐／小血故／小寫步」、「實部」聽成「實步／十步」、「穩態解／穩定解」聽成「穩太節／穩定節」、「暫態解」聽成「戰太節／站態節」、「臨界」聽成「零件」、「象限」聽成「項線」、「積化和差」聽成「激化核」等。13:44–14:49、24:31–27:01、33:22–37:03 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上一集解了沒有外力的自然振盪，這一集加上一個簡諧振盪型的外力 $F_0\cos\omega t$。通解等於「齊次式的通解＋一個特解」。前者會隨時間衰減，叫暫態解；後者一直都在，叫穩定解。結論是：時間夠久之後，振子被迫**用外力的角頻率 $\omega$** 振盪，但會和外力差一個**相位差 $\phi$**，這是阻尼造成的。最後開始介紹更快的解法：複數表示。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 問題與通解的結構](#1-問題與通解的結構)
- [2. 用猜解找特解](#2-用猜解找特解)
  - [2.1 為什麼這樣猜](#21-為什麼這樣猜)
  - [2.2 解出係數](#22-解出係數)
  - [2.3 整理成單一的餘弦](#23-整理成單一的餘弦)
  - [2.4 怎麼決定相位角](#24-怎麼決定相位角)
- [3. 通解：穩定解加暫態解](#3-通解穩定解加暫態解)
- [4. 穩定解的物理意義](#4-穩定解的物理意義)
- [5. 更快的方法：複數表示](#5-更快的方法複數表示)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 問題與通解的結構 | [▶ 00:00](https://youtu.be/daWgepxTwlc?t=0) | Eqs. (3.51)–(3.54) (pp. 117–118) |
| 用猜解找特解 | [▶ 04:52](https://youtu.be/daWgepxTwlc?t=292) | Eqs. (3.55)–(3.61) (pp. 118–119) |
| 穩定解與暫態解 | [▶ 27:01](https://youtu.be/daWgepxTwlc?t=1621) | Eq. (3.62) (p. 119) |
| 穩定解的物理意義、相位差 | [▶ 37:03](https://youtu.be/daWgepxTwlc?t=2223) | p. 119 |
| 複數表示的猜解 | [▶ 42:48](https://youtu.be/daWgepxTwlc?t=2568) | 【口頭】 |

> 符號對照：課堂的 $A_0$、$\phi$，在課本是 $A$、$\delta$。

---

## 1. 問題與通解的結構

[▶ 00:00](https://youtu.be/daWgepxTwlc?t=0)

先考慮最簡單的驅迫外力，它本身也是簡諧振盪：

$$
F_{\text{外}}\left(t\right) = F_0\cos\omega t
$$

$\omega$ 由外力自己決定，通常**不等於**振子的自然角頻率 $\omega_0$。（相等或很接近時就是共振，之後會講。）

兩邊除以 $m$，並令 $A_0 \equiv \frac{F_0}{m}$（A 代表 amplitude，振幅），運動方程是

$$
\ddot{x} + 2\beta\dot{x} + \omega_0^2x = A_0\cos\omega t
$$

$\beta$ 是阻尼係數。這是**非齊次**的二階線性常微分方程。物理數學課證明過一個定理：

> **非齊次式的通解 ＝ 對應齊次式的通解 ＋ 非齊次式的任何一個特解**

對應的齊次式，就是把右邊改成 $0$，也就是上一集的自然振盪，三種情況的通解都已經解出來了。所以現在只剩一件事：**找出一個特解**。

---

## 2. 用猜解找特解

### 2.1 為什麼這樣猜

[▶ 04:52](https://youtu.be/daWgepxTwlc?t=292)

猜

$$
x\left(t\right) = C\cos\omega t + D\sin\omega t
$$

有兩個地方要注意：

- **為什麼要有 $\sin$？** 外力只有 $\cos$，但方程式裡有阻尼項 $2\beta\dot{x}$，$\cos$ 微分一次會變成 $\sin$。猜解裡也要有 $\sin$，才有機會互相抵消。
- **為什麼用 $\omega$，不是 $\omega_0$？** 右邊是 $\cos\omega t$，用 $\omega_0$ 的話兩邊不可能相等。從物理來看，是外力太強勢，逼振子跟著它的角頻率走。

【口頭】猜解本來就是嘗試錯誤，猜錯了就再猜。

### 2.2 解出係數

[▶ 09:05](https://youtu.be/daWgepxTwlc?t=545)

先微分：

$$
\dot{x} = -C\omega\sin\omega t + D\omega\cos\omega t, \qquad \ddot{x} = -C\omega^2\cos\omega t - D\omega^2\sin\omega t
$$

代入方程式：

$$
\left(-C\omega^2 + 2D\omega\beta + C\omega_0^2\right)\cos\omega t + \left(-D\omega^2 - 2C\omega\beta + D\omega_0^2\right)\sin\omega t = A_0\cos\omega t
$$

$\cos\omega t$ 與 $\sin\omega t$ 線性獨立，所以對應項係數相等。右邊沒有 $\sin$，它的係數是 $0$：

$$
\begin{aligned}
D\left(\omega_0^2 - \omega^2\right) - 2\omega\beta C &= 0 \\
C\left(\omega_0^2 - \omega^2\right) + 2\omega\beta D &= A_0
\end{aligned}
$$

由第一式得 $D = \frac{2\omega\beta}{\omega_0^2 - \omega^2}C$，代入第二式並通分：

$$
C\,\frac{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}{\omega_0^2 - \omega^2} = A_0
$$

所以

$$
C = \frac{\omega_0^2 - \omega^2}{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}A_0, \qquad D = \frac{2\omega\beta}{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}A_0
$$

> 以下**不是逐字稿內容**，是依上面的聯立方程推論的：推導時除以了 $\omega_0^2 - \omega^2$，看起來 $\omega = \omega_0$ 時不能用。但把 $\omega = \omega_0$ 直接代回聯立方程，會得到 $C = 0$、$D = \frac{A_0}{2\omega_0\beta}$，和最後的公式一致。所以只要 $\beta > 0$，公式在 $\omega = \omega_0$ 時也成立。

### 2.3 整理成單一的餘弦

[▶ 15:19](https://youtu.be/daWgepxTwlc?t=919)

現在的特解有 $\cos$ 又有 $\sin$，物理意義看不清楚。老師介紹這門課的第三個**小撇步**，把它們合成一個。

把分母拆成兩個根號相乘，一個拿到外面，一個留在裡面：

$$
x_{\text{特}}\left(t\right) = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\left[\frac{\omega_0^2 - \omega^2}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\omega t + \frac{2\omega\beta}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\sin\omega t\right]
$$

看中括號裡的兩個係數，它們的**平方和等於 1**。任何兩個平方和等於 1 的實數，一定可以寫成某個角度的 $\cos$ 和 $\sin$。令

$$
\cos\phi = \frac{\omega_0^2 - \omega^2}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}, \qquad \sin\phi = \frac{2\omega\beta}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}
$$

中括號就變成 $\cos\omega t\cos\phi + \sin\omega t\sin\phi = \cos\left(\omega t - \phi\right)$，得到

$$
\boxed{x_{\text{特}}\left(t\right) = \frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\left(\omega t - \phi\right)}
$$

### 2.4 怎麼決定相位角

[▶ 21:39](https://youtu.be/daWgepxTwlc?t=1299)

兩式相除得到

$$
\tan\phi = \frac{2\omega\beta}{\omega_0^2 - \omega^2}
$$

但不能直接按計算機的 $\tan^{-1}$，要分兩步：

1. **先看象限**。$\omega > 0$、$\beta > 0$，所以 $\sin\phi > 0$，$\phi$ 在第一或第二象限。
   - $\omega < \omega_0$：$\cos\phi > 0$，第一象限。
   - $\omega > \omega_0$：$\cos\phi < 0$，第二象限。
2. **再算大小**。

【口頭】$\phi$ 是相位，有很重要的物理意義，不能搞錯。

> 【課本補充】課本 p. 119：固定 $\omega_0$，$\omega$ 從 $0$ 增加時，相位差從 $0$ 開始變大，在 $\omega = \omega_0$ 時是 $\frac{\pi}{2}$，$\omega \to \infty$ 時趨近 $\pi$。

---

## 3. 通解：穩定解加暫態解

[▶ 27:01](https://youtu.be/daWgepxTwlc?t=1621)

加上三種自然振盪的通解：

$$
x_{\text{通}}\left(t\right) = \underbrace{\frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\left(\omega t - \phi\right)}_{\text{穩定解}} + \underbrace{\begin{cases} e^{-\beta t}\left(c_1e^{\sqrt{\beta^2 - \omega_0^2}\,t} + c_2e^{-\sqrt{\beta^2 - \omega_0^2}\,t}\right) & \text{過阻尼} \\ \left(c_1 + c_2t\right)e^{-\beta t} & \text{臨界阻尼} \\ e^{-\beta t}\left(c_1\cos\omega_1t + c_2\sin\omega_1t\right) & \text{次阻尼} \end{cases}}_{\text{暫態解}}
$$

其中 $\omega_1 = \sqrt{\omega_0^2 - \beta^2}$。

- **暫態解（transient）**：三種情況都會衰減。時間夠久就消失了，「暫」就是暫時的意思。
- **穩定解，或穩態解（steady state）**：沒有衰減因子，永遠都在。

所以 $t$ 夠大時，$x_{\text{通}}\left(t\right) \to x_{\text{特}}\left(t\right)$，不管原本是哪一種阻尼，也不管初始條件是什麼。

【口頭】穩定解沒有衰減因子，也沒有暴漲因子。不然收音機、電視機一打開就會爆炸。

---

## 4. 穩定解的物理意義

[▶ 37:03](https://youtu.be/daWgepxTwlc?t=2223)

**為什麼不會衰減？** 阻尼一直消耗能量，但外力一直輸入能量，補上了損失。

**角頻率是 $\omega$，不是 $\omega_0$**。$\omega_0$ 是振子的「自我」。時間夠久之後，振子失去自我，只能跟著外力的角頻率振盪。

**但和外力差一個相位**。外力是 $\cos\omega t$，振子是 $\cos\left(\omega t - \phi\right)$，$\phi$ 叫**相位差**。

【口頭】老師打比方：振子對外力的服從不是百分之百，像是只有 95%，差的那 5% 就是相位差。（數字是隨口說的。）

相位差是**阻尼造成**的。由 $\tan\phi = \frac{2\omega\beta}{\omega_0^2 - \omega^2}$，若 $\beta = 0$，則 $\tan\phi = 0$。整理一下阻尼的三個效應：

| 阻尼的效應 | 說明 |
|---|---|
| 1. 製造衰減 | $e^{-\beta t}$ |
| 2. 殺掉振盪 | 次阻尼時角頻率降低；阻尼夠大就完全不振盪 |
| 3. 製造相位差 | 驅迫振盪時，振子落後外力 $\phi$ |

> $\beta = 0$ 時 $\tan\phi = 0$，$\phi$ 一定是 $0$ 嗎？老師說「大家想一想」，然後先假裝是 $0$。以下**不是逐字稿內容**，是依 2.3 的 $\cos\phi$ 推論的：$\beta = 0$ 時 $\cos\phi = \frac{\omega_0^2 - \omega^2}{\left|\omega_0^2 - \omega^2\right|}$。$\omega < \omega_0$ 時 $\phi = 0$，振子和外力同步；$\omega > \omega_0$ 時 $\phi = \pi$，振子和外力剛好**相反**。

---

## 5. 更快的方法：複數表示

[▶ 42:48](https://youtu.be/daWgepxTwlc?t=2568)

剛才的解法要處理 $\cos$ 和 $\sin$ 兩組係數，有點麻煩。用複數比較快。

想像位移 $x$ 是某個複數 $z$ 的**實部**：$x\left(t\right) = \text{Re}\,z\left(t\right)$。由 Euler 公式，而且 $A_0$ 是實數：

$$
A_0\cos\omega t = \text{Re}\left(A_0e^{-i\omega t}\right)
$$

代入原方程式：

$$
\text{Re}\left(\ddot{z} + 2\beta\dot{z} + \omega_0^2z\right) = \text{Re}\left(A_0e^{-i\omega t}\right)
$$

這裡用到「取實部」和「對時間微分」可以交換順序，而且 $\beta$、$\omega_0$ 都是實數，可以放進 $\text{Re}$ 裡面。

所以先解這個複數方程式就好，**取實部留到最後一步**：

$$
\ddot{z} + 2\beta\dot{z} + \omega_0^2z = A_0e^{-i\omega t}, \qquad x\left(t\right) = \text{Re}\,z\left(t\right)
$$

猜解是 $z\left(t\right) = z_0e^{-i\omega t}$，其中**允許 $z_0$ 是複數**，這樣就能產生相位差。下一集繼續解。

【口頭】這招不能亂用。只有當計算中的所有運算都能和「取實部」交換順序時，才可以用。

> 以下**不是逐字稿內容**，是舉例說明何時不能用：平方就不行。$z = i$ 時 $\text{Re}\left(z^2\right) = -1$，但 $\left(\text{Re}\,z\right)^2 = 0$。所以算動能這種有平方的量，要先取實部再平方。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 驅迫振盪方程式 | $\ddot{x} + 2\beta\dot{x} + \omega_0^2x = A_0\cos\omega t$ | $A_0 = \frac{F_0}{m}$ |
| 通解的結構 | 齊次式通解＋任一特解 | 線性方程式的定理 |
| 猜解 | $x = C\cos\omega t + D\sin\omega t$ | 用外力的 $\omega$；有阻尼所以要有 $\sin$ |
| 穩定解 | $\frac{A_0}{\sqrt{\left(\omega_0^2 - \omega^2\right)^2 + 4\omega^2\beta^2}}\cos\left(\omega t - \phi\right)$ | 平方和等於 1 的兩數寫成 $\cos\phi$、$\sin\phi$ |
| 相位差 | $\tan\phi = \frac{2\omega\beta}{\omega_0^2 - \omega^2}$ | 先判斷象限，$0 < \phi < \pi$ |
| 暫態解 | 含 $e^{-\beta t}$ | 時間夠久就消失 |
| 複數表示 | $x = \text{Re}\,z$，$z = z_0e^{-i\omega t}$ | 取實部和線性運算可交換，留到最後做 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 複數方程式 $\ddot{z} + 2\beta\dot{z} + \omega_0^2z = A_0e^{-i\omega t}$ | 第 19 集（6-3）：從這裡繼續解 |
| $\omega$ 接近 $\omega_0$ 時振幅變大 | 第 20–22 集（7-1 ~ 7-3）：共振 |

---

## 附：本集一句話總結

> **簡諧外力驅迫下，暫態解會衰減掉，最後只剩穩定解：振子用外力的角頻率 $\omega$ 振盪，並因為阻尼而落後外力一個相位差 $\phi$。**

---

*筆記依據林立教授「理論力學（一）」6-2 錄影逐字稿（whisper large-v3-turbo，47:25）、黑板影格與 `Thornton & Marion`（5th ed.）§3.6 整理。*
