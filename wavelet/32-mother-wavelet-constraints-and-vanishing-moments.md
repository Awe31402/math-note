---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 32
lecture: 12/13-3（第十四週第三節）
date: 12/13
video: https://youtu.be/uve0MgUmuVk
notes: 講義 `TFW12.pdf`（XII. Wavelet Transform）12-F Mother Wavelet pp. 387–394（筆跡檔 `TFW_Write7.pdf` pp. 387–394）
---

# 第 32 集 · 12/13-3：Mother wavelet 的條件——Mexican hat、compact support 與 vanishing moments [▶ 影片](https://youtu.be/uve0MgUmuVk)

← 上一集：[31](31-haar-properties-and-continuous-wavelet-transform.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：（播放清單到此結束）

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 32 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（52:25，whisper large-v3-turbo）＋ 講義 `TFW12.pdf` pp. 387–394、`TFW_Write7.pdf` pp. 387–394
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「$\psi$ function」聽成「Sight Function／賽番曲／菜番区／Side Function」，「mother wavelet」聽成「妈的维吾尔班群／Modern Wealth Function／Model Vivid Function／Maladden-Webbit／马尔维比特／巴勒維吾德」，「Haar 轉換／Haar basis」聽成「哈嘴峰／哈纯凤／HartFone／Hot Basis／Hat Hs／Habesies／踏飛起詞」，「高頻」聽成「高品／包皮／靠平」，「高斯函數」聽成「高色函数／高氏函数／高四函数／高尺寒数／Calcium」，「微分」聽成「维分／為分／委員」，「Mexican hat function」聽成「墨西哥茂的翻译字／木星恶茂的一个班子式／默契与茂／波形克帽」，「LoG（Laplacian of Gaussian）」聽成「Languashimov高群」，「Laplacian」聽成「哪滑许」，「compact support」聽成「堪贝的support／tumbly support／Cumper Support／Hunter support／Cutter Support」，「rectangular function」聽成「人肯定要的funch」，「實數」聽成「時速／时数」，「複數」聽成「付出」，「even / odd」聽成「一人对称／Evan／阿的对称／Arc對稱／up阪群／art function」，「vanishing moment」聽成「Babish 摩梅特／Vedish Moment／Ventage Moment／Vegic Warpeter／Ganish Moment／Venage Moment／Ledged Moment／bench moment／Dedish Moment」，「moment」聽成「Morphette」，「內積」聽成「內機／重年纪」，「DOG」聽成「BOG／Dog是五官的」，「Derivative」聽成「Divential／Defential」，「雜訊」聽成「杂菌」，「frequency domain」聽成「Vigant domain／VivetDomain／Fliquence Domain」，「常數」聽成「阐数／殘數／纏速」，「admissibility criterion」聽成「VTB」。板書段（[▶ 04:37](https://youtu.be/uve0MgUmuVk?t=277)–[▶ 05:44](https://youtu.be/uve0MgUmuVk?t=344)、[▶ 06:47](https://youtu.be/uve0MgUmuVk?t=407)、[▶ 21:53](https://youtu.be/uve0MgUmuVk?t=1313)、[▶ 31:00](https://youtu.be/uve0MgUmuVk?t=1860)、[▶ 40:15](https://youtu.be/uve0MgUmuVk?t=2415)–[▶ 40:47](https://youtu.be/uve0MgUmuVk?t=2447)、[▶ 49:43](https://youtu.be/uve0MgUmuVk?t=2983)–[▶ 50:22](https://youtu.be/uve0MgUmuVk?t=3022)）出現 whisper 幻覺字幕（「請不吝點讚…」、「感謝觀看」、「我也不知道」），推導依講義與前後文補回並另行標註。

> 本集是播放清單的最後一集，接續講 **mother wavelet $\psi\left(t\right)$ 怎麼選**：先介紹 Haar 以外的常見選擇——高斯函數的二次微分 **Mexican hat function**（又稱 LoG），用「時域微分 ＝ 頻域乘 $j2\pi f$」說明微分越多次、高頻越多；接著逐一講 mother wavelet 的四個條件：**(1) compact support**（只在有限區間不為零，才能分析局部特徵）、**(2) 實數**（複數乘法約是實數的 4 倍計算量）、**(3) 偶對稱或奇對稱**、**(4) vanishing moments**——小波領域判斷高低頻的方式。老師定義 $m_k = \int t^k\psi\left(t\right)dt$，說明 vanishing moment 為 $p$ 就能把 $p-1$ 次以下的多項式（低頻）內積成零，算出 Haar 與 DOG 為 $1$、Mexican hat 為 $2$，並用頻域性質證明「高斯函數微分 $p$ 次，vanishing moment 就是 $p$」；最後比較兩張實驗圖，指出 vanishing moment 高能凸顯細節，但太高會放大雜訊，實務上 $2$～$6$ 就夠。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Mexican hat function：高斯函數的二次微分](#1-mexican-hat-function高斯函數的二次微分)
  - [1.1 定義與名稱](#11-定義與名稱)
  - [1.2 為什麼微分會變高頻](#12-為什麼微分會變高頻)
- [2. 條件一：Compact support](#2-條件一compact-support)
- [3. 條件二：實數](#3-條件二實數)
- [4. 條件三：偶對稱或奇對稱](#4-條件三偶對稱或奇對稱)
- [5. 條件四：Vanishing moments](#5-條件四vanishing-moments)
  - [5.1 定義](#51-定義)
  - [5.2 為什麼和高低頻有關](#52-為什麼和高低頻有關)
  - [5.3 Haar basis 的 vanishing moment](#53-haar-basis-的-vanishing-moment)
  - [5.4 Mexican hat 的 vanishing moment：觀察法](#54-mexican-hat-的-vanishing-moment觀察法)
  - [5.5 Mexican hat 的 vanishing moment：頻域證明](#55-mexican-hat-的-vanishing-moment頻域證明)
  - [5.6 為什麼要求 ∫ψ(t)dt = 0](#56-為什麼要求-ψtdt--0)
  - [5.7 實驗比較：DOG（VM = 1）vs. Mexican hat（VM = 2）](#57-實驗比較dogvm--1vs-mexican-hatvm--2)
  - [5.8 Vanishing moment 不是越大越好](#58-vanishing-moment-不是越大越好)
  - [5.9 一般化：高斯函數微分 p 次，VM = p](#59-一般化高斯函數微分-p-次vm--p)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續內容的連結](#7-與後續內容的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版頁碼比新版 `TFW12.pdf` 約少 $32$ 頁（課堂說的 pp. 356–361 對應新版 pp. 388–393；兩張實驗圖課堂說 pp. 358–359，新版是 pp. 391–392）。下表一律用新版頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| $\psi$ 要盡量高頻；Haar 不夠完美 | [▶ 00:00](https://youtu.be/uve0MgUmuVk?t=0) | `TFW12.pdf` p. 387 |
| Mexican hat（LoG）；微分 ↔ 乘 $j2\pi f$ | [▶ 00:31](https://youtu.be/uve0MgUmuVk?t=31) | `TFW12.pdf` p. 387 |
| 條件一：compact support | [▶ 07:39](https://youtu.be/uve0MgUmuVk?t=459) | `TFW12.pdf` p. 388 |
| 條件二：實數 | [▶ 11:53](https://youtu.be/uve0MgUmuVk?t=713) | `TFW12.pdf` p. 388 |
| 條件三：偶／奇對稱 | [▶ 13:59](https://youtu.be/uve0MgUmuVk?t=839) | `TFW12.pdf` pp. 388–389 |
| 條件四：vanishing moments 定義與意義 | [▶ 15:00](https://youtu.be/uve0MgUmuVk?t=900) | `TFW12.pdf` p. 390 |
| Haar、Mexican hat 的 VM；頻域證明 | [▶ 21:14](https://youtu.be/uve0MgUmuVk?t=1274) | `TFW12.pdf` p. 390 |
| DOG vs. Mexican hat 實驗圖；VM 不宜太大 | [▶ 42:22](https://youtu.be/uve0MgUmuVk?t=2542) | `TFW12.pdf` pp. 391–392 |
| 高斯函數微分 $p$ 次 → VM $= p$ | [▶ 47:37](https://youtu.be/uve0MgUmuVk?t=2857) | `TFW12.pdf` p. 393 |

---

## 1. Mexican hat function：高斯函數的二次微分

### 1.1 定義與名稱

[▶ 00:00](https://youtu.be/uve0MgUmuVk?t=0) 連續小波轉換是把輸入和 $\psi$ 做內積。$\psi$ 的選擇有無限多種，但都要盡量維持 Haar 的精神：**$\psi$ 盡量是高頻的函數**。

[▶ 00:31](https://youtu.be/uve0MgUmuVk?t=31) Haar basis 只在中間有劇烈變化，其他地方都是常數，所以**不是完美的高頻成分**。文獻上有各種方法定義 $\psi$，其中一種常見的方法是**對高斯函數做微分**。

**Mexican hat function**（p. 387）[▶ 01:02](https://youtu.be/uve0MgUmuVk?t=62)：

$$\psi\left(t\right) = \frac{2^{5/4}}{\sqrt{3}}\left(1 - 2\pi t^2\right)e^{-\pi t^2}$$

它其實就是**高斯函數的二次微分再乘上某個常數**。驗證：

$$\frac{d}{dt}e^{-\pi t^2} = -2\pi t\,e^{-\pi t^2}$$

$$\frac{d^2}{dt^2}e^{-\pi t^2} = -2\pi e^{-\pi t^2} + \left(-2\pi t\right)^2 e^{-\pi t^2} = \left(4\pi^2 t^2 - 2\pi\right)e^{-\pi t^2} = -2\pi\left(1 - 2\pi t^2\right)e^{-\pi t^2}$$

所以 $\psi\left(t\right) = -\frac{2^{5/4}}{2\pi\sqrt{3}}\,\frac{d^2}{dt^2}e^{-\pi t^2}$，的確只差一個常數。

**兩個名字** [▶ 01:32](https://youtu.be/uve0MgUmuVk?t=92)：

- **LoG（Laplacian of Gaussian）**：工程數學學過，Laplacian 就是二次微分的意思，所以高斯函數的二次微分叫 LoG。【口頭】看起來很像數學的對數 log。
- [▶ 02:43](https://youtu.be/uve0MgUmuVk?t=163) **Mexican hat function**：形狀像西部片裡墨西哥人戴的帽子——中間高高的，兩邊帽緣壓得很低，因此得名。

### 1.2 為什麼微分會變高頻

[▶ 03:16](https://youtu.be/uve0MgUmuVk?t=196) 時域微分，頻域就乘上 $j2\pi f$：

$$\frac{d}{dt}x\left(t\right) \;\xleftrightarrow{\ \mathrm{FT}\ }\; j2\pi f\,X\left(f\right)$$

- $f$ 越高，乘上的量越大；
- [▶ 03:46](https://youtu.be/uve0MgUmuVk?t=226) 高斯函數的傅立葉轉換還是高斯（低頻函數）。微分一次，低頻成分被壓下來、高頻成分被放大；**微分越多次，高頻成分越多**。

所以 Mexican hat 等於把高斯函數的高頻成分放大了。[▶ 06:15](https://youtu.be/uve0MgUmuVk?t=375) 以此類推，對任何函數做多次微分，都能放大高頻成分，當作小波轉換的 $\psi$（mother wavelet）。

[▶ 06:47](https://youtu.be/uve0MgUmuVk?t=407) 但「高頻成分比較多」只是 mother wavelet 的要件之一。

（[▶ 04:37](https://youtu.be/uve0MgUmuVk?t=277)–[▶ 05:44](https://youtu.be/uve0MgUmuVk?t=344) 這段逐字稿是亂碼，老師可能在畫 p. 387 的 Mexican hat 圖形。）

---

## 2. 條件一：Compact support

[▶ 07:39](https://youtu.be/uve0MgUmuVk?t=459) 講義 pp. 388–393 列出 mother wavelet 需要的條件。第一個最重要：**compact support**（p. 388）。

**Support 的定義** [▶ 08:13](https://youtu.be/uve0MgUmuVk?t=493)：函數**不等於零的區域**。

例：[▶ 09:18](https://youtu.be/uve0MgUmuVk?t=558) 矩形函數在 $-\frac{1}{2}$ 到 $\frac{1}{2}$ 之間等於 $1$、其他地方等於 $0$，它的 support 就是 $\left[-\frac{1}{2}, \frac{1}{2}\right]$。

**Compact support**：support 的寬度**不是無限大**。

**為什麼需要？** [▶ 09:50](https://youtu.be/uve0MgUmuVk?t=590) 小波轉換最主要的精神是擷取訊號在**局部區域**的成分。所以希望 $\psi$ 跟 Haar 的 row 一樣，只在一個區間內不為零、其他地方為零，才能分析訊號在非常局部區域裡的成分。

> ⚠️ 逐字稿缺字：[▶ 10:52](https://youtu.be/uve0MgUmuVk?t=652) 原字幕「分析出我們訊號在非常局部區域裡面的一個低頻的成分」，依前後文（小波擷取高頻）應為「**高頻**」。

**兩個例子都滿足嗎？** [▶ 10:52](https://youtu.be/uve0MgUmuVk?t=652)

- **Haar**：很明顯滿足。
- **Mexican hat**：理論上高斯函數在任何 $t$ 都不為零。但第 08 集學過，$e^{-\pi t^2}$ 在 $\left|t\right| > 1.9143$ 時已經**近似於零**（小於 $10^{-5}$）。所以實務上 Mexican hat 也滿足 compact support。

---

## 3. 條件二：實數

[▶ 11:53](https://youtu.be/uve0MgUmuVk?t=713) 第二個條件：$\psi$ 盡量是**實數（real）**（p. 388）。

Haar 的另一個優點是容易計算：跟傅立葉轉換相比，它不但是有理數，而且是實數。[▶ 12:24](https://youtu.be/uve0MgUmuVk?t=744) 如果 $\psi$ 是複數，做內積（相乘）需要的計算就多很多。

【課堂討論】[▶ 12:24](https://youtu.be/uve0MgUmuVk?t=744) 老師問：**一個複數乘法等於幾次實數乘法？** 有同學說兩個，老師說應該更多；另一位同學答**四個**，老師說沒錯。

$$\left(a + jb\right)\left(c + jd\right) = \left(ac - bd\right) + j\left(ad + bc\right)$$

展開共有 $ac$、$bd$、$ad$、$bc$ **四項**乘法。

[▶ 13:29](https://youtu.be/uve0MgUmuVk?t=809) 【口頭】複數在數學課本常出現，但在工程上有點不方便——複數運算量通常是實數的**四倍左右**。所以能簡化成實數運算就盡量簡化。

---

## 4. 條件三：偶對稱或奇對稱

[▶ 13:59](https://youtu.be/uve0MgUmuVk?t=839) 第三個條件：$\psi$ 盡量是**偶對稱（even）或奇對稱（odd）**（pp. 388–389）：

$$\psi\left(t\right) = \psi\left(-t\right) \quad \text{或} \quad \psi\left(t\right) = -\psi\left(-t\right)$$

這也是從 Haar 延伸來的：Haar 的 row 不是 $\left[1, 1\right]$ 就是 $\left[1, -1\right]$——$\left[1, 1\right]$ 是偶對稱，$\left[1, -1\right]$ 是奇對稱。

[▶ 14:30](https://youtu.be/uve0MgUmuVk?t=870) 即使把 mother wavelet 變複雜，Mexican hat 仍是偶對稱。可以驗證：

- 高斯函數做**偶數次**（2、4、6…）微分 → 偶函數；
- 做**奇數次**（1、3、5…）微分 → 奇函數。

（因為微分一次，奇偶性就互換一次；高斯函數本身是偶函數。）

【講義補充】p. 389 推導了對稱的好處。若 $\psi\left(t\right) = \psi\left(-t\right)$，令 $t_1 = t - a$：

$$X_w\left(a, b\right) = \frac{1}{\sqrt{b}}\int_{-\infty}^{\infty} x\left(t_1 + a\right)\psi\left(\frac{t_1}{b}\right)dt_1$$

把積分拆成 $t_1 < 0$ 和 $t_1 > 0$ 兩段，負的那段令 $t_2 = -t_1$，再用 $\psi\left(-t_2/b\right) = \psi\left(t_2/b\right)$：

$$X_w\left(a, b\right) = \frac{1}{\sqrt{b}}\int_{0}^{\infty}\left[x\left(a + t_1\right) + x\left(a - t_1\right)\right]\psi\left(\frac{t_1}{b}\right)dt_1$$

先把對稱的兩點相加再乘 $\psi$，**乘法次數約減半**。課堂沒有講這段推導。

---

## 5. 條件四：Vanishing moments

### 5.1 定義

[▶ 15:00](https://youtu.be/uve0MgUmuVk?t=900) 第四個條件是 **vanishing moments**，這個名詞大家可能是第一次接觸。

[▶ 15:31](https://youtu.be/uve0MgUmuVk?t=931) 我們說 mother wavelet 要是高頻函數。但在小波領域，**判斷一個東西是高頻還是低頻，並不是做傅立葉轉換**，而是看它的 **vanishing moment**。

[▶ 16:33](https://youtu.be/uve0MgUmuVk?t=993) **第 $k$ 個 moment**（大學數學學過）：把 $\psi$ 和 $t^k$ 做內積（p. 390）：

$$m_k = \int_{-\infty}^{\infty} t^k\,\psi\left(t\right)dt$$

**Vanishing moment** [▶ 17:07](https://youtu.be/uve0MgUmuVk?t=1027)：若

$$m_0 = m_1 = m_2 = \cdots = m_{p-1} = 0, \quad \text{但} \quad m_p \neq 0$$

則稱 $\psi\left(t\right)$ 有 **$p$ 個 vanishing moments**。

### 5.2 為什麼和高低頻有關

[▶ 17:38](https://youtu.be/uve0MgUmuVk?t=1058) $m_k$ 是 $\psi$ 和 $t^k$ 的內積。高頻訊號是變化比較快的訊號，$k$ 越大，$t^k$ 越偏高頻；$k$ 小的 $t^k$ 是低頻。

[▶ 18:38](https://youtu.be/uve0MgUmuVk?t=1118) 如果 $\psi$ 是高頻的東西，它和所有低頻成分做內積應該要等於零。

[▶ 19:41](https://youtu.be/uve0MgUmuVk?t=1181) 若 $\psi$ 的 vanishing moment 是 $p$，則對**任何 $p-1$ 次以下的多項式**

$$x\left(t\right) = c_0 + c_1 t + \cdots + c_{p-1}t^{p-1}$$

由線性：

$$\int x\left(t\right)\psi\left(t\right)dt = c_0 m_0 + c_1 m_1 + \cdots + c_{p-1}m_{p-1} = 0$$

[▶ 20:13](https://youtu.be/uve0MgUmuVk?t=1213) 而越低頻的訊號變化越緩慢，就能用越低階的多項式表示：

| 訊號 | 多項式 |
|---|---|
| 完全不變 | 常數（$0$ 次） |
| 線性變動（有趨勢） | $1$ 次 |
| 拋物線形態 | $2$ 次 |

[▶ 20:44](https://youtu.be/uve0MgUmuVk?t=1244) 例如一個可用二次多項式表示的低頻訊號，若 $\psi$ 的 vanishing moment $\geq 3$，內積就是 $0$。

所以：

> **Vanishing moment 越高，$\psi$ 越偏高頻**；經過內積後被濾掉的低頻成分越多（p. 390）。

### 5.3 Haar basis 的 vanishing moment

【課堂討論】[▶ 21:14](https://youtu.be/uve0MgUmuVk?t=1274) 老師問：Haar basis（一邊 $1$、一邊 $-1$）的 vanishing moment 是多少？

（[▶ 21:53](https://youtu.be/uve0MgUmuVk?t=1313) 同學回答的過程被幻覺字幕蓋掉。）[▶ 22:49](https://youtu.be/uve0MgUmuVk?t=1369) 結論：

- **$m_0 = 0$**：積分的物理意義是「水平線以上的面積 $-$ 水平線以下的面積」。Haar 是奇函數，負的半邊值為 $1$、正的半邊值為 $-1$，正負面積剛好抵消。
- **$m_1 \neq 0$** [▶ 23:47](https://youtu.be/uve0MgUmuVk?t=1427)：看 $t\,\psi\left(t\right)$——
  - $t < 0$：$t \times 1 < 0$；
  - $t > 0$：$t \times \left(-1\right) < 0$。

  [▶ 24:47](https://youtu.be/uve0MgUmuVk?t=1487) $t\psi\left(t\right)$ 處處 $\leq 0$，積分一定小於 $0$，不等於 $0$。

所以 Haar 的 **vanishing moment $= 1$**。

### 5.4 Mexican hat 的 vanishing moment：觀察法

【課堂討論】[▶ 25:17](https://youtu.be/uve0MgUmuVk?t=1517) 老師問：Mexican hat 的 vanishing moment 是多少？

- **$m_0$** [▶ 25:48](https://youtu.be/uve0MgUmuVk?t=1548)：看起來水平線以上的面積和水平線以下的面積一樣，所以 $m_0 = 0$（5.5 節用頻域證明）。
- **$m_1 = 0$** [▶ 26:18](https://youtu.be/uve0MgUmuVk?t=1578)：$t$ 是奇函數、Mexican hat 是偶函數，奇 $\times$ 偶 $=$ 奇。奇函數從 $-\infty$ 積到 $\infty$ 一定是 $0$。
- **$m_2$** [▶ 26:49](https://youtu.be/uve0MgUmuVk?t=1609)：可能就不為零了。

所以 Mexican hat 的 **vanishing moment $= 2$**。

[▶ 27:21](https://youtu.be/uve0MgUmuVk?t=1641) 以 vanishing moment 的觀點，用 Mexican hat 當 mother wavelet **比 Haar 更偏高頻**（$2 > 1$）。

### 5.5 Mexican hat 的 vanishing moment：頻域證明

[▶ 27:55](https://youtu.be/uve0MgUmuVk?t=1675) 用看的只是觀察，也可以用計算的方法。Mexican hat 直接積分不好算，但可以借用頻域。

**工具一：積分 ＝ 傅立葉轉換在 $f = 0$ 的值。**

【課堂討論】[▶ 28:26](https://youtu.be/uve0MgUmuVk?t=1706) 老師問：函數從 $-\infty$ 積到 $\infty$，跟它的傅立葉轉換有什麼關係？同學答：等於傅立葉轉換在 $f = 0$ 的值。老師說非常好。

$$\Psi\left(f\right) = \int_{-\infty}^{\infty}\psi\left(t\right)e^{-j2\pi ft}dt \quad\Rightarrow\quad \Psi\left(0\right) = \int_{-\infty}^{\infty}\psi\left(t\right)dt = m_0$$

[▶ 28:56](https://youtu.be/uve0MgUmuVk?t=1736) 代 $f = 0$，$e^{-j2\pi ft}$ 就不見了，剩下原本函數的積分。

**Step 1：求 Mexican hat 的傅立葉轉換。** [▶ 29:57](https://youtu.be/uve0MgUmuVk?t=1797)

- 高斯函數的傅立葉轉換還是高斯：$e^{-\pi t^2} \leftrightarrow e^{-\pi f^2}$；
- 【課堂討論】[▶ 30:29](https://youtu.be/uve0MgUmuVk?t=1829) 二次微分的傅立葉轉換？同學答：乘上 $f$ 的平方（再乘常數）。

$$\psi\left(t\right) = C\,\frac{d^2}{dt^2}e^{-\pi t^2} \quad\Rightarrow\quad \Psi\left(f\right) = C\left(j2\pi f\right)^2 e^{-\pi f^2} = -4\pi^2 C\,f^2 e^{-\pi f^2}$$

**Step 2：$m_0$。** [▶ 31:51](https://youtu.be/uve0MgUmuVk?t=1911) 代 $f = 0$：$\Psi\left(0\right) = 0$，所以 $m_0 = 0$。

**$m_1 = 0$** [▶ 32:21](https://youtu.be/uve0MgUmuVk?t=1941)：如 5.4 節，奇函數積分為零，很容易。

**$m_2$ 怎麼判斷？** [▶ 32:53](https://youtu.be/uve0MgUmuVk?t=1973) $t^2$ 是偶函數，Mexican hat 也是偶函數，偶 $\times$ 偶 $=$ 偶，不能直接判斷積分是否為零。

**工具二：時域乘 $t^k$ ＝ 頻域做 $k$ 次微分。**

[▶ 34:07](https://youtu.be/uve0MgUmuVk?t=2047) 同樣道理：

$$m_k = \int t^k\psi\left(t\right)dt = \mathrm{FT}\left[t^k\psi\left(t\right)\right]\Big|_{f=0}$$

【課堂討論】[▶ 35:49](https://youtu.be/uve0MgUmuVk?t=2149) 老師問：時域乘上 $t^k$，頻域要做什麼？同學答：做微分。

[▶ 36:20](https://youtu.be/uve0MgUmuVk?t=2180) 和「時域微分 → 頻域乘 $f$」反過來：時域乘 $t$ → 頻域做微分，再乘一個常數。

> 以下**不是逐字稿內容**，是補上老師說「再乘某個常數」的確切值：由 $\Psi\left(f\right) = \int\psi\left(t\right)e^{-j2\pi ft}dt$，對 $f$ 微分得 $\frac{d\Psi}{df} = \int\left(-j2\pi t\right)\psi\left(t\right)e^{-j2\pi ft}dt$，所以 $t\,\psi\left(t\right) \leftrightarrow \frac{j}{2\pi}\frac{d\Psi}{df}$，進而 $t^k\psi\left(t\right) \leftrightarrow \left(\frac{j}{2\pi}\right)^k\frac{d^k\Psi}{df^k}$。

[▶ 37:37](https://youtu.be/uve0MgUmuVk?t=2257) 乘 $t^k$ 就在頻域做 $k$ 次微分；討論「會不會等於零」時常數不影響。所以

$$m_k = \left(\frac{j}{2\pi}\right)^k \Psi^{\left(k\right)}\left(0\right)$$

[▶ 38:09](https://youtu.be/uve0MgUmuVk?t=2289) 也就是：**對 $\Psi\left(f\right)$ 微分 $k$ 次，再代 $f = 0$。**

**Step 3：$k = 1$。** [▶ 38:39](https://youtu.be/uve0MgUmuVk?t=2319) $\Psi\left(f\right) \propto f^2 e^{-\pi f^2}$，微分一次：

$$\frac{d}{df}\left(f^2 e^{-\pi f^2}\right) = 2f\,e^{-\pi f^2} - 2\pi f^3 e^{-\pi f^2}$$

只出現 $f^1$ 和 $f^3$，**沒有常數項**，代 $f = 0$ 一定是 $0$。所以 $m_1 = 0$。

**Step 4：$k = 2$。** [▶ 39:12](https://youtu.be/uve0MgUmuVk?t=2352) 再微分一次：

$$\frac{d^2}{df^2}\left(f^2 e^{-\pi f^2}\right) = \left(2 - 10\pi f^2 + 4\pi^2 f^4\right)e^{-\pi f^2}$$

$f^2$ 微分兩次變成**常數** $2$，代 $f = 0$ 得 $2 \neq 0$。所以 $m_2 \neq 0$。

[▶ 41:17](https://youtu.be/uve0MgUmuVk?t=2477) 結論：Mexican hat 的 vanishing moment $= 2$。判斷 vanishing moment 除了直接積分，**也能用傅立葉轉換的性質**。

（[▶ 40:15](https://youtu.be/uve0MgUmuVk?t=2415)–[▶ 40:47](https://youtu.be/uve0MgUmuVk?t=2447) 板書被幻覺字幕蓋掉；Step 4 的展開式是補上的完整計算，老師口述只強調「$f^2$ 微分兩次出現常數」。）

### 5.6 為什麼要求 ∫ψ(t)dt = 0

[▶ 41:50](https://youtu.be/uve0MgUmuVk?t=2510) 講義 p. 390 的 Question：**為什麼要求 $\int_{-\infty}^{\infty}\psi\left(t\right)dt = 0$？**

老師的說明：雖然 mother wavelet 的設計方法很多，但通常至少要求從 $-\infty$ 積到 $\infty$ 等於零。因為這樣就保證 $m_0 = 0$，**vanishing moment 至少大於等於 $1$**——至少能把常數（直流、最低頻）成分濾掉。

[▶ 42:22](https://youtu.be/uve0MgUmuVk?t=2542) Haar 和 Mexican hat 的積分都等於零，所以 vanishing moment 都至少是 $1$。

### 5.7 實驗比較：DOG（VM = 1）vs. Mexican hat（VM = 2）

[▶ 42:22](https://youtu.be/uve0MgUmuVk?t=2542) 講義 pp. 391–392 用兩個例子做連續小波轉換：

1. **高斯函數的一次微分**，簡稱 **DOG**（[▶ 42:52](https://youtu.be/uve0MgUmuVk?t=2572) 老師口述為 Differential of Gaussian；講義寫 "the 1st order derivation of the Gaussian function"）；
2. **高斯函數的二次微分**，即 Mexican hat。

**DOG 的 vanishing moment** [▶ 43:28](https://youtu.be/uve0MgUmuVk?t=2608)：

- DOG 是奇函數，積分一定為零 → $m_0 = 0$；
- [▶ 43:59](https://youtu.be/uve0MgUmuVk?t=2639) DOG 在 $t < 0$ 為正、$t > 0$ 為負；乘上 $t$（$t < 0$ 為負、$t > 0$ 為正）：負 $\times$ 正 $=$ 負，正 $\times$ 負 $=$ 負。$t\psi\left(t\right)$ 處處為負，積分不可能為零 → $m_1 \neq 0$。

所以 DOG 的 **vanishing moment $= 1$**。

**比較兩張圖** [▶ 44:30](https://youtu.be/uve0MgUmuVk?t=2670)（注意圖中 $b$ 軸方向相反）：

- **Mexican hat（VM $= 2$）**：細節比較明顯；變化比較微小的地方也能看出一條一條的特徵。
- **DOG（VM $= 1$）**：[▶ 45:03](https://youtu.be/uve0MgUmuVk?t=2703) 原本比較重要的邊緣，輸出仍非常明顯；但比較小、比較細微的邊緣就不那麼明顯。

[▶ 45:34](https://youtu.be/uve0MgUmuVk?t=2734) 結論：

- vanishing moment 較高 → 較能凸顯訊號的**細節、高頻部分**；
- vanishing moment 較小 → 只能凸顯比較大範圍的高頻成分，細微的高頻成分凸顯不出來。

所以使用小波轉換時，通常要求 vanishing moment **不能太小**。

### 5.8 Vanishing moment 不是越大越好

[▶ 46:04](https://youtu.be/uve0MgUmuVk?t=2764) vanishing moment 越大越好嗎？不盡然。

[▶ 46:36](https://youtu.be/uve0MgUmuVk?t=2796) 高頻的東西可能是影像的**邊緣**，但也可能是**雜訊**。vanishing moment 設得太大，邊緣固然被凸顯，**雜訊也會被放大**。

[▶ 47:07](https://youtu.be/uve0MgUmuVk?t=2827) 實務上，vanishing moment **大約 $2$ 到 $6$ 就夠用**；用大於 $6$ 的 mother wavelet 通常沒什麼意義，因為雜訊也會凸顯出來。

### 5.9 一般化：高斯函數微分 p 次，VM = p

【課堂討論】[▶ 47:37](https://youtu.be/uve0MgUmuVk?t=2857) 高斯函數微分一次 VM $= 1$，微分兩次 VM $= 2$。以此類推，微分 $p$ 次 VM 是多少？同學答：$p$。老師說沒錯（p. 393）：

$$\psi\left(t\right) = \frac{d^p}{dt^p}e^{-\pi t^2} \quad\Rightarrow\quad \text{vanishing moment} = p$$

[▶ 48:09](https://youtu.be/uve0MgUmuVk?t=2889) 所以想要任意的 vanishing moment 很簡單：要 $3$ 就微分 $3$ 次，要 $100$ 就微分 $100$ 次。

**證明**（[▶ 48:39](https://youtu.be/uve0MgUmuVk?t=2919)；[▶ 49:43](https://youtu.be/uve0MgUmuVk?t=2983)–[▶ 50:22](https://youtu.be/uve0MgUmuVk?t=3022) 板書被幻覺字幕蓋掉，依前後文補完）：

**Step 1**：

$$\Psi\left(f\right) = \left(j2\pi f\right)^p e^{-\pi f^2} = \left(j2\pi\right)^p f^p e^{-\pi f^2}$$

**Step 2**：$m_k \propto \Psi^{\left(k\right)}\left(0\right)$。把 $e^{-\pi f^2}$ 展開成冪級數 $\sum_{n=0}^{\infty}\frac{\left(-\pi\right)^n}{n!}f^{2n}$，則

$$\Psi\left(f\right) = \left(j2\pi\right)^p\left(f^p - \pi f^{p+2} + \frac{\pi^2}{2}f^{p+4} - \cdots\right)$$

最低次項是 $f^p$。

**Step 3：$k < p$** [▶ 50:52](https://youtu.be/uve0MgUmuVk?t=3052)：微分 $k$ 次後，最低次項變成 $f^{p-k}$（次數仍 $\geq 1$），**還沒有出現常數項**。代 $f = 0$ 得 $0$。所以 $m_0 = \cdots = m_{p-1} = 0$。

**Step 4：$k = p$** [▶ 51:23](https://youtu.be/uve0MgUmuVk?t=3083)：$f^p$ 微分 $p$ 次變成常數 $p!$，代 $f = 0$ 得

$$\Psi^{\left(p\right)}\left(0\right) = \left(j2\pi\right)^p p! \neq 0$$

所以 $m_p \neq 0$，vanishing moment 恰為 $p$。∎

> 註：老師口述「$k \geq p$ 時常數部分就出現了」。嚴格說，定義只需要 $m_p \neq 0$；$k > p$ 時有些 $m_k$ 仍可能為零（例如奇偶性造成的），不影響結論。

[▶ 51:53](https://youtu.be/uve0MgUmuVk?t=3113) 這是 mother wavelet 的第四個條件。第五個條件（**admissibility criterion**）留到下次講。

---

## 6. 一頁速查表

### 常見 mother wavelet

| 名稱 | 式子 | 對稱 | VM |
|---|---|---|---|
| Haar basis | 一邊 $1$、一邊 $-1$ | 奇 | $1$ |
| DOG（高斯一次微分） | $\propto \frac{d}{dt}e^{-\pi t^2} = -2\pi t\,e^{-\pi t^2}$ | 奇 | $1$ |
| Mexican hat ＝ LoG（高斯二次微分） | $\frac{2^{5/4}}{\sqrt3}\left(1 - 2\pi t^2\right)e^{-\pi t^2}$ | 偶 | $2$ |
| 高斯 $p$ 次微分 | $\frac{d^p}{dt^p}e^{-\pi t^2}$ | $p$ 偶→偶，$p$ 奇→奇 | $p$ |

### Mother wavelet 的條件（講義 pp. 388–394）

| 條件 | 意義 | 理由 |
|---|---|---|
| (1) Compact support | 不為零的區域寬度有限 | 分析局部特徵（像 Haar）；高斯在 $\left|t\right| > 1.9143$ 近似為零 |
| (2) Real | 實數 | 複數乘法 $=$ 4 次實數乘法 |
| (3) Even / odd | $\psi\left(t\right) = \pm\psi\left(-t\right)$ | 延續 Haar 的 $\left[1,1\right]$、$\left[1,-1\right]$；偶對稱可先相加再乘，乘法減半 |
| (4) Vanishing moments | $m_0 = \cdots = m_{p-1} = 0$，$m_p \neq 0$ | 濾掉 $p-1$ 次以下多項式（低頻）；越高越偏高頻 |
| (5) Admissibility | 下次講 | — |

### Vanishing moment 的關鍵工具

| 工具 | 公式 | 關鍵一步 |
|---|---|---|
| 定義 | $m_k = \int t^k\psi\left(t\right)dt$ | 和 $t^k$ 的內積 |
| 濾低頻 | VM $= p$ $\Rightarrow$ $\int\left(\sum_{i<p}c_i t^i\right)\psi\,dt = 0$ | 線性 |
| 積分 ↔ 頻域 | $\int\psi\,dt = \Psi\left(0\right)$ | 代 $f=0$ 使 $e^{-j2\pi ft} = 1$ |
| 乘 $t^k$ ↔ 微分 | $t^k\psi \leftrightarrow \left(\frac{j}{2\pi}\right)^k\Psi^{\left(k\right)}$ | 對 $\Psi\left(f\right)$ 的定義式微分 |
| 微分 ↔ 乘 $f$ | $\psi' \leftrightarrow j2\pi f\,\Psi$ | 微分放大高頻 |
| 高斯 $p$ 次微分 | $\Psi = \left(j2\pi f\right)^p e^{-\pi f^2}$，最低次項 $f^p$ | $k<p$ 無常數項 → $0$；$k=p$ 得 $p!\left(j2\pi\right)^p \neq 0$ |

### 實務

- $\int\psi\,dt = 0$ 保證 VM $\geq 1$；
- VM 高 → 細節明顯（Mexican hat 比 DOG 清楚）；VM 太高 → 雜訊放大；實務 VM $\approx 2$～$6$。

---

## 7. 與後續內容的連結

本集是播放清單的最後一集。

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 第五個條件：admissibility criterion $C_\psi = \int_0^\infty\frac{\left|\Psi\left(f\right)\right|^2}{\left|f\right|}df < \infty$ | 【講義補充】`TFW12.pdf` p. 394：為了可逆；本播放清單沒有錄到 |
| 反小波轉換 | 【講義補充】`TFW12.pdf` pp. 395–396（12-G Inverse Wavelet Transform），本播放清單沒有錄到 |
| Vanishing moment、compact support | 【講義補充】`TFW13.pdf`（Continuous WT with Discrete Coefficients）、`TFW14.pdf`（DWT，例如 Daubechies wavelet）會再用到；本播放清單沒有錄到 |

---

## 附：本集一句話總結

> **Mother wavelet 要偏高頻（例如高斯函數的二次微分 Mexican hat），並滿足 compact support、實數、偶／奇對稱與 vanishing moments 等條件；vanishing moment $p$ 代表 $\psi$ 與 $p-1$ 次以下多項式的內積為零，可用「積分 $=\Psi\left(0\right)$、乘 $t^k$ $=$ 頻域微分 $k$ 次」證明高斯函數微分 $p$ 次的 VM 就是 $p$；VM 越高越能凸顯細節，但太高會放大雜訊，實務上 $2$～$6$ 就夠。**

---

## ⚠️ 待確認清單

1. [▶ 04:37](https://youtu.be/uve0MgUmuVk?t=277)–[▶ 05:44](https://youtu.be/uve0MgUmuVk?t=344) 逐字稿是亂碼，老師這段講了什麼（推測在畫 Mexican hat 圖形）待回聽確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」12/13-3 錄影逐字稿（whisper large-v3-turbo，52:25）與講義 `TFW12.pdf`、`TFW_Write7.pdf` 整理。*
