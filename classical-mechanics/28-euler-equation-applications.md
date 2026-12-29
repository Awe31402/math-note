---
course: 理論力學（一）（中興大學物理系，林立）
episode: 28
lecture: 9-3（歐拉方程之應用（例題））
date: —
video: https://youtu.be/uyVA6HlNANw
notes: 課本 `Thornton & Marion` Ch. 6 §§6.3–6.4 (pp. 211–217)
---

# 第 28 集 · 9-3：Euler 方程的應用（例題） [▶ 影片](https://youtu.be/uyVA6HlNANw)

← 上一集：[27](27-functional-extrema-and-variation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[29](29-cycloid-and-geodesics.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 28 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（48:12，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§6.3–6.4, pp. 211–217
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Euler 公式」聽成「Oiler 文書／OILA 公式／歐六的公式／Oeulo 公式」、「Euler 方程」聽成「Euler function」、「$\delta$ 函數」聽成「調查函數／表塔函數」、「Kronecker delta」聽成「Chronic delta／寬可 delta」、「$\eta\left(x\right)$」聽成「atom／ε i」、「泛函」聽成「范韓／氛含／半函」、「一次可導」聽成「一次可當」、「極值」聽成「機質／集值／極職／極竭」、「泰勒展開式」聽成「態度展開式」、「顯函數」聽成「線函數」、「偏微」聽成「纖維分／圈位」、「待定係數」聽成「位置常數」、「常數」聽成「長數」、「剛體似的」聽成「鋼體四／鋼蹄式」、「$y$ 軸」聽成「歪軸」、「第一象限」聽成「第一上限／比你上線」、「帶子」聽成「袋子」、「長乘寬」聽成「長成寬」、「$\cosh$」聽成「watch」、「極大還是極小」聽成「吉他跟吉祥」、「切合實際」聽成「現合時間」等。11:40–15:03、18:16–22:16、25:35–29:32、30:58–32:27、36:43–38:13、41:54–45:54 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上一集得到 **Euler 方程**：讓泛函取極值的 $y\left(x\right)$ 必須滿足的條件。這一集先補完推導的最後一步，再介紹比較省事的**第二種形式**，然後做兩個例題。第二題問：哪一條曲線繞 $y$ 軸轉一圈，掃出的面積是極值？答案不是直線，而是 $\cosh$ 型的曲線。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 補完 Euler 方程的最後一步](#1-補完-euler-方程的最後一步)
- [2. 補充：變分與參數化](#2-補充變分與參數化)
- [3. 例題一：簡單的泛函](#3-例題一簡單的泛函)
- [4. Euler 方程的第二種形式](#4-euler-方程的第二種形式)
  - [4.1 推導](#41-推導)
  - [4.2 用第二種形式重做例題一](#42-用第二種形式重做例題一)
- [5. 例題二：旋轉曲面的面積](#5-例題二旋轉曲面的面積)
  - [5.1 題目](#51-題目)
  - [5.2 寫出面積](#52-寫出面積)
  - [5.3 解 Euler 方程](#53-解-euler-方程)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 為什麼被積的部分要等於零 | [▶ 00:00](https://youtu.be/uyVA6HlNANw?t=0) | Eqs. (6.17)–(6.18) (p. 211) |
| 變分與參數化 | [▶ 05:50](https://youtu.be/uyVA6HlNANw?t=350) | Eq. (6.2) (p. 208) |
| 例題一 | [▶ 07:58](https://youtu.be/uyVA6HlNANw?t=478) | 【口頭】 |
| 第二種形式 | [▶ 15:03](https://youtu.be/uyVA6HlNANw?t=903) | §6.4 Eqs. (6.37)–(6.40) (pp. 216–217) |
| 例題二：旋轉曲面 | [▶ 29:32](https://youtu.be/uyVA6HlNANw?t=1772) | Example 6.3 (pp. 213–215) |

---

## 1. 補完 Euler 方程的最後一步

[▶ 00:00](https://youtu.be/uyVA6HlNANw?t=0)

上一集得到

$$
\int_a^bdx\,G\left(x\right)\eta\left(x\right) = 0, \qquad \eta\left(x\right)\ \text{任意}, \qquad G\left(x\right) \equiv \frac{\partial f}{\partial y} - \frac{d}{dx}\frac{\partial f}{\partial y'}
$$

同學問：憑什麼可以說 $G\left(x\right) = 0$？

**理由**：$\eta\left(x\right)$ 是任意的（只要一次可導），所以可以讓它**無限接近** $\delta\left(x - x_0\right)$。這時積分就是

$$
\int_a^bdx\,G\left(x\right)\delta\left(x - x_0\right) = G\left(x_0\right) = 0
$$

$x_0$ 可以是 $a$ 到 $b$ 之間的任何一點，所以每一點都有 $G\left(x\right) = 0$。

**離散的版本**（[▶ 03:14](https://youtu.be/uyVA6HlNANw?t=194)）是同一回事。若 $\eta_i$ 任意，且

$$
\sum_{i=1}^NG_i\eta_i = 0
$$

取 $\eta_i = \delta_{ik}$，就得到 $G_k = 0$，而 $k$ 可以是 $1, \ldots, N$ 的任何一個。

於是得到 **Euler 方程**：

$$
\boxed{\frac{\partial f}{\partial y} - \frac{d}{dx}\frac{\partial f}{\partial y'} = 0, \qquad a \le x \le b}
$$

---

## 2. 補充：變分與參數化

[▶ 05:50](https://youtu.be/uyVA6HlNANw?t=350)

- **變分**：把極值函數 $y\left(x\right)$ 變成旁邊的函數，$y\left(x\right) \to y\left(x\right) + \delta y\left(x\right)$。
- **參數化**：把變化量寫成 $\delta y\left(x\right) = \alpha\,\eta\left(x\right)$，$\alpha$ 是可調的實參數。這樣泛函就變成 $\alpha$ 的普通函數，在 $\alpha = 0$ 取極值，很好處理。

$\eta\left(x\right)$ 的條件是一次可導、$\eta\left(a\right) = \eta\left(b\right) = 0$，其他任意。老師請學生用畫圖說服自己：這樣的變分**涵蓋了 $y\left(x\right)$ 所有可能的變化**，所以結果才可信。

---

## 3. 例題一：簡單的泛函

[▶ 07:58](https://youtu.be/uyVA6HlNANw?t=478)

這是[第 26 集](26-concept-of-functional.md)的第三個例子，端點值 $y\left(0\right) = y_0$、$y\left(1\right) = y_1$ 固定：

$$
F = \int_0^1dx\left[\frac{1}{2}y'^2 - \frac{3}{2}y^2\right]
$$

**第一步**：算兩個偏微分。

$$
\frac{\partial f}{\partial y} = -3y, \qquad \frac{\partial f}{\partial y'} = y'
$$

**第二步**：代入 Euler 方程。

$$
\frac{d}{dx}y' - \left(-3y\right) = 0 \quad\Longrightarrow\quad y'' = -3y
$$

**第三步**：解出來。微分兩次等於 $-3$ 乘自己，而 $3 = \left(\sqrt{3}\right)^2$：

$$
y\left(x\right) = A\cos\sqrt{3}x + B\sin\sqrt{3}x
$$

$A$、$B$ 由端點值 $y_0$、$y_1$ 決定。

> 以下**不是逐字稿內容**，是代入端點得到的係數：$A = y_0$，$B = \dfrac{y_1 - y_0\cos\sqrt{3}}{\sin\sqrt{3}}$。

---

## 4. Euler 方程的第二種形式

### 4.1 推導

[▶ 15:03](https://youtu.be/uyVA6HlNANw?t=903)

考慮 $f\left(y, y', x\right)$ 對 $x$ 的全微分，用連鎖律：

$$
\frac{df}{dx} = \frac{\partial f}{\partial y}y' + \frac{\partial f}{\partial y'}\frac{dy'}{dx} + \frac{\partial f}{\partial x}
$$

$y$ 是極值函數，所以用 Euler 方程把 $\frac{\partial f}{\partial y}$ 換成 $\frac{d}{dx}\frac{\partial f}{\partial y'}$，前兩項就合併成乘積的微分：

$$
\frac{df}{dx} = \left(\frac{d}{dx}\frac{\partial f}{\partial y'}\right)y' + \frac{\partial f}{\partial y'}\frac{dy'}{dx} + \frac{\partial f}{\partial x} = \frac{d}{dx}\left(y'\frac{\partial f}{\partial y'}\right) + \frac{\partial f}{\partial x}
$$

移項：

$$
\frac{d}{dx}\left(f - y'\frac{\partial f}{\partial y'}\right) = \frac{\partial f}{\partial x}
$$

如果 $f$ **不是 $x$ 的顯函數**，右邊是零，括號裡就是常數：

$$
\boxed{f - y'\frac{\partial f}{\partial y'} = \text{常數} \qquad \left(\text{只在 } \frac{\partial f}{\partial x} = 0 \text{ 時可用}\right)}
$$

【Q&A】[▶ 23:18](https://youtu.be/uyVA6HlNANw?t=1398) 同學問：如果 $f$ 是 $x$ 的顯函數，第一種形式也能用嗎？老師回答：可以，推導第一種形式時沒有用到這個條件，所以沒有限制。

### 4.2 用第二種形式重做例題一

[▶ 23:48](https://youtu.be/uyVA6HlNANw?t=1428)

$f = \frac{1}{2}y'^2 - \frac{3}{2}y^2$ 裡沒有直接出現 $x$，所以可以用：

$$
\frac{1}{2}y'^2 - \frac{3}{2}y^2 - y'\cdot y' = \text{常數} \quad\Longrightarrow\quad y'^2 = -3y^2 + c
$$

老師把剩下的當作練習：繼續解，應該得到和例題一相同的答案。

> 以下**不是逐字稿內容**，是依上式解完的步驟：分離變數後積分，
>
> $$
> \int\frac{dy}{\sqrt{c - 3y^2}} = \pm\int dx \quad\Longrightarrow\quad y = \sqrt{\frac{c}{3}}\sin\left(\pm\sqrt{3}x + \varphi\right)
> $$
>
> 展開後就是 $\cos\sqrt{3}x$ 和 $\sin\sqrt{3}x$ 的線性組合，和例題一相同。

---

## 5. 例題二：旋轉曲面的面積

### 5.1 題目

[▶ 29:32](https://youtu.be/uyVA6HlNANw?t=1772)

在 $xy$ 平面上固定兩點 $\left(x_1, y_1\right)$、$\left(x_2, y_2\right)$。把通過這兩點的連續曲線繞 $y$ 軸轉一圈（形狀不變），會掃出一個曲面。**哪一條曲線掃出的面積是極值？**

【Q&A】[▶ 33:58](https://youtu.be/uyVA6HlNANw?t=2038) 同學問曲線能不能往外凸。討論後得知：可以選往外凸的曲線，但越凸面積越大，沒有上限，所以這個極值應該是**極小**。

【口頭】老師說，這門課只求極值，不用二階項去判斷是極大還是極小，因為很複雜。通常像這題一樣，想一想就能判斷。

### 5.2 寫出面積

[▶ 38:13](https://youtu.be/uyVA6HlNANw?t=2293)

把曲面切成一圈一圈的細帶子。每一圈的面積是「長 $\times$ 寬」：
- 長 $=$ 圓周長 $2\pi x$（半徑就是 $x$，考慮 $x > 0$）
- 寬 $=$ 曲線上的一小段 $ds = \sqrt{dx^2 + dy^2} = \sqrt{1 + y'^2}\,dx$

$$
A = \int dA = 2\pi\int_{x_1}^{x_2}dx\,\underbrace{x\sqrt{1 + y'^2}}_{f}
$$

$2\pi$ 是常數，不影響極值條件。

### 5.3 解 Euler 方程

[▶ 45:54](https://youtu.be/uyVA6HlNANw?t=2754)

這裡的 $f$ **有直接出現 $x$**，所以不能用第二種形式，要用第一種。但是 $f$ 裡沒有 $y$，所以 $\frac{\partial f}{\partial y} = 0$：

$$
\frac{d}{dx}\frac{\partial f}{\partial y'} = \frac{d}{dx}\left(\frac{xy'}{\sqrt{1 + y'^2}}\right) = 0 \quad\Longrightarrow\quad \frac{xy'}{\sqrt{1 + y'^2}} = \text{常數} \equiv a
$$

平方後整理：

$$
y'^2 = \frac{a^2}{x^2}\left(1 + y'^2\right) \quad\Longrightarrow\quad y'^2 = \frac{a^2}{x^2 - a^2} \quad\Longrightarrow\quad y' = \pm\frac{a}{\sqrt{x^2 - a^2}}
$$

**正負號怎麼選？** 回到平方之前的式子：$x > 0$，根號也是正的，所以 $y'$ 和 $a$ **同號**，要取正號：

$$
y' = \frac{a}{\sqrt{x^2 - a^2}} \quad\Longrightarrow\quad y = \int\frac{a\,dx}{\sqrt{x^2 - a^2}}
$$

令 $x = a\cosh\theta$，得到

$$
\boxed{y = a\cosh^{-1}\left(\frac{x}{a}\right) + b}
$$

$a$、$b$ 由兩個固定點決定。

> 以下**不是逐字稿內容**，是補上積分的步驟（取 $a > 0$）：$x = a\cosh\theta$ 時，$dx = a\sinh\theta\,d\theta$，$\sqrt{x^2 - a^2} = a\sinh\theta$，所以
>
> $$
> y = \int\frac{a\cdot a\sinh\theta\,d\theta}{a\sinh\theta} = a\theta + b = a\cosh^{-1}\left(\frac{x}{a}\right) + b
> $$

**答案不是直線。** 老師留給學生想為什麼。

> 以下**不是逐字稿內容**，是依面積公式推論的：直線只讓曲線的**長度**最短，但面積是「周長 $2\pi x$ 乘上長度」再加總。曲線往 $y$ 軸靠一點，長度雖然變長，圓周卻變小，所以稍微凹進去，總面積反而更小。

> 【課本補充】課本 p. 215 把答案改寫成 $x = a\cosh\left(\dfrac{y - b}{a}\right)$，這是**懸鏈線（catenary）**，也就是繩子兩端固定、自然下垂的形狀。

---

## 6. 一頁速查表

| 概念 / 主題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 被積部分為零 | $\int_a^bdx\,G\eta = 0$、$\eta$ 任意 $\Rightarrow G = 0$ | 讓 $\eta$ 無限接近 $\delta\left(x - x_0\right)$ |
| Euler 方程 | $\frac{\partial f}{\partial y} - \frac{d}{dx}\frac{\partial f}{\partial y'} = 0$ | 沒有使用限制 |
| 第二種形式 | $f - y'\frac{\partial f}{\partial y'} =$ 常數 | 只在 $\frac{\partial f}{\partial x} = 0$ 時可用 |
| 例題一 | $y = A\cos\sqrt{3}x + B\sin\sqrt{3}x$ | $y'' = -3y$ |
| 旋轉曲面的面積 | $A = 2\pi\int dx\,x\sqrt{1 + y'^2}$ | 周長乘上帶子寬度 |
| 例題二 | $y = a\cosh^{-1}\left(\frac{x}{a}\right) + b$ | $f$ 沒有 $y$，所以 $\frac{\partial f}{\partial y'}$ 是常數 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Euler 方程的兩種形式 | 第 29 集（10-1）：擺線與測地線 |
| 泛函取極值 | 課本第七章：分析力學 |

---

## 附：本集一句話總結

> **要讓泛函取極值，就解 Euler 方程；如果 $f$ 沒有直接出現 $x$，可以改用比較省事的第二種形式；如果 $f$ 沒有直接出現 $y$，$\frac{\partial f}{\partial y'}$ 就是常數。**

---

*筆記依據林立教授「理論力學（一）」9-3 錄影逐字稿（whisper large-v3-turbo，48:12）、黑板影格與 `Thornton & Marion`（5th ed.）§§6.3–6.4 整理。*
