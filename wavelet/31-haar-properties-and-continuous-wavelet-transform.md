---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 31
lecture: 12/13-2（第十四週第二節）
date: 12/13
video: https://youtu.be/9XYKE1earR0
notes: 講義 `TFW12.pdf`（XII. Wavelet Transform）12-B～12-F pp. 375–387（筆跡檔 `TFW_Write7.pdf` pp. 375–387）
---

# 第 31 集 · 12/13-2：Haar 轉換的特性與應用、小波發展史與連續小波轉換 [▶ 影片](https://youtu.be/9XYKE1earR0)

← 上一集：[30](30-wavelet-motivation-and-haar-construction.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[32](32-mother-wavelet-constraints-and-vanishing-moments.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 31 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（48:33，whisper large-v3-turbo）＋ 講義 `TFW12.pdf` pp. 375–387、`TFW_Write7.pdf` pp. 375–387
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Haar 轉換」聽成「哈醇鳳／哈纯凤／哈水坡／哈锤缝／Hartophone／Hart-ZenFort／哈贼获／哈瑟凤／Hot存放」，「row」聽成「肉／漏／LOW」，「傅立葉轉換」聽成「复利的转换／复业转换／伏列统／负列总汉」，「小波轉換」聽成「小波爪犯／小国转化／小火转化／巧合转换／巧克力而存放」，「連續小波轉換」聽成「continu-shorty成分／CANTIO修带复利的存货」，「VLSI」聽成「BLSI」，「AdaBoost」聽成「Edabusa」，「人臉辨識」聽成「人眼神这个辨识／能等颜」，「深度學習」聽成「地和人影」，「雀斑」聽成「缺帆」，「見樹不見林」聽成「见数不见」，「Morlet」聽成「Monit／Monique」，「Mallat」聽成「Monet」，「Meyer」聽成「Mare」，「Daubechies」聽成「Dobbage」，「JPEG 2000」聽成「这片的两线」，「JPEG」聽成「ZPEG」，「input / output」聽成「以复的／引吐／reput／Uput／奥复的／outfit」，「Fourier series」聽成「复列系历史／复列几书」，「DTFT」聽成「liquite type复列准分」，「mother wavelet」聽成「Math 维吾尼特／Munner-Varition／model为0／MOTHER WEIRITER」，「$\psi$」聽成「Sign／賽／赛番群」，「Gabor 轉換」聽成「Gamer随风」，「S 轉換」聽成「S 纯封／S3Port／X纯峰」，「$\delta$ function」聽成「data function」，「exponential function」聽成「eplication function」，「頻率」聽成「疲率／DV／低比」，「窄」聽成「改」。

> 本集先複習 Haar 矩陣的規則（用它猜 16 點、32 點 Haar 的特定 row），再說明 Haar 轉換的兩大特點：**沒有複數、沒有乘法、計算快**（但在電腦時代已不再是明顯優勢），以及至今仍被使用的真正理由——**能分析訊號在不同位置、不同尺度（scale）的高頻成分**，這正是 AdaBoost 人臉偵測等影像辨識用 Haar 特徵的原因；接著指出 Haar 的 $\pm 1$ 形態太粗糙，1980 年代學者因此把 Haar 一般化成**小波轉換**，介紹 Morlet、Mallat、Meyer、Daubechies 等人與三種形態的小波（連續／連續係數離散／離散）；最後定義**連續小波轉換** $X_w\left(a, b\right)$，說明 $a$（位置）對應時間、$b$（尺度）與頻率成反比，並與 Gabor 轉換比較：小波的窗寬**隨頻率改變**（低頻寬、高頻窄），概念類似 S 轉換。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習 Haar 矩陣的規則](#1-複習-haar-矩陣的規則)
- [2. Haar 轉換的特點](#2-haar-轉換的特點)
  - [2.1 沒有複數、計算快——但電腦時代優勢不再](#21-沒有複數計算快但電腦時代優勢不再)
  - [2.2 真正的優點：不同位置、不同尺度的高頻成分](#22-真正的優點不同位置不同尺度的高頻成分)
  - [2.3 應用：影像辨識與人臉偵測](#23-應用影像辨識與人臉偵測)
- [3. 從 Haar 到小波：±1 太粗糙](#3-從-haar-到小波1-太粗糙)
- [4. 小波轉換的發展史](#4-小波轉換的發展史)
- [5. 三種形態的小波轉換](#5-三種形態的小波轉換)
- [6. 連續小波轉換的定義](#6-連續小波轉換的定義)
  - [6.1 定義與符號 ψ](#61-定義與符號-ψ)
  - [6.2 a 與 b 的意義](#62-a-與-b-的意義)
- [7. 小波轉換 vs. Gabor 轉換：窗寬隨頻率改變](#7-小波轉換-vs-gabor-轉換窗寬隨頻率改變)
- [8. Mother wavelet 的選擇（開頭）](#8-mother-wavelet-的選擇開頭)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 講義 |
|---|---|---|
| 複習 Haar 矩陣規則；16 點、32 點的 row | [▶ 00:00](https://youtu.be/9XYKE1earR0?t=0) | `TFW12.pdf` pp. 376–377 |
| Haar 的特點：無複數、計算快 | [▶ 03:45](https://youtu.be/9XYKE1earR0?t=225) | `TFW12.pdf` pp. 380–381 |
| 不同位置、不同尺度的高頻成分 | [▶ 06:55](https://youtu.be/9XYKE1earR0?t=415) | `TFW12.pdf` pp. 375, 380 |
| 影像辨識、AdaBoost 人臉偵測 | [▶ 12:53](https://youtu.be/9XYKE1earR0?t=773) | 口頭 |
| $\pm 1$ 太粗糙 → 小波轉換 | [▶ 17:35](https://youtu.be/9XYKE1earR0?t=1055) | `TFW12.pdf` p. 381 |
| 小波發展史 | [▶ 21:22](https://youtu.be/9XYKE1earR0?t=1282) | `TFW12.pdf` p. 382 |
| 三種形態的小波；與傅立葉轉換四種形態比較 | [▶ 25:09](https://youtu.be/9XYKE1earR0?t=1509) | `TFW12.pdf` p. 383 |
| 連續小波轉換定義、$a$ 與 $b$ 的意義 | [▶ 29:59](https://youtu.be/9XYKE1earR0?t=1799) | `TFW12.pdf` p. 384 |
| 與 Gabor 轉換比較；類似 S 轉換 | [▶ 36:20](https://youtu.be/9XYKE1earR0?t=2180) | `TFW12.pdf` pp. 385–386 |
| Mother wavelet 的選擇（開頭） | [▶ 46:14](https://youtu.be/9XYKE1earR0?t=2774) | `TFW12.pdf` p. 387 |

---

## 1. 複習 Haar 矩陣的規則

[▶ 00:00](https://youtu.be/9XYKE1earR0?t=0) 上一集的規則：

- 2 點 Haar 和 2 點 DFT 形式一樣；
- 4 點：前兩個 row 把 2 點 Haar 每個元素重複兩次；後兩個 row 在對角的位置放 $\left[1, -1\right]$，其他地方為 $0$；
- 8 點：前四個 row 把 4 點 Haar 每個元素重複兩次；後四個 row 在對角的位置放 $\left[1, -1\right]$。

【課堂討論】[▶ 01:10](https://youtu.be/9XYKE1earR0?t=70) 老師問：**16 點 Haar 的第 10 個 row 長什麼樣子？** 同學答對。

- 16 點的第 9～16 個 row 都是「對角位置放 $\left[1, -1\right]$、其他為 $0$」；
- 第 9 個 row 是 $\left[1, -1, 0, \ldots, 0\right]$，所以第 10 個 row 是

$$\left[0, 0, 1, -1, 0, 0, \ldots, 0\right]$$

【課堂討論】[▶ 01:43](https://youtu.be/9XYKE1earR0?t=103) 老師再問：**32 點 Haar 的第 3 個 row 長什麼樣子？** 同學答對。

- 8 點的第 3 個 row 是 $\left[1, 1, -1, -1, 0, 0, 0, 0\right]$；
- [▶ 02:44](https://youtu.be/9XYKE1earR0?t=164) 8 點 → 16 點，每個元素重複兩次；16 點 → 32 點，再重複兩次。所以 8 點 → 32 點，每個元素重複**四次**：

$$\left[\underbrace{1, \ldots, 1}_{8\text{ 個}}, \underbrace{-1, \ldots, -1}_{8\text{ 個}}, \underbrace{0, \ldots, 0}_{16\text{ 個}}\right]$$

【口頭】[▶ 03:15](https://youtu.be/9XYKE1earR0?t=195) 掌握這個規則，**這次作業的倒數第二題**應該就能順利寫出來。

---

## 2. Haar 轉換的特點

### 2.1 沒有複數、計算快——但電腦時代優勢不再

[▶ 03:45](https://youtu.be/9XYKE1earR0?t=225) Haar 轉換最早的用意是**簡化傅立葉轉換的計算**。它的元素只有 $1$、$-1$（和 $0$）：

- **完全沒有複數**（傅立葉轉換有虛數 $j$）；
- **沒有無理數**（傅立葉轉換的 $\cos$、$\sin$ 值通常是無理數）；
- 講義 p. 380 (1)：**No multiplications**（只要加減）。

[▶ 04:50](https://youtu.be/9XYKE1earR0?t=290) 它跟傅立葉轉換一樣能分析高頻和低頻，計算量又少很多，所以當初很多人用它取代傅立葉轉換做頻譜分析。

【講義補充】p. 381 的比較表：

| 轉換 | 執行時間 | NRMSE $< 10^{-5}$ 所需項數 |
|---|---|---|
| DFT | 9.5 sec | 43 |
| Haar Transform | 0.3 sec | 128 |

即講義 p. 380 (5)：**Very fast, but not accurate**。

[▶ 05:22](https://youtu.be/9XYKE1earR0?t=322) 但隨著電腦發明，尤其 70 年代 VLSI 技術大幅進步，傅立葉轉換的計算不再是問題。【口頭】同學寫時頻分析作業，程式執行時間通常不到一秒。[▶ 06:25](https://youtu.be/9XYKE1earR0?t=385) Haar 也許 $10^{-5}$ 秒算完、傅立葉 $10^{-4}$ 秒，但感覺都是一瞬間。所以 Haar「計算簡單」的優勢**不再那麼明顯**。

### 2.2 真正的優點：不同位置、不同尺度的高頻成分

[▶ 06:55](https://youtu.be/9XYKE1earR0?t=415) 但 Haar 至今**沒有被淘汰**，因為它還有另一個優點（p. 380 (4)：可以分析訊號的 **localized feature**）：

> **它能分析訊號在不同位置、不同範圍（尺度，scale）的高頻成分。**

[▶ 07:26](https://youtu.be/9XYKE1earR0?t=446) 觀察 8 點 Haar：除了第 1 個 row 全是 $1$，其他 row 都是一半 $1$、一半 $-1$，形態一樣，但**寬度（非零的範圍）不一樣、非零的位置不一樣**：

| row | 非零寬度 | 位置 |
|---|---|---|
| 2 | $8$ | 全部 |
| 3、4 | $4$ | 前半、後半 |
| 5、6、7、8 | $2$ | 依序往右 |

[▶ 08:58](https://youtu.be/9XYKE1earR0?t=538) 任何線性轉換都是矩陣運算。8 點輸入 $x_1, \ldots, x_8$，輸出 $y_1, \ldots, y_8$（p. 375）：

$$y_1 = x_1 + x_2 + \cdots + x_8 \quad \text{（低頻）}$$

$$y_2 = \left(x_1 + x_2 + x_3 + x_4\right) - \left(x_5 + x_6 + x_7 + x_8\right)$$

$$y_3 = x_1 + x_2 - x_3 - x_4, \qquad y_4 = x_5 + x_6 - x_7 - x_8$$

$$y_5 = x_1 - x_2, \quad y_6 = x_3 - x_4, \quad y_7 = x_5 - x_6, \quad y_8 = x_7 - x_8$$

**不同位置** [▶ 09:28](https://youtu.be/9XYKE1earR0?t=568)：$y_5$～$y_8$ 都是兩點相減，但

- $y_5$ 是第 1、2 點的高頻成分；
- $y_6$ 是第 3、4 點的高頻成分；
- $y_7$ 是第 5、6 點的高頻成分；
- $y_8$ 是第 7、8 點的高頻成分。

**不同範圍** [▶ 12:23](https://youtu.be/9XYKE1earR0?t=743)：

- $y_2$ 的高頻成分由 $8$ 個點決定；
- $y_3$、$y_4$ 由 $4$ 個點決定；
- $y_5$～$y_8$ 由 $2$ 個點決定。

**越上面的 row 看的範圍越廣，越下面的 row 看的範圍越窄。**

【講義補充】p. 380 的數值例子：

$$\mathbf{H}\begin{bmatrix}1.2\\1.2\\1.8\\0.8\\2\\2\\1.9\\2.1\end{bmatrix} = \begin{bmatrix}13\\-3\\-0.2\\0\\0\\1\\0\\-0.2\end{bmatrix}$$

逐項驗證：$y_1 = 13$（總和）；$y_2 = 5 - 8 = -3$；$y_3 = 2.4 - 2.6 = -0.2$；$y_4 = 4 - 4 = 0$；$y_5 = 1.2 - 1.2 = 0$；$y_6 = 1.8 - 0.8 = 1$；$y_7 = 2 - 2 = 0$；$y_8 = 1.9 - 2.1 = -0.2$。可看出 $y_6 = 1$ 標出了「第 3、4 點之間有明顯變化」這個局部特徵。

### 2.3 應用：影像辨識與人臉偵測

[▶ 12:53](https://youtu.be/9XYKE1earR0?t=773) 【口頭】Haar 至今仍在影像辨識中扮演重要角色，例如人臉偵測的 **AdaBoost** 演算法，基本上就是用 Haar 來擷取特徵。

**為什麼高頻成分對辨識重要？** [▶ 13:23](https://youtu.be/9XYKE1earR0?t=803)

- 人眼辨識物體，最主要的依據是**輪廓、邊緣**。素描或漫畫沒有上色，我們仍知道畫的是什麼，就是靠邊緣。
- [▶ 13:53](https://youtu.be/9XYKE1earR0?t=833) 訊號的**能量**集中在低頻，但**辨識的依據**主要是高頻。

**為什麼需要不同位置？** [▶ 14:23](https://youtu.be/9XYKE1earR0?t=863) 畫素描時，紙上每一筆代表對象在某個**局部區域**的邊緣，而不是整體的邊緣。所以不同位置的高頻都重要。

**為什麼需要不同尺度？** [▶ 14:56](https://youtu.be/9XYKE1earR0?t=896)

- 看得太細（只看兩點），每根頭髮、臉上每顆雀斑都是明顯的邊緣，會**見樹不見林**；
- [▶ 15:28](https://youtu.be/9XYKE1earR0?t=928) 從宏觀看，真正重要的邊緣是**整張臉的輪廓、髮型、五官位置**；頭髮、雀斑是細節。
- [▶ 15:59](https://youtu.be/9XYKE1earR0?t=959) $y_2$、$y_3$、$y_4$ 擷取大範圍的紋理與分布；後面幾個 row 擷取小範圍的細微高頻（邊緣）。

[▶ 16:30](https://youtu.be/9XYKE1earR0?t=990) 結論：Haar「運算快」已不是決定性優勢，但它提供了一個**非常有效地擷取不同尺度、不同位置高頻成分**的工具。

【口頭】[▶ 17:00](https://youtu.be/9XYKE1earR0?t=1020) 手機拍照時很快框出人臉，就是擷取了類似眼睛、嘴巴的特徵再快速判斷。[▶ 17:35](https://youtu.be/9XYKE1earR0?t=1055) 近年很多方法以深度學習為主，但老師說目前在一般產品中最常用的，仍是用 Haar 擷取特徵再做人臉辨識。

---

## 3. 從 Haar 到小波：±1 太粗糙

[▶ 18:08](https://youtu.be/9XYKE1earR0?t=1088) Haar 的值只有 $1$ 和 $-1$，還是**太粗糙**。

[▶ 18:40](https://youtu.be/9XYKE1earR0?t=1120) 訊號只有兩點時，$\left[1, -1\right]$ 可以完美詮釋高頻成分。但 4 點、8 點、16 點、32 點時，「一半 $1$、一半 $-1$」還能完美詮釋高頻嗎？

[▶ 19:21](https://youtu.be/9XYKE1earR0?t=1161) 高頻成分應該是**變化非常快、最好無時無刻都在變化**的訊號。但 8 點的 $\left[1, 1, 1, 1, -1, -1, -1, -1\right]$：

- 只有在第 4 點和第 5 點之間有變化；
- 第 1、2 點之間，2、3 之間，3、4 之間，5、6 之間……都**沒有變化**。

> ⚠️ 逐字稿缺字：[▶ 19:51](https://youtu.be/9XYKE1earR0?t=1191) 原字幕「只有在第五個點到第六個點中間才會有變化」，但後面又說「五和六中間……都沒有變化」；依矩陣第 2 個 row 應為**第 4 點與第 5 點之間**。

[▶ 20:21](https://youtu.be/9XYKE1earR0?t=1221) 所以有人想：除了一半 $1$、一半 $-1$，有沒有**更好的方式來代表訊號的高頻成分**？小波轉換就是根據這個想法，在 1980 年代提出的。

> **小波轉換可以看成 Haar 轉換的一般化（複雜化）**：每個 basis 都更有效地代表訊號的高頻成分。

---

## 4. 小波轉換的發展史

[▶ 21:22](https://youtu.be/9XYKE1earR0?t=1282)（講義 p. 382）

| 年份 | 事件 |
|---|---|
| 1910 | Haar families |
| 1981 | **Morlet** 提出 wavelet 概念——只要 basis 滿足某些條件，也能有效分析高頻成分 |
| 1984 | Morlet & Grossman，"wavelet" 一詞 |
| 1985 | Meyer，orthogonal wavelet |
| 1987 | 法國國際研討會 |
| 1988 | Mallat & Meyer，multiresolution |
| 1988 | Daubechies，compact support orthogonal wavelet |
| 1989 | Mallat，fast wavelet transform |
| 1990s | 離散小波轉換 |
| 1999 | Directional wavelet transform |
| 2000 | JPEG 2000 |

【口頭】[▶ 21:54](https://youtu.be/9XYKE1earR0?t=1314) 以 1981 年起算，小波轉換到錄影當時只有 37 歲，「比老師還年輕」。

- 最早的小波轉換是**連續的**。和其他訊號處理理論一樣，先有連續、後來才簡化成離散。
- [▶ 22:25](https://youtu.be/9XYKE1earR0?t=1345) 1980 年代小波理論快速發展，主要歸功於四位學者：**Morlet、Mallat、Meyer**（三個 M 開頭）以及 **Daubechies**。老師說 Daubechies 是小波理論的奠基者之一，現在還在世。
- [▶ 23:35](https://youtu.be/9XYKE1earR0?t=1415) **離散小波轉換到 1990 年代才出現**。現在大部分訊號都是數位的，要真正用在訊號處理上，必須把數學工具從連續變成離散。
- [▶ 24:05](https://youtu.be/9XYKE1earR0?t=1445) 1990 年代晚期，小波被廣泛應用：
  - **壓縮**：JPEG 2000（老師口述其壓縮率比一般電腦常見的 JPEG 高約 5 倍）；
  - 影像辨識、高低頻分析、邊緣偵測、去除雜訊等。

[▶ 25:09](https://youtu.be/9XYKE1earR0?t=1509) 相比其他訊號處理理論，小波主要是上個世紀最後 20 年才發展出來的新工具。

---

## 5. 三種形態的小波轉換

[▶ 25:09](https://youtu.be/9XYKE1earR0?t=1509)（講義 p. 383）

| | Input | Output | 名稱 |
|---|---|---|---|
| Type 1 | Continuous | Continuous | Continuous Wavelet Transform |
| Type 2 | Continuous | Discrete | 有時被稱為 discrete wavelet transform，但其實是 **continuous wavelet transform with discrete coefficients** |
| Type 3 | Discrete | Discrete | Discrete Wavelet Transform |

- [▶ 25:41](https://youtu.be/9XYKE1earR0?t=1541) **Type 1**：輸入、輸出都連續。學術價值、理論上比較完美，但實際處理的都是離散訊號。最早發展的是這一型，後來才衍生出 Type 2 和 Type 3。
- [▶ 26:13](https://youtu.be/9XYKE1earR0?t=1573) **Type 2**：很多文獻也叫它「離散小波轉換」，但老師的講義為了和 Type 3 區別，稱它為「**連續小波轉換，但係數是離散的**」。
- [▶ 26:44](https://youtu.be/9XYKE1earR0?t=1604) **Type 3**：目前訊號處理、影像處理上**真正最常用**的。

**為什麼沒有第四種（輸入離散、輸出連續）？** [▶ 26:44](https://youtu.be/9XYKE1earR0?t=1604) 看起來像「三缺一」，但其實沒有這種小波，就算有，應用價值也有限。做數學轉換的目的是方便處理；原本離散、好處理的東西，硬要變成連續的，就失去了意義。

**對照傅立葉轉換的四種形態** [▶ 27:47](https://youtu.be/9XYKE1earR0?t=1667)（《信號與系統》學過）：

| Input | Output | 傅立葉轉換 |
|---|---|---|
| 連續 | 連續 | Continuous-time Fourier transform |
| 連續（週期） | 離散 | Fourier series |
| 離散 | 連續（週期） | Discrete-time Fourier transform（DTFT；實際分析時仍會對輸出取樣） |
| 離散 | 離散 | DFT |

[▶ 29:27](https://youtu.be/9XYKE1earR0?t=1767) 小波沒有「輸入離散、輸出連續」那一型，其他三型都有對應的定義。

---

## 6. 連續小波轉換的定義

### 6.1 定義與符號 ψ

[▶ 29:59](https://youtu.be/9XYKE1earR0?t=1799) 最早提出的形態——**連續小波轉換（Continuous Wavelet Transform, WT）**（p. 384）：

$$X_w\left(a, b\right) = \frac{1}{\sqrt{b}}\int_{-\infty}^{\infty} x\left(t\right)\,\psi\left(\frac{t - a}{b}\right) dt$$

- $x\left(t\right)$：輸入；
- $\psi\left(t\right)$：**mother wavelet**（母小波）；
- $a$：**location**，任意實數 $a \in \left(-\infty, \infty\right)$；
- $b$：**scaling**，任意正實數 $b \in \left(0, \infty\right)$。

[▶ 33:16](https://youtu.be/9XYKE1earR0?t=1996) 也就是把輸入 $x\left(t\right)$ 和 $\psi\left(\frac{t-a}{b}\right)$ 做**內積**。

【課堂討論】[▶ 30:29](https://youtu.be/9XYKE1earR0?t=1829) 講義和文獻統一用一個像叉子的希臘字母 $\psi$ 代表 mother wavelet。老師問這個字母怎麼念？同學答「psi」。老師說念「sai」，跟江南大叔（PSY）同音；以後說「$\psi$ function」不要以為是三角函數的 $\cos$、$\sin$（`TFW_Write7.pdf` p. 384 紅字：$\psi$ psi /sai/）。

### 6.2 a 與 b 的意義

[▶ 32:15](https://youtu.be/9XYKE1earR0?t=1935) 連續小波轉換和 STFT 一樣有兩個參數，但 STFT 的兩個參數是時間 $t$ 和頻率 $f$，小波的 $a$、$b$ 有點不一樣：

- **$a$ 控制 mother wavelet 的中心位置** [▶ 32:46](https://youtu.be/9XYKE1earR0?t=1966)。$a$ 不同，中心位置就不同。所以 $a$ 和時間（影像中就是空間）的角色類似。
- **$b$ 代表 scale（寬度）**。因為 $b$ 放在分母：$\frac{t}{b} = 1$ 的位置在 $t = b$，相當於原本 $t = 1$ 的地方被拉到 $t = b$。所以 **$b$ 越大，mother wavelet 越寬**；$b$ 越小，越窄。

【課堂討論】[▶ 34:18](https://youtu.be/9XYKE1earR0?t=2058) 老師問：scaling $b$ 越大還是越小，越接近高頻成分？同學答：**越小**。

[▶ 34:48](https://youtu.be/9XYKE1earR0?t=2088) 理由：$b$ 越小，函數越窄、變化越快；**變化越快的東西高頻成分越多**。所以

$$b \downarrow \;\Rightarrow\; f \uparrow, \qquad b \uparrow \;\Rightarrow\; f \downarrow$$

（`TFW_Write7.pdf` p. 384 紅字）。scaling 和頻率不是同一個觀念，但有關係——$b$ 大致和頻率的**倒數**有關。

【口頭】[▶ 35:48](https://youtu.be/9XYKE1earR0?t=2148) 老師記下答對同學的學號加分。

**與 Gabor 轉換的比較**（p. 384）：

$$G_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j2\pi f\tau} x\left(\tau\right) d\tau$$

Gabor 是 **location + modulation**（平移＋乘上 $e^{-j2\pi f\tau}$ 調變）；它的 kernel 振幅是 $e^{-\pi\left(\tau - t\right)^2}$，寬度固定。小波則是 **location + scaling**。

---

## 7. 小波轉換 vs. Gabor 轉換：窗寬隨頻率改變

[▶ 36:20](https://youtu.be/9XYKE1earR0?t=2180) 小波的書常出現 p. 385 這張示意圖：一般時頻分析一軸是 $t$、一軸是 $f$；小波則是 $a$ 軸（與 $t$ 密切相關）和 $b$ 軸（與頻率的倒數有關）。

**解析度的差異** [▶ 36:52](https://youtu.be/9XYKE1earR0?t=2212)：

- **STFT／Gabor**：不管頻率多少，解析度都一樣。[▶ 37:53](https://youtu.be/9XYKE1earR0?t=2273) Gabor 的高斯窗寬度**不隨頻率改變**（不論低頻高頻，有效寬度都是第 08 集算過的 $\left|t\right| \leq 1.9143$）。
- **小波**：[▶ 37:22](https://youtu.be/9XYKE1earR0?t=2242) $b$ 變大時，不只頻率變低，mother wavelet 的**寬度也變寬**。
  - 低頻（$b$ 大）→ window 寬；
  - 高頻（$b$ 小）→ window 窄。

講義 p. 386：**小波轉換的解析度沿 $a$ 軸（location）不變，但沿 $b$ 軸（scaling）改變。**

[▶ 40:37](https://youtu.be/9XYKE1earR0?t=2437) 這合理嗎？很合理：

- 頻率低 → 訊號變化緩慢 → 用寬的 window 很合理；
- 頻率高 → 訊號變化快 → 用窄的 window，著重時間解析度。

【課堂討論】[▶ 41:09](https://youtu.be/9XYKE1earR0?t=2469) 老師問：這跟之前介紹過的哪個時頻分析很像？同學答：**S 轉換**。老師說沒錯。

- [▶ 42:09](https://youtu.be/9XYKE1earR0?t=2529) S 轉換的 window 也隨頻率調整：低頻寬、高頻窄（第 19 集）。
- 【口頭】S 轉換是 1996 年才提出的，所以應該是時頻分析的學者看到小波轉換後，想到原本的時頻分析也能做類似修改。

[▶ 42:39](https://youtu.be/9XYKE1earR0?t=2559) 小波等於在不同頻率採用不同解析度：

| 頻段 | 時間解析度 | 頻率解析度 |
|---|---|---|
| 低頻 | 較差 | 較好 |
| 高頻 | 較好（window 窄） | 較差 |

[▶ 43:11](https://youtu.be/9XYKE1earR0?t=2591) 這比較符合人耳對聲音的感知；對大部分訊號而言，低頻講求頻率解析度、高頻講求時間解析度。

**p. 386 的例子** [▶ 43:11](https://youtu.be/9XYKE1earR0?t=2591)：

$$x\left(t\right) = \delta\left(t - t_1\right) + \delta\left(t - t_2\right) + e^{j2\pi f_1 t} + e^{j2\pi f_2 t}$$

- 兩個 $\delta$ 函數在 $t_1$、$t_2$ 有值；
- 兩個 exponential 函數是 $\delta$ 的傅立葉轉換的對偶，在頻域只在 $f_1$、$f_2$ 有值。

[▶ 44:11](https://youtu.be/9XYKE1earR0?t=2651) 結果：

- **STFT**：不論時間、頻率，寬度都一樣——$f_1$、$f_2$ 兩條水平帶寬度相同，$t_1$、$t_2$ 兩條垂直帶寬度也相同。
- **WT**：[▶ 44:42](https://youtu.be/9XYKE1earR0?t=2682)
  - 低頻那條水平帶較窄（頻率解析度好）、高頻那條較寬；
  - [▶ 45:43](https://youtu.be/9XYKE1earR0?t=2743) 原本等寬的兩條垂直帶（$\delta$），在低頻處變寬、高頻處變窄（高頻時間解析度好）。
  - 注意 **$b$ 軸的方向與 $f$ 軸相反**（$b$ 大＝低頻）。

> ⚠️ 逐字稿缺字：[▶ 45:13](https://youtu.be/9XYKE1earR0?t=2713) 這段原字幕很亂（「這個 B1 是比較辣情的…B 軸的反向相反」），兩條水平帶的寬窄依講義 p. 386 圖與前後文整理。

---

## 8. Mother wavelet 的選擇（開頭）

[▶ 46:14](https://youtu.be/9XYKE1earR0?t=2774) 定義中引入了 $\psi$ 函數（mother wavelet）。文獻上 $\psi$ 有**無限多種選擇**，唯一共通的要求是：**$\psi$ 要盡量是高頻的**。

[▶ 46:45](https://youtu.be/9XYKE1earR0?t=2805) 理由：連續小波轉換是 Haar 的改良版。Haar 是「一邊 $1$、一邊 $-1$」，1980 年代學者覺得這不是理想的高頻成分，所以想找別的選擇——[▶ 47:15](https://youtu.be/9XYKE1earR0?t=2835) 跟「一邊 $1$、一邊 $-1$」很像、都偏高頻，但**更能代表訊號的高頻成分**。

[▶ 47:45](https://youtu.be/9XYKE1earR0?t=2865) 最簡單的選擇就是 **Haar basis**（p. 387）。除了 Haar 之外還有其他選擇——休息後繼續。

---

## 9. 一頁速查表

### Haar 轉換

| 項目 | 內容 |
|---|---|
| 規則 | $\mathbf{H}_{2N} = \left[\mathbf{H}_N\otimes\left[1,1\right];\ \mathbf{I}_N\otimes\left[1,-1\right]\right]$；從 $N$ 點到 $4N$ 點，前 $N$ 個 row 每個元素重複 $4$ 次 |
| 特點 | 無乘法、無複數、無無理數；輸入輸出點數相同；頻率只分低頻（全 $1$）和高頻（半 $1$ 半 $-1$）；很快但不準 |
| 真正優點 | 擷取**不同位置、不同尺度**的高頻成分（localized feature） |
| 8 點例 | $y_5 = x_1 - x_2$（位置 1–2），$y_3 = x_1 + x_2 - x_3 - x_4$（範圍 4 點），$y_2$（範圍 8 點） |
| 應用 | 影像辨識、AdaBoost 人臉偵測（邊緣＝辨識依據；大尺度＝輪廓，小尺度＝細節） |
| 缺點 | $\pm 1$ 太粗糙：8 點的 $\left[1,1,1,1,-1,-1,-1,-1\right]$ 只在第 4、5 點間變化 → 一般化成小波 |

### 小波的三種形態

| Input → Output | 名稱 |
|---|---|
| 連續 → 連續 | Continuous WT |
| 連續 → 離散 | Continuous WT with discrete coefficients |
| 離散 → 離散 | Discrete WT（最常用） |
| 離散 → 連續 | 不存在（無意義） |

### 連續小波轉換

$$X_w\left(a, b\right) = \frac{1}{\sqrt{b}}\int_{-\infty}^{\infty} x\left(t\right)\,\psi\left(\frac{t - a}{b}\right) dt, \quad a \in \mathbb{R},\ b > 0$$

| 參數 | 意義 | 對應 |
|---|---|---|
| $a$ | location（中心位置） | 時間 $t$ |
| $b$ | scaling（寬度；$b$ 在分母，$b$ 大 → 寬） | 與頻率成反向：$b\downarrow \Rightarrow f\uparrow$ |

| | Gabor / STFT | 小波 |
|---|---|---|
| 構成 | location + modulation | location + scaling |
| 窗寬 | 固定 | 低頻寬、高頻窄 |
| 解析度 | 處處相同 | 沿 $a$ 不變，沿 $b$ 改變；低頻頻率解析度好，高頻時間解析度好 |
| 類似 | — | S 轉換（1996） |

Mother wavelet：無限多種選擇，共通要求是偏高頻；最簡單是 Haar basis。

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Mother wavelet 的選擇 | 下一集：Mexican hat function 與 mother wavelet 的限制條件（compact support、實數、對稱、vanishing moments）（`TFW12.pdf` pp. 387–390） |
| 連續小波轉換 | 下一集：連續小波轉換的性質與實作 |
| 三種形態中的 Type 2、Type 3 | 第十三章 Continuous WT with Discrete Coefficients（`TFW13.pdf`）、第十四章 DWT（`TFW14.pdf`） |
| 小波 ↔ S 轉換 | 回顧第 19 集 |

---

## 附：本集一句話總結

> **Haar 轉換在電腦時代已不靠「計算快」取勝，而是因為它能擷取訊號在不同位置、不同尺度的高頻成分而被沿用至今；1980 年代學者把太粗糙的 $\pm 1$ 一般化成更能代表高頻的 mother wavelet $\psi$，得到連續小波轉換 $X_w\left(a,b\right) = \frac{1}{\sqrt b}\int x\left(t\right)\psi\left(\frac{t-a}{b}\right)dt$——$a$ 管位置、$b$ 管尺度，窗寬隨頻率改變（低頻寬、高頻窄），概念與 S 轉換相近。**

---

## ⚠️ 待確認清單

1. [▶ 24:05](https://youtu.be/9XYKE1earR0?t=1445) 老師口述 JPEG 2000 壓縮率比 JPEG「整整高 5 倍左右」，原字幕不清，倍數待回聽確認。
2. [▶ 24:37](https://youtu.be/9XYKE1earR0?t=1477) 老師提到上一屆有同學提出用小波做「蘇格轉換」之類的應用，原字幕無法辨識是什麼應用，本筆記略過。

---

*筆記依據丁建均教授「時頻分析與小波轉換」12/13-2 錄影逐字稿（whisper large-v3-turbo，48:33）與講義 `TFW12.pdf`、`TFW_Write7.pdf` 整理。*
