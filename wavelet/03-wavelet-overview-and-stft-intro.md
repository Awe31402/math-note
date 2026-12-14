---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 3
lecture: 9/20-3（第二週第三節）
date: 9/20
video: https://youtu.be/GQ0kyEMXcRw
notes: 講義 `TFW1.pdf`（I. Introduction）pp. 17, 31, 34, 37–43（筆跡檔 `TFW_Write1.pdf` pp. 31, 34, 37, 40, 43）；`TFW2.pdf`（II. Short-time Fourier Transform）pp. 62–64（筆跡檔 `TFW_Write1.pdf` p. 64）
---

# 第 3 集 · 9/20-3：離散小波轉換、影像壓縮應用與短時距傅立葉轉換導論 [▶ 影片](https://youtu.be/GQ0kyEMXcRw)

← 上一集：[02](02-tfa-families-and-wavelet-motivation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[04](04-stft-windows-and-properties.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 3 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（40:57，whisper large-v3-turbo）＋ 講義 `TFW1.pdf` pp. 17, 31, 34, 37–43、`TFW_Write1.pdf` pp. 31, 34, 37, 40, 43, 64、`TFW2.pdf` pp. 62–64
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「STFT（Short-Time Fourier Transform）」常聽成「修泰伏列純波／修胎的複裂症／秀泰伏列／修太弗里爾純鳳／邱奈弗列存縫／修大複業存放」，「Wigner distribution（維格納分布）」聽成「維格納分布／尾格納分布」，「Hilbert-Huang Transform（希爾伯特-黃轉換）」聽成「第二個換存縫」，「黃鍔院士」聽成「黃樂院士」，「小波轉換」聽成「小波轉化／小波爪化／小溝轉換／小貨轉換」，「mother wavelet」聽成「阿德維瑀特」，「convolution（卷積）」聽成「卡路群／卡普洛奇／Konbruch／抗露器／可讀訊／卡路循環」，「downsampling（降取樣）」聽成「單身皮／單生品／單三平／單身體」，「rectangular window / function（矩形窗／方波）」聽成「retent guard window／Rentangial Window／Latengia／分標方形／翻波／法國」，「triangular function（三角函數／三角波）」聽成「傳M2R翻群／三角坡」，「hyper-Laplacian（超拉普拉斯）」聽成「Hyper-Line滑旋高旋／hypernaquash」，「Gaussian（高斯）」聽成「高速／高四／高層」，「even symmetry（偶對稱）」聽成「EVEN對稱／基本對稱／一門對策」，「JPEG / JPEG 2000」聽成「在貝殼／真佩格／正配合／這PAC2000／J-Pay 2000」，「$1/50, 1/100, 1/64, 1/40, 1/80$」聽成「1.5／1.50／1.100／1.64／1.40／1.80」，「corner（角落）」聽成「空冷／偷了／Content」，「edge（邊緣）」聽成「A級／冰原／Edging」，「$x\left[n\right], x_L\left[n\right], x_H\left[n\right], x_{1,H1}, x_{1,H2}$」聽成「SN／SLN／SHN／S1H1／SYH1／SYH2」，「inverse（反轉換）」聽成「Universe／隱樂室」，「binomial（二項分布）」聽成「百多秒」，「window（窗函數）」聽成「Mindle／MINGO／Mind」。以下正文一律依講義還原為正確術語與記號，關鍵誤差另行標註。

> 本集為 9/20 第三節：前半段延續第一章「時頻分析五大家族」的總覽，從高維記憶體限制出發引出**離散小波轉換（DWT）**，一步步推導 2 點 Haar 小波與二維 DWT 四個子帶的影像物理意義，並展示其在 **JPEG 2000 影像壓縮、多尺度邊緣／角落偵測、特徵擷取與濾波**上的強大威力；後半段正式進入第二章**短時距傅立葉轉換（STFT）**，建立正／反轉換公式、反轉換除零陷阱、窗函數三大設計條件，以及矩形窗、三角窗與高斯窗之間透過卷積與中央極限定理串連的深層關係。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 時頻分析與小波轉換在高維訊號上的取捨](#1-時頻分析與小波轉換在高維訊號上的取捨)
- [2. 離散小波轉換（DWT）架構與 2 點 Haar 小波推導](#2-離散小波轉換dwt架構與-2-點-haar-小波推導)
  - [2.1 從連續小波到離散濾波器組（Filter Bank）](#21-從連續小波到離散濾波器組filter-bank)
  - [2.2 2 點 Haar 小波的濾波器設計與一步步推導](#22-2-點-haar-小波的濾波器設計與一步步推導)
  - [2.3 低頻平均值與高頻變化量的物理意義](#23-低頻平均值與高頻變化量的物理意義)
- [3. 二維離散小波轉換（2-D DWT）與影像四個子帶](#3-二維離散小波轉換2-d-dwt與影像四個子帶)
  - [3.1 2-D DWT 流程與輸出大小](#31-2-d-dwt-流程與輸出大小)
  - [3.2 四個子帶的影像物理意義（peppers.bmp 範例）](#32-四個子帶的影像物理意義peppersbmp-範例)
- [4. 小波轉換在影像處理的四大應用](#4-小波轉換在影像處理的四大應用)
  - [4.1 多層 2-D DWT 與高壓縮率影像壓縮（JPEG vs. JPEG 2000）](#41-多層-2-d-dwt-與高壓縮率影像壓縮jpeg-vs-jpeg-2000)
  - [4.2 邊緣與角落偵測、多尺度特徵擷取與濾波器設計](#42-邊緣與角落偵測多尺度特徵擷取與濾波器設計)
- [5. 全課程章節地圖總覽](#5-全課程章節地圖總覽)
- [6. 第二章導論：短時距傅立葉轉換（STFT）定義與反轉換](#6-第二章導論短時距傅立葉轉換stft定義與反轉換)
  - [6.1 STFT 兩種等價定義（頻率與角頻率版本）](#61-stft-兩種等價定義頻率與角頻率版本)
  - [6.2 STFT 反轉換推導與除零陷阱](#62-stft-反轉換推導與除零陷阱)
- [7. STFT 窗函數（Mask Function）三大條件與卷積關聯](#7-stft-窗函數mask-function三大條件與卷積關聯)
  - [7.1 窗函數須滿足的三大條件](#71-窗函數須滿足的三大條件)
  - [7.2 四種常見窗函數檢驗（矩形、高斯、三角、超拉普拉斯）](#72-四種常見窗函數檢驗矩形高斯三角超拉普拉斯)
  - [7.3 窗函數間的卷積關聯（中央極限定理）與工程取捨](#73-窗函數間的卷積關聯中央極限定理與工程取捨)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼與現行新版講義有固定偏移：舊版 p. 14 對應 `TFW1.pdf` p. 17（+3）、舊版 p. 28 對應 `TFW1.pdf` p. 31（+3）、舊版 pp. 36–37 對應 `TFW1.pdf` pp. 41–42（+5）、舊版 pp. 52–54 對應 `TFW2.pdf` pp. 62–64（+10）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 時頻分析（STFT / WDF）與小波轉換在高維訊號上的分工 | [▶ 00:00](https://youtu.be/GQ0kyEMXcRw?t=0) | `TFW1.pdf` pp. 31, 34, 37 |
| 離散小波轉換（DWT）架構與 2 點 Haar 小波推導 | [▶ 02:08](https://youtu.be/GQ0kyEMXcRw?t=128) | `TFW1.pdf` pp. 34, 37–38；`TFW_Write1.pdf` pp. 34, 37 |
| 二維離散小波轉換（2-D DWT）與四個子帶物理意義 | [▶ 10:10](https://youtu.be/GQ0kyEMXcRw?t=610) | `TFW1.pdf` pp. 40–41；`TFW_Write1.pdf` p. 40 |
| 多層 2-D DWT、JPEG 2000 壓縮與影像處理四大應用 | [▶ 16:33](https://youtu.be/GQ0kyEMXcRw?t=993) | `TFW1.pdf` pp. 42–43；`TFW_Write1.pdf` p. 43 |
| 全學期課程章節架構總覽 | [▶ 26:34](https://youtu.be/GQ0kyEMXcRw?t=1594) | `TFW1.pdf` p. 31 |
| Ch. II 短時距傅立葉轉換（STFT）定義、參考文獻與反轉換 | [▶ 27:40](https://youtu.be/GQ0kyEMXcRw?t=1660) | `TFW2.pdf` pp. 62–63 |
| STFT 窗函數三大條件、四種常見範例、卷積與中央極限定理 | [▶ 31:53](https://youtu.be/GQ0kyEMXcRw?t=1913) | `TFW1.pdf` p. 17；`TFW2.pdf` p. 64；`TFW_Write1.pdf` p. 64 |

---

## 1. 時頻分析與小波轉換在高維訊號上的取捨

[▶ 00:00](https://youtu.be/GQ0kyEMXcRw?t=0)

承接上一節介紹的「時頻分析五大家族」（`TFW1.pdf` p. 31），傳統時頻分析的核心方法主要由**短時距傅立葉轉換（Short-Time Fourier Transform, STFT）**與**維格納分布（Wigner Distribution Function, WDF）**及其衍生版本構成。它們共同的特徵是把訊號維度**加倍**：

- 一維（1-D）訊號 $x\left(t\right)$ $\longrightarrow$ 輸出二維（2-D）時頻分布 $X\left(t, f\right)$（參數為時間與頻率）。
- 若輸入本身已經是二維（2-D）**影像**或三維（3-D）**視訊（video）**，套用一般時頻分析會使輸出分別膨脹成 **4 維或 6 維**！這會造成極大的記憶體負擔，甚至直接 **out of memory** 根本算不出來。

因此，訊號處理實務上形成明確的分工（[▶ 01:03](https://youtu.be/GQ0kyEMXcRw?t=63)）：

| 訊號維度 | 主流工具 | 優點與取捨 |
|---|---|---|
| **1-D 訊號**（音訊、音樂、語音等） | **STFT**、**WDF** 及其衍生方法 | 頻率解析度精準；輸出為 2-D，記憶體可負擔。小波轉換雖也能分析 1-D 訊號，但頻率精準度不如 STFT。 |
| **2-D / 3-D 訊號**（影像、視訊） | **小波轉換（Wavelet Transform, WT）** | 為了大幅節省記憶體，只粗略將頻譜區分為**低頻與高頻**成分，總資料量幾乎不膨脹，在影像與視訊處理的實用性遠高於 STFT。 |

（老師亦提醒，文獻中偶爾可見用小波處理 1-D 音訊、或用時頻分析處理 2-D 影像的研究，但上述分工是工程與學術界最普遍的慣例。）

---

## 2. 離散小波轉換（DWT）架構與 2 點 Haar 小波推導

### 2.1 從連續小波到離散濾波器組（Filter Bank）

[▶ 02:08](https://youtu.be/GQ0kyEMXcRw?t=128)

對應講義 `TFW1.pdf` pp. 34, 37 與筆跡檔 `TFW_Write1.pdf` pp. 34, 37。**離散小波轉換（Discrete Wavelet Transform, DWT）**的理論雖由**連續小波轉換（Continuous Wavelet Transform, CWT）**延伸而來，但形式更簡潔、實用性更高：

1. 回顧 CWT 正轉換公式（`TFW1.pdf` p. 34）：
   $$
   X\left(a, b\right) = \frac{1}{\sqrt{b}} \int_{-\infty}^{\infty} x\left(t\right) \psi\!\left(\frac{t - a}{b}\right) dt
   $$
   其中 $\psi\left(t\right)$ 稱為**母小波（mother wavelet）**，通常是一個**高頻函數**（`TFW_Write1.pdf` p. 34 紅字註記：`high frequency function`）。
2. 觀察上式結構：積分中出現 $x\left(t\right)$ 乘上平移後的母小波 $\psi\!\left(\frac{t-a}{b}\right)$，非常類似離散卷積 $\sum_k x\left[k\right] h\left[n - k\right]$。經過離散化推導（詳細推導將於第十二至十四章講授），它就化簡為輸入離散訊號 $x\left[n\right]$ 與一個**高通濾波器（high-pass filter）$h\left[n\right]$** 做**卷積（convolution）**，再做**降取樣（downsampling）**。
3. **為什麼還必須補一條低通分支？**（[▶ 03:14](https://youtu.be/GQ0kyEMXcRw?t=194)）
   - 如果只留下高頻成分，就無法重建原本的訊號！
   - 為了能完整重建原訊號，除了與 $h\left[n\right]$ 做卷積外，必須另外搭配一個**與 $h\left[n\right]$ 互相正交（orthogonal）的低通濾波器（low-pass filter）$g\left[n\right]$**，同樣先做卷積、再做降取樣。

因此，一維 DWT 的兩分支濾波器組（filter bank）架構如下（`TFW1.pdf` p. 37）：

- **第一階段（卷積）**：
  $$
  x_L\left[n\right] = x\left[n\right] * g\left[n\right] = \sum_{k} x\left[n - k\right] g\left[k\right]
  $$
  $$
  x_H\left[n\right] = x\left[n\right] * h\left[n\right] = \sum_{k} x\left[n - k\right] h\left[k\right]
  $$
- **第二階段（2 倍降取樣 $\downarrow 2$）**：一般而言，降取樣算子 $\downarrow Q$ 將序列 $y\left[n\right]$ 映射為 $y\left[Qn\right]$；取 $Q = 2$（每 2 點取 1 點），得到低頻輸出 $x_{1,L}\left[n\right]$ 與高頻輸出 $x_{1,H}\left[n\right]$：
  $$
  x_{1,L}\left[n\right] = x_L\left[2n\right] = \sum_{k} x\left[2n - k\right] g\left[k\right] \qquad \left(x\left[n\right]\text{ 的低頻成分}\right)
  $$
  $$
  x_{1,H}\left[n\right] = x_H\left[2n\right] = \sum_{k} x\left[2n - k\right] h\left[k\right] \qquad \left(x\left[n\right]\text{ 的高頻成分}\right)
  $$

> 【講義補充】筆跡檔 `TFW_Write1.pdf` p. 37 註記了資料點數的守恆性質：設輸入 $x\left[n\right]$ 長度為 $N$、濾波器 $g\left[n\right], h\left[n\right]$ 長度為 $L$（$L \ll N$），卷積後 $x_L\left[n\right]$ 與 $x_H\left[n\right]$ 各有 $N + L - 1$ 點；經 $\downarrow 2$ 降取樣後各剩約 $\dfrac{N + L - 1}{2}$ 點，兩分支相加的總輸出點數約為 $N + L - 1 \approx N$，與原訊號點數幾乎相同，這正是 DWT 不會膨脹記憶體的根本原因。

### 2.2 2 點 Haar 小波的濾波器設計與一步步推導

[▶ 03:44](https://youtu.be/GQ0kyEMXcRw?t=224)

對應講義 `TFW1.pdf` p. 38。濾波器 $g\left[n\right]$ 與 $h\left[n\right]$ 其實有無限多種選擇，不同應用最適合的小波也不同。為了建立最清晰的直覺，先考慮一個極簡特例——**只有 2 個點**的 **2-point Haar wavelet**：

- **低通濾波器直覺**（[▶ 04:14](https://youtu.be/GQ0kyEMXcRw?t=254)）：對於僅有 2 點的訊號，最具代表性的「低頻訊號」就是兩點數值完全相同（平緩無變化）。
- **高通濾波器直覺**：最具代表性的「高頻訊號」就是兩點一正一負、正負號完全相反（劇烈跳變）。

因此將 $g\left[n\right]$ 與 $h\left[n\right]$ 定義在 $n = -1, 0$ 兩點上（`TFW1.pdf` p. 38）：

$$
g\left[n\right] = \begin{cases}
\dfrac{1}{2}, & n = -1,\ 0, \\
0, & \text{otherwise},
\end{cases}
\qquad
h\left[n\right] = \begin{cases}
\dfrac{1}{2}, & n = 0, \\
-\dfrac{1}{2}, & n = -1, \\
0, & \text{otherwise}.
\end{cases}
$$

接著一步步代入離散卷積與降取樣公式（[▶ 04:46](https://youtu.be/GQ0kyEMXcRw?t=286) 老師特別提醒務必熟記離散卷積公式 $\left(x * f_1\right)\left[n\right] = \sum_k x\left[n - k\right] f_1\left[k\right]$，注意當 $k = -1$ 時，索引 $n - k = n - \left(-1\right) = n + 1$）：

1. **低頻分支推導**（[▶ 06:23](https://youtu.be/GQ0kyEMXcRw?t=383)）：
   - 先做卷積：
     $$
     x_L\left[n\right] = \sum_{k} x\left[n - k\right] g\left[k\right] = x\left[n - 0\right] g\left[0\right] + x\left[n - \left(-1\right)\right] g\left[-1\right] = \frac{1}{2} x\left[n\right] + \frac{1}{2} x\left[n + 1\right]
     $$
   - 再做 $\downarrow 2$ 降取樣（以 $2n$ 取代 $n$）：
     $$
     x_{1,L}\left[n\right] = x_L\left[2n\right] = \frac{x\left[2n\right] + x\left[2n + 1\right]}{2} \qquad \text{（相鄰兩點平均）}
     $$
   > ⚠️ 逐字稿缺字：[▶ 06:55](https://youtu.be/GQ0kyEMXcRw?t=415) 原字幕將 $x_{1,L}\left[n\right]$ 誤聽成「`S2N再加上S2N-1`」（且漏掉除以 2），依前文 $n - \left(-1\right) = n + 1$、後文 [▶ 08:02](https://youtu.be/GQ0kyEMXcRw?t=482)「`S2n和S2n加1這兩個點之間平均`」及講義 `TFW1.pdf` p. 38，正確公式為 $\dfrac{x\left[2n\right] + x\left[2n + 1\right]}{2}$。

2. **高頻分支推導**（[▶ 07:31](https://youtu.be/GQ0kyEMXcRw?t=451)）：
   - 先做卷積：
     $$
     x_H\left[n\right] = \sum_{k} x\left[n - k\right] h\left[k\right] = x\left[n - 0\right] h\left[0\right] + x\left[n - \left(-1\right)\right] h\left[-1\right] = \frac{1}{2} x\left[n\right] - \frac{1}{2} x\left[n + 1\right]
     $$
   - 再做 $\downarrow 2$ 降取樣（以 $2n$ 取代 $n$）：
     $$
     x_{1,H}\left[n\right] = x_H\left[2n\right] = \frac{x\left[2n\right] - x\left[2n + 1\right]}{2} \qquad \text{（相鄰兩點之差除以 2）}
     $$

### 2.3 低頻平均值與高頻變化量的物理意義

[▶ 08:02](https://youtu.be/GQ0kyEMXcRw?t=482)

從 2 點 Haar 小波的結果可以一眼看穿 DWT 的物理意義：

- **$x_{1,L}\left[n\right]$（低頻成分）**：訊號在極小局部範圍（僅 2 點）內的**平均值**。
- **$x_{1,H}\left[n\right]$（高頻成分）**：訊號在極小局部範圍內的**變化量**（差分）。

當應用對象是**影像**時，原本的「時間軸」換成「空間座標」：小波轉換能精準指出影像在**不同空間位置**上的局部平均值（低頻）與局部變化量（高頻）。進一步結合自然界訊號的統計特性（[▶ 09:37](https://youtu.be/GQ0kyEMXcRw?t=577)）：

- 除少數特例外，真實世界絕大多數訊號的能量都集中在**低頻**，因此低頻輸出 $x_{1,L}$ 雖與原訊號不完全相等，卻與原訊號極為近似；
- **高頻輸出** $x_{1,H}$ 則主要出現在數值劇烈跳變處，也就是原本訊號或影像的**邊緣（edges）**或**雜訊（noise）**。

> 【講義補充】`TFW1.pdf` p. 39 補充指出 2 點 Haar 小波的係數結構對應於 2-point DFT 矩陣 $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$，並列出更多點數的常見 DWT 家族（discrete Daubechies wavelet、B-spline DWT、Symlet、Coiflet 等），本集課堂未展開。

---

## 3. 二維離散小波轉換（2-D DWT）與影像四個子帶

### 3.1 2-D DWT 流程與輸出大小

[▶ 10:10](https://youtu.be/GQ0kyEMXcRw?t=610)

對應講義 `TFW1.pdf` p. 40 與筆跡檔 `TFW_Write1.pdf` p. 40。對一張大小為 $M \times N$ 的二維影像 $x\left[m, n\right]$（講義約定：**$n$ 為橫軸／水平方向，$m$ 為縱軸／垂直方向**），一次 2-D DWT 採**可分離（separable）**的兩階段濾波與降取樣：

1. **先沿橫軸 $n$ 做 1-D DWT**：分別與 $g\left[n\right]$（低通）和 $h\left[n\right]$（高通）卷積並沿 $n$ 做 $\downarrow 2$，得到中間結果 $v_{1,L}\left[m, n\right]$ 與 $v_{1,H}\left[m, n\right]$（各約 $M \times \dfrac{N}{2}$）。
2. **再沿縱軸 $m$ 做 1-D DWT**：將 $v_{1,L}$ 與 $v_{1,H}$ 各自再通過 $g\left[m\right]$（低通）和 $h\left[m\right]$（高通）並沿 $m$ 做 $\downarrow 2$，最終產生 **4 個子帶（subbands）**。

因為從輸入到輸出總共經過兩次 $\downarrow 2$ 降取樣（橫軸一次、縱軸一次），每個子帶的尺寸都大約是原影像的 **$\dfrac{1}{4}$**（筆跡檔 `TFW_Write1.pdf` p. 40 寫出考慮濾波器長度 $L$ 的精確尺寸為 $\dfrac{M + L - 1}{2} \times \dfrac{N + L - 1}{2} \approx \dfrac{MN}{4}$，四個子帶合計總像素數仍約 $MN$，記憶體完全不膨脹）。

### 3.2 四個子帶的影像物理意義（peppers.bmp 範例）

[▶ 10:40](https://youtu.be/GQ0kyEMXcRw?t=640)

對照講義 `TFW1.pdf` p. 41（課堂報舊版 p. 36）對經典測試圖 `peppers.bmp` 做一次 2-D DWT 的結果（在 2×2 拼接圖中，左上為 $x_{1,L}$、右上為 $x_{1,H2}$、左下為 $x_{1,H1}$、右下為 $x_{1,H3}$）：

| 子帶 | 橫軸（$n$）濾波 | 縱軸（$m$）濾波 | 影像物理意義 |
|---|---|---|---|
| $x_{1,L}\left[m, n\right]$ | 低頻（$g\left[n\right]$） | 低頻（$g\left[m\right]$） | 原影像的 **$\dfrac{1}{4}$ 縮圖（thumbnail）** |
| $x_{1,H1}\left[m, n\right]$ | 低頻（$g\left[n\right]$） | 高頻（$h\left[m\right]$） | **水平方向邊緣（horizontal edges）** |
| $x_{1,H2}\left[m, n\right]$ | 高頻（$h\left[n\right]$） | 低頻（$g\left[m\right]$） | **垂直方向邊緣（vertical edges）** |
| $x_{1,H3}\left[m, n\right]$ | 高頻（$h\left[n\right]$） | 高頻（$h\left[m\right]$） | **角落（corners）**與**雜訊（noise）** |

各子帶的直覺推導與課堂問答如下：

1. **$x_{1,L}\left[m, n\right]$（低頻＋低頻）**（[▶ 10:40](https://youtu.be/GQ0kyEMXcRw?t=640)）：因為影像絕大部分能量都集中在低頻，橫、縱兩軸皆取低頻的結果幾乎保留了原圖所有視覺資訊，看起來就是原影像縮小成 $\dfrac{1}{4}$ 的縮圖。
2. **$x_{1,H1}\left[m, n\right]$ 與 $x_{1,H2}\left[m, n\right]$（一軸低頻、一軸高頻）**（[▶ 11:49](https://youtu.be/GQ0kyEMXcRw?t=709)）：
   - 【課堂討論】老師問：「影像在哪個部分會『沿著一個軸是低頻、沿著另一個軸是高頻』？」同學回答：**邊緣（edge）**！
   - 原因（[▶ 12:20](https://youtu.be/GQ0kyEMXcRw?t=740)）：沿著邊緣切線方向走時，灰階幾乎沒變化（低頻）；但**垂直穿過邊緣**時，灰階會劇烈跳變（高頻）。
   - **方向對應**（[▶ 13:25](https://youtu.be/GQ0kyEMXcRw?t=805)）：
     - 對**水平邊緣**而言，沿橫軸 $n$ 走變化小（低頻）、沿縱軸 $m$ 跨越邊緣變化劇烈（高頻）$\implies$ 出現在 **$x_{1,H1}\left[m, n\right]$**（$n$ 低頻、$m$ 高頻）。
     - 對**垂直邊緣**而言，沿橫軸 $n$ 跨越邊緣變化劇烈（高頻）、沿縱軸 $m$ 走變化小（低頻）$\implies$ 出現在 **$x_{1,H2}\left[m, n\right]$**（$n$ 高頻、$m$ 低頻）。
   > ⚠️ 逐字稿缺字：[▶ 11:49](https://youtu.be/GQ0kyEMXcRw?t=709) 原字幕記「像 `SYH1` 的話 它是沿著橫軸而言是低頻 那沿著橫軸而言是高頻」，第二個「橫軸」應為「縱軸」（後續 [▶ 13:25](https://youtu.be/GQ0kyEMXcRw?t=805) 與講義 `TFW1.pdf` p. 40 皆明確標示 $x_{1,H1}$ 為 $n$ 低頻、$m$ 高頻）。另外 [▶ 14:28](https://youtu.be/GQ0kyEMXcRw?t=868) 老師隨口稱 $x_{1,H2}$ 為「第二個 output」，係對應 p. 41 上排右方的視覺位置；按 p. 40 流程順序（及 [▶ 16:02](https://youtu.be/GQ0kyEMXcRw?t=962) 總結），$x_{1,H1}, x_{1,H2}$ 分別為第二、三個輸出。
3. **$x_{1,H3}\left[m, n\right]$（高頻＋高頻）**（[▶ 14:59](https://youtu.be/GQ0kyEMXcRw?t=899)）：
   - 【課堂討論】老師問：「影像哪個部分不論沿橫軸還是縱軸變化都非常劇烈？」同學回答：**角落（corner）**！老師補充：**角落或是雜訊（noise）**。因為在角點或孤立雜訊點上，無論往水平或垂直方向移動，像素值都會急劇變化。

---

## 4. 小波轉換在影像處理的四大應用

### 4.1 多層 2-D DWT 與高壓縮率影像壓縮（JPEG vs. JPEG 2000）

[▶ 16:33](https://youtu.be/GQ0kyEMXcRw?t=993)

對應講義 `TFW1.pdf` pp. 42–43（課堂報舊版 p. 37 對應新版 p. 42）與筆跡檔 `TFW_Write1.pdf` p. 43。

從一次 2-D DWT 的結果立刻可以想到第一個殺手級應用——**影像壓縮（image compression）**：
- 左上角的低頻縮圖（面積 $\dfrac{1}{4}$）已保留原圖絕大部分資訊；
- 其餘三個高頻子帶除了少數邊緣處有顯著數值外，絕大部分區域都是 $0$ 或近乎 $0$（在 `peppers.bmp` 結果圖上呈現大片黑色），壓縮時可直接忽略。

**多層遞迴分解（3 次 2-D DWT）**（[▶ 17:09](https://youtu.be/GQ0kyEMXcRw?t=1029)，`TFW1.pdf` p. 42）：
- 做完第一次 2-D DWT 後，對左上角的低頻縮圖再做第二次、第三次 2-D DWT。
- 【課堂討論】老師問：「做三次小波轉換後，左上角縮圖的大小是原本的幾分之幾？」同學答：**$\dfrac{1}{64}$**，因為每次面積縮為 $\dfrac{1}{4}$，三次後即：
  $$
  \left(\frac{1}{4}\right)^3 = \frac{1}{64}
  $$
- 觀察 `TFW1.pdf` p. 42：即使縮圖只剩原本的 $\dfrac{1}{64}$，人眼依然能辨認裡面的水果輪廓；因此只需儲存這個 $\dfrac{1}{64}$ 縮圖，再加上各層高頻子帶中少數不為 $0$ 的邊緣係數，總資料量僅比 $\dfrac{1}{64}$ 略多，大約只需原本的 **$\dfrac{1}{50}$**！

**JPEG 與 JPEG 2000 壓縮率比較**（[▶ 18:45](https://youtu.be/GQ0kyEMXcRw?t=1125)）：

| 壓縮標準 | 核心技術與年代 | 黑白影像（Gray）壓縮後大小 | 彩色影像（Color）壓縮後大小 | 來源備註 |
|---|---|---|---|---|
| **JPEG**（`.jpg`） | 約 1990 年制定（DCT） | 約 $\dfrac{1}{10}$（早年約 $\dfrac{1}{8}$） | 約 $\dfrac{1}{20}$（早年約 $\dfrac{1}{16}$） | 本集課堂口頭數據（【課堂討論】）；筆跡檔 `TFW_Write1.pdf` p. 43 新版註記為 $\dfrac{1}{15}$ 與 $\dfrac{1}{30}$ |
| **JPEG 2000** | **小波轉換（DWT）** | 約 **$\dfrac{1}{50}$（2%）**（早年約 $\dfrac{1}{40}$） | 約 **$\dfrac{1}{100}$（1%）**（早年約 $\dfrac{1}{80}$） | 本集課堂口頭與筆跡檔 `TFW_Write1.pdf` p. 43 一致；肉眼仍須仔細看才察覺差異 |

【口頭】關於壓縮率的兩個重要物理解釋：
1. **為何 JPEG 標準未變，近年壓縮率卻從 $\dfrac{1}{8} / \dfrac{1}{16}$ 提升到 $\dfrac{1}{10} / \dfrac{1}{20}$（新版筆跡更達 $\dfrac{1}{15} / \dfrac{1}{30}$）？**（[▶ 19:53](https://youtu.be/GQ0kyEMXcRw?t=1193)）
   - 並不是標準改版，純粹是因為現代相機與顯示器的**影像尺寸（解析度）越來越大**！影像越大，相鄰像素間的關聯性與資料冗餘（redundancy）越高（相當於做了時間／空間拉寬的 scaling，低頻成分比例提高），天然更利於壓縮。
2. **為何彩色影像的壓縮率比黑白影像高一倍（$\dfrac{1}{100}$ vs. $\dfrac{1}{50}$）？**（[▶ 22:00](https://youtu.be/GQ0kyEMXcRw?t=1320)）
   - 因為彩色影像多了 **R、G、B 三個通道（channels）彼此之間的關聯性**可進一步去除冗餘。

### 4.2 邊緣與角落偵測、多尺度特徵擷取與濾波器設計

[▶ 22:30](https://youtu.be/GQ0kyEMXcRw?t=1350)

除了影像壓縮外，小波轉換在影像處理中還有另外三大關鍵應用（`TFW1.pdf` p. 43）：

1. **邊緣與角落偵測（Edge Detection & Corner Detection）**：$x_{1,H1}, x_{1,H2}$ 直接給出水平與垂直邊緣，$x_{1,H3}$ 直接對應角落。
2. **影像辨識與機器學習特徵擷取（Pattern Recognition & Feature Extraction）**（[▶ 23:30](https://youtu.be/GQ0kyEMXcRw?t=1410)）：
   - 【課堂討論】老師問：「邊緣與角落在什麼應用裡扮演核心角色？」答案是**辨識（recognition）**。如同素描或漫畫只勾勒物體邊緣、內部完全不填色，我們仍能一眼辨認出畫面內容；因此邊緣是最關鍵的視覺特徵，機器學習也常利用小波轉換作為特徵擷取工具。
   - **多尺度邊緣（Multi-scale edge extraction）**（[▶ 25:01](https://youtu.be/GQ0kyEMXcRw?t=1501)）：連續做多次小波轉換能分離不同重要程度／尺度（scale）的邊緣：
     - **第 1、2 次 DWT** 的高頻成分：保留大量**細節、次要**的細小邊緣；
     - **越多次 DWT** 的高頻成分：細節已被層層平滑濾除，留下的都是**大尺度、最重要**的主輪廓邊緣。
3. **濾波器設計（Filter Design）**（[▶ 26:03](https://youtu.be/GQ0kyEMXcRw?t=1563)）：假設低頻為訊號、高頻為雜訊，即可直接透過小波子帶進行去雜訊與濾波設計。

> 【講義補充】`TFW1.pdf` p. 43 亦列出小波轉換的其他應用領域：music signal processing、economical data、temperature analysis、biomedical signal processing；`TFW1.pdf` pp. 44–61（附錄一、二：MATLAB / Python 聲音檔讀取與頻譜繪製）本集課堂未講。

---

## 5. 全課程章節地圖總覽

[▶ 26:34](https://youtu.be/GQ0kyEMXcRw?t=1594)

結束第一章導論前，老師對照「時頻分析大家族」架構圖（`TFW1.pdf` p. 31，課堂報舊版 p. 28），預告整學期的授課路線：

- **Ch. II–III**：**STFT** 與 **Gabor Transform**（註：Ch. IV 為快速實作 Implementation）
- **Ch. V**：**Wigner Distribution Function（WDF）**
- **Ch. VI–VII**：由 **STFT 與 WDF** 延伸出的其他時頻分布（Cohen's class、S transform、Gabor-Wigner 等）（註：Ch. VIII–X 為時頻幾何變換與濾波／系統應用）
- **Ch. XI**（第十一部分）：國產的**黃鍔（Norden E. Huang）院士**所提出的 **Hilbert-Huang Transform（HHT）**（唯一跳脫傅立葉轉換架構的方法）
- **Ch. XII–XV**：**小波轉換（Wavelet Transform）**完整理論、多解析度分析與應用。

> ⚠️ 逐字稿缺字：[▶ 26:34](https://youtu.be/GQ0kyEMXcRw?t=1594) 原字幕兩度將「STFT」誤聽成「小波轉化」（「第二部分、第三部分就是會講這個小波轉化」、「第六部分、第七部分就是會講這個有小波轉換跟維格納分布延伸出來的」），依講義章節目錄（`TFW2–3.pdf`、`TFW6–7.pdf`）與緊接著 [▶ 27:40](https://youtu.be/GQ0kyEMXcRw?t=1660) 正式開講 Ch. II STFT、以及老師明確表示「第十二到第十五部分才講小波轉換」，該兩處皆為 **STFT**。

---

## 6. 第二章導論：短時距傅立葉轉換（STFT）定義與反轉換

[▶ 27:40](https://youtu.be/GQ0kyEMXcRw?t=1660)

正式進入第二章 `TFW2.pdf` p. 62（課堂報舊版 p. 52）。

【口頭】每章開頭講義都會列出最關鍵的參考文獻——不是最早提出該理論的原創論文，就是講解最有系統的經典教材，供想深入研讀數學細節的同學參考（若不習慣閱讀大量數學論文，專心聽課亦能完整掌握）。本章參考資料（`TFW2.pdf` p. 62）：
- `[1]` S. Qian and D. Chen, Section 3-1 in *Joint Time-Frequency Analysis: Methods and Applications*, Prentice-Hall, 1996.
- `[2]` S. H. Nawab and T. F. Quatieri, "Short time Fourier transform," in *Advanced Topics in Signal Processing*, pp. 289–337, Prentice-Hall, 1987.

### 6.1 STFT 兩種等價定義（頻率與角頻率版本）

[▶ 28:42](https://youtu.be/GQ0kyEMXcRw?t=1722)

對應講義 `TFW2.pdf` p. 62（II-A Definition）。STFT 的核心概念非常直白：先將輸入訊號 $x\left(\tau\right)$ 乘上一個平移至中心 $t$ 的**窗函數（window function，亦稱 mask function）**$w\left(t - \tau\right)$，擷取 $t$ 附近的局部訊號，再對變數 $\tau$ 做傳統傅立葉轉換：

1. **訊號處理標準定義（以頻率 $f$ 表示，單位 Hz）**：
   $$
   X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau} \, d\tau
   $$
2. **替代定義（Alternative definition，偏物理文獻習慣以角頻率 $\omega = 2\pi f$ 表示）**：
   $$
   X\left(t, \omega\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j \omega \tau} \, d\tau
   $$

### 6.2 STFT 反轉換推導與除零陷阱

[▶ 29:49](https://youtu.be/GQ0kyEMXcRw?t=1789)

對應講義 `TFW2.pdf` p. 63。就像做完傳統傅立葉轉換後可以透過反傅立葉轉換（Inverse FT）還原原訊號，算完 STFT 後也能把原本的訊號 $x\left(t\right)$ 重建回來！

**推導步驟**：
1. 固定任意一個時間點 $t = t_1$，定義局部加窗訊號 $g_{t_1}\left(\tau\right) \triangleq w\left(t_1 - \tau\right) x\left(\tau\right)$。
2. 由 STFT 定義，$X\left(t_1, f\right)$ 正好就是 $g_{t_1}\left(\tau\right)$ 的一維傅立葉轉換：
   $$
   X\left(t_1, f\right) = \int_{-\infty}^{\infty} g_{t_1}\left(\tau\right) e^{-j 2\pi f \tau} \, d\tau
   $$
3. 對 $X\left(t_1, f\right)$ 關於 $f$ 做一維反傅立葉轉換，還原出 $g_{t_1}\left(t\right)$：
   $$
   \int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t} \, df = g_{t_1}\left(t\right) = w\left(t_1 - t\right) x\left(t\right)
   $$
4. 兩邊同除以窗函數值 $w\left(t_1 - t\right)$，即得 **STFT 反轉換公式（Inverse of the STFT）**：
   $$
   x\left(t\right) = w^{-1}\left(t_1 - t\right) \int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t} \, df, \qquad \text{where } w\left(t_1 - t\right) \neq 0
   $$
   （註：講義記號 $w^{-1}\left(t_1 - t\right)$ 表示數值的**倒數** $\dfrac{1}{w\left(t_1 - t\right)}$，並非反函數。）

若使用角頻率 $\omega$ 的替代定義，因反傅立葉轉換須乘上 $\dfrac{1}{2\pi}$，故反轉換為：

$$
x\left(t\right) = \frac{1}{2\pi} w^{-1}\left(t_1 - t\right) \int_{-\infty}^{\infty} X\left(t_1, \omega\right) e^{j \omega t} \, d\omega, \qquad \text{where } w\left(t_1 - t\right) \neq 0
$$

**實務注意事項——除零陷阱**（[▶ 30:49](https://youtu.be/GQ0kyEMXcRw?t=1849)）：
- 因為 STFT 的窗函數 $w$ 只在有限範圍內不為 $0$，在範圍外會**等於 $0$ 或非常接近 $0$**。
- 因此用反轉換公式還原 $x\left(t\right)$ 前，**務必檢查 $w\left(t_1 - t\right)$ 是否為 $0$ 或過於接近 $0$**（應選擇離 $t$ 足夠近的 $t_1$，例如取 $t_1 = t$ 使 $w\left(0\right)$ 達最大值），否則除以零或極小值會導致無法還原或嚴重放大數值誤差。

---

## 7. STFT 窗函數（Mask Function）三大條件與卷積關聯

### 7.1 窗函數須滿足的三大條件

[▶ 31:53](https://youtu.be/GQ0kyEMXcRw?t=1913)

對應講義 `TFW2.pdf` p. 64（課堂報舊版 p. 54）。STFT 的窗函數（mask function）$w\left(t\right)$ 有無限多種選擇，但一般須滿足以下三大條件：

1. **偶對稱（Even symmetry）**：
   $$
   w\left(t\right) = w\left(-t\right)
   $$
   以 $t = 0$ 為中心左右對稱（通常要求滿足此條件）。
2. **中心最大、向外單調遞減**：
   $$
   \max\left(w\left(t\right)\right) = w\left(0\right), \qquad \text{且若 } \left|t_2\right| > \left|t_1\right| \text{，則 } w\left(t_1\right) \ge w\left(t_2\right)
   $$
   窗函數在中心點 $t = 0$ 處權重最大，離中心越遠權重越小（非嚴格遞減即可）。
3. **遠處趨近於零（有限局部範圍）**：
   $$
   w\left(t\right) \approx 0 \quad \text{when } \left|t\right| \text{ is large}
   $$
   顧名思義，「短時距（short-time）」要求窗函數超過一定時間範圍後必須等於 $0$ 或趨近於 $0$。

### 7.2 四種常見窗函數檢驗（矩形、高斯、三角、超拉普拉斯）

[▶ 34:15](https://youtu.be/GQ0kyEMXcRw?t=2055)

逐一檢驗先前第一章（`TFW1.pdf` p. 17，課堂報舊版 p. 14）與本頁（`TFW2.pdf` p. 64；筆跡檔 `TFW_Write1.pdf` p. 64）的四個範例：

> ⚠️ 逐字稿缺字：[▶ 34:15](https://youtu.be/GQ0kyEMXcRw?t=2055) 原字幕記「之前在實實驗所列出來的這三個函式」，實際上舊版 p. 14（新版 `TFW1.pdf` p. 17）只列出**兩個**窗函數（矩形窗與高斯窗），緊接著課堂也只逐一檢驗這兩個，再於 p. 64 補充三角窗與超拉普拉斯函數。

| 窗函數 | 數學式 | 條件 (a) 偶對稱 | 條件 (b) 中心最大遞減 | 條件 (c) 遠處趨近 0 |
|---|---|---|---|---|
| **矩形窗（Rectangular window）**（`TFW1.pdf` p. 17） | $w\left(t\right) = \begin{cases} 1, & \left|t\right| \le B \\ 0, & \left|t\right| > B \end{cases}$ | ✓（以 $0$ 為中心對稱） | ✓（在 $\left[-B, B\right]$ 維持 $1$，外部降為 $0$，滿足 $\ge$） | ✓（$\left|t\right| > B$ 嚴格為 $0$） |
| **高斯窗（Gaussian function）**（`TFW1.pdf` p. 17） | $w\left(t\right) = \exp\!\left(-\pi \sigma t^2\right)$ | ✓（因 $t^2 = \left(-t\right)^2$） | ✓（鐘形曲線，離 $0$ 越遠嚴格遞減） | ✓（不嚴格為 $0$，但極快趨近於 $0$） |
| **三角窗（Triangular function）**（`TFW2.pdf` p. 64） | $w\left(t\right) = \Lambda\left(t\right) = \begin{cases} 1 - \left|t\right|, & \left|t\right| \le 1 \\ 0, & \left|t\right| > 1 \end{cases}$ | ✓（底邊 $\left[-1, 1\right]$ 左右對稱） | ✓（$\max\left[\Lambda\left(t\right)\right] = 1$ 在 $t = 0$，向外線性遞減） | ✓（$\left|t\right| \ge 1$ 嚴格為 $0$） |
| **超拉普拉斯函數（Hyper-Laplacian function）**（`TFW2.pdf` p. 64） | $w\left(t\right) = \exp\!\left(-a \left|t\right|^b\right)$（筆跡標註 $a > 0,\ b > 0$） | ✓（含絕對值 $\left|t\right|$） | ✓（$t = 0$ 達最大 $1$，隨 $\left|t\right|$ 增大遞減） | ✓（$\left|t\right| \to \infty$ 趨近於 $0$） |

特別注意：**高斯函數正是超拉普拉斯函數取 $b = 2$ 的特例**（`TFW_Write1.pdf` p. 64 紅字註記：`The Gaussian function is the special case of b = 2`）！

### 7.3 窗函數間的卷積關聯（中央極限定理）與工程取捨

[▶ 37:20](https://youtu.be/GQ0kyEMXcRw?t=2240)

這三種最常見的窗函數（矩形、三角、高斯）其實並非毫無關聯，而是彼此串連在同一個卷積鏈條上：

1. **三角波與方波的關係**（[▶ 37:20](https://youtu.be/GQ0kyEMXcRw?t=2240)）：
   - 【課堂討論】老師問：「三角波跟方波有什麼關係？」同學答：**三角波就是方波自己跟自己做一次卷積**！
   - 令單位寬度矩形函數 $\Pi\left(t\right) = 1$ for $\left|t\right| \le \frac{1}{2}$（其餘為 $0$），則：
     $$
     \Lambda\left(t\right) = \left(\Pi * \Pi\right)\left(t\right) = \int_{-\infty}^{\infty} \Pi\left(\tau\right) \Pi\left(t - \tau\right) d\tau
     $$
2. **高斯函數與方波的關係**（[▶ 38:00](https://youtu.be/GQ0kyEMXcRw?t=2280)）：
   - 【課堂討論】老師提示「機率學過的極限定理」，問高斯函數和方波有什麼關係？同學答：**中央極限定理（Central Limit Theorem, CLT）**——**無限多個方波不斷與自己做卷積**，結果就會趨近於高斯函數！
   - 機率意義連結（[▶ 39:07](https://youtu.be/GQ0kyEMXcRw?t=2347)）：獨立隨機變數相加時，總和的機率密度函數（PDF）等於各別 PDF 的卷積；由中央極限定理，大量獨立同分布（i.i.d.）隨機變數（例如 PDF 為方波的均勻分布，或老師口頭類比的二項分布 binomial distribution）不斷相加後，分布必收斂為**常態分布（normal distribution）**，而常態分布的 PDF 正是**高斯函數**。

**不同窗函數的工程取捨（預告下週內容）**（[▶ 37:00](https://youtu.be/GQ0kyEMXcRw?t=2220)、[▶ 39:54](https://youtu.be/GQ0kyEMXcRw?t=2394)）：
- **矩形窗（Rectangular window）**：最大優勢是**運算量最少、計算最快**（對應下週 Ch. II-B rec-STFT）。
- **高斯窗（Gaussian window）**：若要求時頻分析**效果最好，且對時域與頻域能公平對待**，高斯函數是所有窗函數中的最佳選擇（對應 Ch. III Gabor Transform）。

> ⚠️ 待確認：[▶ 40:28](https://youtu.be/GQ0kyEMXcRw?t=2428) 結尾最後一句原字幕記「那但是如果我們要求效果比較好的話 我們就是用這個 `Lentangia` 來看」，與前文 [▶ 37:00](https://youtu.be/GQ0kyEMXcRw?t=2220) 明確指出「要求效果最好、公平對待時頻兩域時應選高斯函數」以及 [▶ 39:54](https://youtu.be/GQ0kyEMXcRw?t=2394)「矩形窗優點是運算量少」明顯矛盾；推測為 whisper 重複前句幻覺（將「高斯函數 / Gaussian」誤聽成 `Lentangia`）或講者一時口誤，待回聽原音檔確認。

（[▶ 40:34](https://youtu.be/GQ0kyEMXcRw?t=2434) 老師宣布本週上課到此，下週繼續講授 STFT 與 Gabor Transform，本集結束。）

---

## 8. 一頁速查表

### 離散小波轉換（DWT）與 2-D 影像子帶

| 概念 | 公式／規則 | 關鍵一步／物理意義 |
|---|---|---|
| 1-D DWT（`TFW1.pdf` p. 37） | $x_{1,L}\left[n\right] = \sum_k x\left[2n - k\right] g\left[k\right]$，$x_{1,H}\left[n\right] = \sum_k x\left[2n - k\right] h\left[k\right]$ | 先與正交低通 $g\left[n\right]$／高通 $h\left[n\right]$ 卷積再 $\downarrow 2$；總點數 $N + L - 1 \approx N$ 不膨脹記憶體 |
| 2 點 Haar 小波（`TFW1.pdf` p. 38） | $g\left[0\right] = g\left[-1\right] = \frac{1}{2}$；$h\left[0\right] = \frac{1}{2}, h\left[-1\right] = -\frac{1}{2}$ | 卷積時 $k = -1 \implies n - \left(-1\right) = n + 1$，降取樣得兩點平均 $\frac{x\left[2n\right]+x\left[2n+1\right]}{2}$ 與兩點差 $\frac{x\left[2n\right]-x\left[2n+1\right]}{2}$ |
| 2-D DWT 四子帶（`TFW1.pdf` pp. 40–41） | $x_{1,L}$（$n$ 低 $m$ 低）、$x_{1,H1}$（$n$ 低 $m$ 高）、$x_{1,H2}$（$n$ 高 $m$ 低）、$x_{1,H3}$（$n$ 高 $m$ 高） | 分別對應 $\frac{1}{4}$ 縮圖、水平邊緣、垂直邊緣、角落／雜訊；$K$ 次分解後縮圖大小為 $\left(\frac{1}{4}\right)^K$ |
| 影像壓縮比較（`TFW1.pdf` p. 43） | JPEG：灰 $\frac{1}{10}$／彩 $\frac{1}{20}$（筆跡 $\frac{1}{15}$／$\frac{1}{30}$）；JPEG 2000：灰 $\frac{1}{50}$／彩 $\frac{1}{100}$ | 3 次 DWT 得 $\frac{1}{64}$ 縮圖＋少數非零邊緣係數 $\approx \frac{1}{50}$；RGB 通道關聯性使彩色再壓一倍 |

### 短時距傅立葉轉換（STFT）與窗函數

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| STFT 正轉換（`TFW2.pdf` p. 62） | $X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau} d\tau$（角頻率版以 $\omega$ 代 $2\pi f$） | 先以窗函數 $w\left(t - \tau\right)$ 截取 $t$ 附近訊號，再做傅立葉轉換 |
| STFT 反轉換（`TFW2.pdf` p. 63） | $x\left(t\right) = w^{-1}\left(t_1 - t\right) \int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t} df$（角頻率版再乘 $\frac{1}{2\pi}$） | 固定 $t_1$ 對 $f$ 反 FT 得 $w\left(t_1 - t\right) x\left(t\right)$ 再除以 $w\left(t_1 - t\right)$；須滿足 $w\left(t_1 - t\right) \neq 0$ 防除零 |
| 窗函數三大條件（`TFW2.pdf` p. 64） | (a) $w\left(t\right) = w\left(-t\right)$；(b) $\max w = w\left(0\right)$ 且 $\left|t_2\right| > \left|t_1\right| \implies w\left(t_1\right) \ge w\left(t_2\right)$；(c) $\left|t\right|$ 大時 $w\left(t\right) \approx 0$ | 偶對稱、中心權重最大向外遞減、有限局部範圍 |
| 窗函數家族與關聯（`TFW2.pdf` p. 64） | 矩形 $\Pi$ $\xrightarrow{* \Pi}$ 三角 $\Lambda$ $\xrightarrow{\text{無限次卷積 (CLT)}}$ 高斯 $e^{-\pi\sigma t^2}$；超拉普拉斯 $e^{-a\left|t\right|^b}$（$b=2$ 即高斯） | 矩形窗計算最快；高斯窗對時頻最公平、分析品質最佳 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| STFT 正／反轉換與矩形窗（運算最快） | 第 04 集起 Ch. II-B/C（`TFW2.pdf` pp. 65–78）詳解 rec-STFT 性質、時頻解析度取捨與實作 |
| 高斯窗（對時頻最公平、分析效果最佳） | Ch. III（`TFW3.pdf`）Gabor Transform 與不確定性原理（Uncertainty Principle）證明 |
| STFT、WDF、Cohen's Class、HHT 全景地圖 | Ch. V–XI（`TFW5–11.pdf`）逐一深入展開各大家族的數學性質與應用 |
| 1-D / 2-D DWT 濾波器組、Haar 小波與影像壓縮 | Ch. XII–XV（`TFW12–15.pdf`）完整推導 CWT、多解析度分析（MRA）、DWT 正交濾波器設計與 JPEG 2000 實作 |

---

## 附：本集一句話總結

> **小波轉換透過正交低／高通濾波與降取樣在不膨脹記憶體的前提下分解出影像的縮圖、方向邊緣與角落（成就 JPEG 2000 等高壓縮與多尺度分析），而短時距傅立葉轉換（STFT）則以滿足偶對稱、中心最大且局部化的窗函數切分一維訊號做局部頻譜分析，其中矩形窗重速度、高斯窗重品質，並由卷積與中央極限定理彼此相連。**

---

## ⚠️ 待確認清單

1. [▶ 40:28](https://youtu.be/GQ0kyEMXcRw?t=2428) 結尾「那但是如果我們要求效果比較好的話 我們就是用這個 `Lentangia` 來看」與前文 [▶ 37:00](https://youtu.be/GQ0kyEMXcRw?t=2220)（高斯函數分析效果最好）及 [▶ 39:54](https://youtu.be/GQ0kyEMXcRw?t=2394)（矩形窗優點為運算量少）矛盾，待回聽原音檔確認是 whisper 將「高斯函數／Gaussian」誤聽成 `Lentangia`，還是講者一時口誤。

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/20-3 錄影逐字稿（whisper large-v3-turbo，40:57）與講義 `TFW1.pdf`、`TFW_Write1.pdf`、`TFW2.pdf` 整理。*
