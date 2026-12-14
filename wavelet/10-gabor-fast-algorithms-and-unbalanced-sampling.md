---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 10
lecture: 10/11-1（第五週第一節）
date: 10/11
video: https://youtu.be/bhetkO9-t48
notes: 講義 `TFW4.pdf`（IV. Implementation）pp. 115, 117–126（回顧）, pp. 132–138（主體）；筆跡檔 `TFW_Write2.pdf` pp. 117, 132–138
---

# 第 10 集 · 10/11-1：不平衡取樣（Unbalanced Sampling）與非均勻時間間隔快速演算法 [▶ 影片](https://youtu.be/bhetkO9-t48)

← 上一集：[09](09-stft-fast-algorithms.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[11](11-wigner-distribution-definition-and-examples.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 10 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（41:01，whisper large-v3-turbo）＋ 講義 `TFW4.pdf` pp. 115, 117–126, 132–138、`TFW_Write2.pdf` pp. 117, 132–138
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析／時頻圖」常聽成「視頻分析／時評分析／詩評分析／持平圖」，「短時傅立葉轉換（STFT）」聽成「修太伏列純縫／show time 復列存縫／shortime 符列存缝」，「傅立葉轉換／DFT／FFT」聽成「伏列轉換／複裂轉換／負率轉換／負面轉換／DFD／FT-Base／FETBASE／SVT-based」，「Direct Implementation」聽成「Delete / Denet-in-Vimentation／DRAID 與 BATESH」，「Recursive Method」聽成「旅科洗五／鋁德西」，「Rectangular Window」聽成「Vetegra / Tentable / 冷添加溫度」，「Chirp-Z Transform / Convolution」聽成「CHOB-LITION／Choke-Function-Comp-Louch」，「Unbalanced Form」聽成「unvalent / Umbalance / unbellished form／Phone」，「Non-Uniform」聽成「蠻 uniform」，「$\Delta_t$／$\Delta_\tau$／$\Delta_f$」聽成「DataT／theta t／β高／data 桃／data 套」，「取樣（點）」聽成「取暗／渠量／局按」，「Aliasing Effect」聽成「A-Li-C-E-Fate／Alice、Bate」，「複雜度（Complexity）」聽成「預算複雜固／Compressor 體」，「內插（Interpolation）」聽成「インターフゼ類群」，「弦波」聽成「懸波／懸坡」，「倍頻（Harmonic）」聽成「背頻／對頻」，「MATLAB」聽成「MateLab／MANAP」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集為第四章（Implementation）的收尾：先快速總結上週四種 STFT 快速演算法的運算複雜度與優缺點，接著以一段 $1.6\text{ s}$、取樣率 $44{,}100\text{ Hz}$ 的鋼琴和弦音樂訊號為例，點出輸入取樣點數 $T$ 過於龐大所導致的記憶體與時間瓶頸（並解釋時頻圖上的基頻與倍頻現象）；為解決此瓶頸，本集核心推導**不平衡取樣（Unbalanced Sampling，$\Delta_t = S\Delta_\tau \ne \Delta_\tau$）**的 FFT 快速演算法，將複雜度再降 $S$ 倍至 $\mathcal{O}\!\left(\frac{T}{S} N\log N\right)$，最後再進一步推廣至**多階層非均勻取樣（Non-Uniform $\Delta_t$）**，只在頻率劇烈變化處細分、平穩段內插，讓十萬級取樣點訊號在極短時間內即可算出清晰時頻圖。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場提醒與四種 STFT 快速演算法回顧](#1-開場提醒與四種-stft-快速演算法回顧)
- [2. 實務瓶頸：為何時間點數 T 會極度龐大？（音樂訊號實例）](#2-實務瓶頸為何時間點數-t-會極度龐大音樂訊號實例)
  - [2.1 音訊取樣率與 T 的量級](#21-音訊取樣率與-t-的量級)
  - [2.2 1.6 秒三拍和弦音樂訊號的時頻圖與倍頻（Harmonics）](#22-16-秒三拍和弦音樂訊號的時頻圖與倍頻harmonics)
  - [2.3 直接令 Δt = Δτ 的記憶體與速度災難](#23-直接令-δt--δτ-的記憶體與速度災難)
- [3. 不平衡取樣（Unbalanced Sampling）的 STFT 快速演算法](#3-不平衡取樣unbalanced-sampling的-stft-快速演算法)
  - [3.1 核心想法：分離輸入間隔 Δτ 與輸出間隔 Δt](#31-核心想法分離輸入間隔-δτ-與輸出間隔-δt)
  - [3.2 離散化公式推導（與平衡版的兩處關鍵修正）](#32-離散化公式推導與平衡版的兩處關鍵修正)
  - [3.3 搭配 N-Point FFT 的推導與三個限制條件](#33-搭配-n-point-fft-的推導與三個限制條件)
  - [3.4 六步驟實作流程](#34-六步驟實作流程)
  - [3.5 運算複雜度、加速比與實測效能](#35-運算複雜度加速比與實測效能)
- [4. 非均勻輸出取樣間隔（Non-Uniform / Adaptive Δt）](#4-非均勻輸出取樣間隔non-uniform--adaptive-δt)
  - [4.1 進一步節省算力的直覺](#41-進一步節省算力的直覺)
  - [4.2 多階層自適應細分演算法](#42-多階層自適應細分演算法)
  - [4.3 三種取樣策略實測比較（70,902 → 161 → 41 / 29 點）](#43-三種取樣策略實測比較70902--161--41--29-點)
- [5. 結尾預告與作業提醒](#5-結尾預告與作業提醒)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼比現行新版 `TFW4.pdf` 少約 18–20 頁（課堂口頭報的 p. 97、101、113、116 分別對應新版 `TFW4.pdf` p. 115、120、133、136）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場行政提醒與四種 STFT 快速演算法回顧 | [▶ 00:00](https://youtu.be/bhetkO9-t48?t=0) | `TFW4.pdf` pp. 115, 117–126；`TFW_Write2.pdf` p. 117 |
| 音訊取樣點數 $T$ 的量級與三拍音樂訊號實例（基頻與倍頻） | [▶ 06:57](https://youtu.be/bhetkO9-t48?t=417) | `TFW4.pdf` p. 136；`TFW_Write2.pdf` p. 136 |
| Unbalanced Sampling（$\Delta_t = S\Delta_\tau$）離散化與 FFT 推導 | [▶ 18:54](https://youtu.be/bhetkO9-t48?t=1134) | `TFW4.pdf` pp. 132–134；`TFW_Write2.pdf` pp. 132–134 |
| 複雜度分析 $\mathcal{O}\!\left(\frac{T}{S}N\log N\right)$、實測加速與作業提醒 | [▶ 29:52](https://youtu.be/bhetkO9-t48?t=1792) | `TFW4.pdf` pp. 134, 137；`TFW_Write2.pdf` p. 117 |
| Non-Uniform $\Delta_t$ 多階層細分演算法與三種策略實測比較 | [▶ 35:26](https://youtu.be/bhetkO9-t48?t=2126) | `TFW4.pdf` pp. 135, 137–138；`TFW_Write2.pdf` pp. 135, 137–138 |
| 本章總結與下一章（Wigner Distribution Function）預告 | [▶ 40:41](https://youtu.be/bhetkO9-t48?t=2441) | `TFW4.pdf` p. 139（未講） |

---

## 1. 開場提醒與四種 STFT 快速演算法回顧

[▶ 00:00](https://youtu.be/bhetkO9-t48?t=0)

【口頭】課前老師鼓勵同學嘗試選作期末作業中的特定題型（目前已有人選了 4 個題目，希望另外 8 個題目也有人認領）。

> ⚠️ 待確認：[▶ 00:00](https://youtu.be/bhetkO9-t48?t=0) 逐字稿記為「用這個編輯圖特的方式來強調我們節目的作業」，推測原話為「用編輯 tutorial 的方式來繳交我們期末的作業」，因講義未載，確切詞彙待回聽原片確認。

[▶ 00:32](https://youtu.be/bhetkO9-t48?t=32) 進入正題前，老師先完整複習上週（第 09 集）介紹的四種短時傅立葉轉換（Short-Time Fourier Transform, STFT）實作方法（`TFW4.pdf` pp. 115, 117–126；`TFW_Write2.pdf` p. 117）。

- **為何需要快速演算法？** 與一維傅立葉轉換（Fourier transform, FT）相比，時頻分析能刻畫瞬時頻率（instantaneous frequency）隨時間的變化，對頻譜做出更精準的分析；但其輸出是**二維（2-dimensional）**的，早期硬體算力有限時運算極為耗時。接下來的第二次與第三次作業都會要求同學在 MATLAB 中實作 STFT / Gabor Transform 的快速演算法（[▶ 01:39](https://youtu.be/bhetkO9-t48?t=99)）。

假設時間軸有 $T$ 個取樣點、頻率軸有 $F$ 個取樣點，窗函數（window function）$w\left(t\right)$ 在 $\left|t\right| > B$ 時近似為 $0$，且半寬點數 $Q = B / \Delta_t$（單一時間點需加總 $p = n-Q$ 到 $n+Q$ 共 $2Q+1$ 點），四種方法比較如下：

| 方法 | 核心作法（`TFW4.pdf` 頁碼） | 運算複雜度 | 優缺點與排序 |
|---|---|---|---|
| **1. Direct Implementation** | 直接令 $t = n\Delta_t,\ f = m\Delta_f,\ \tau = p\Delta_t$ 帶入離散和（p. 115，舊版 p. 97），無額外技巧 | $TF\left(2Q+1\right) \approx 2TFQ = \mathcal{O}\left(TFQ\right)$ | 最直覺、最有彈性（對 $\Delta_f$ 無限制）；但為三參數相乘，**運算量最大（第 4 名）** |
| **2. FFT-Based Method** | 令 $\Delta_t\Delta_f = \dfrac{1}{N}$（$N \ge 2Q+1$），使核函數 $e^{-j2\pi pm\Delta_t\Delta_f}$ 化為 $e^{-j\frac{2\pi pm}{N}}$，對每個固定 $n$ 做一次 $N$-point FFT（pp. 119–123） | $\mathcal{O}\left(T N \log N\right)$ | 複雜度大幅下降，適用任意窗函數；**運算量次少（第 2 名）** |
| **3. Recursive Method** | 利用 $X\left(n\Delta_t, m\Delta_f\right)$ 與前一點 $X\left(\left(n-1\right)\Delta_t, m\Delta_f\right)$ 的遞迴關係，每步只減掉離開窗的一點、加上進入窗的一點（p. 124） | $\mathcal{O}\left(TF\right)$ | 理論上兩參數相乘、**運算量最少（第 1 名）**；但限制最嚴苛，**僅適用矩形窗（rectangular window）** |
| **4. Chirp-Z Transform Method** | 將指數核拆成 chirp 乘積，轉化為與 chirp 函數做線性卷積（linear convolution）（pp. 125–131） | $\mathcal{O}\left(T N \log N\right)$ | 擺脫 $\Delta_t\Delta_f = 1/N$ 限制；但每次卷積需要 **3 次傅立葉轉換**（`FFT`×2 + `IFFT`×1），實際運算量約為 FFT-Based 的 **3 倍（第 3 名）** |

[▶ 06:27](https://youtu.be/bhetkO9-t48?t=387) 總結四種方法的實際速度排名：**Recursive（最快，限矩形窗）$>$ FFT-Based $>$ Chirp-Z Transform（約 FFT-Based 的 3 倍）$>$ Direct Implementation（最慢）**。

---

## 2. 實務瓶頸：為何時間點數 T 會極度龐大？（音樂訊號實例）

[▶ 06:57](https://youtu.be/bhetkO9-t48?t=417)

### 2.1 音訊取樣率與 T 的量級

光看 FFT-Based 方法的複雜度公式 $\mathcal{O}\left(T N \log N\right)$ 似乎已經很精簡，但實務上有一個隱藏陷阱：**時間軸取樣點數 $T$ 往往是一個極為龐大的數字**。

【課堂討論】[▶ 07:27](https://youtu.be/bhetkO9-t48?t=447) 老師提問：若要對一段聲音或音樂訊號做取樣且不產生**混疊效應（aliasing effect）**，每秒鐘需要多少個取樣點？

- **推論**：人耳可聽見的最高頻率約為 $B = 20{,}000\text{ Hz}$（$20\text{ kHz}$）。依取樣定理，取樣頻率 $f_s$ 至少須為頻寬的兩倍，即 $f_s \ge 2B = 40{,}000\text{ Hz}$。
- **工程標準**：一般音訊（CD 音質）採用更精準的標準取樣率 **$f_s = 44{,}100\text{ Hz}$**（即輸入取樣間隔 $\Delta_\tau = \dfrac{1}{44100}\text{ s}$）。

[▶ 09:23](https://youtu.be/bhetkO9-t48?t=563) 這個數字有多驚人？
- 僅 $10\text{ s}$ 的音訊就有 $441{,}000$ 個取樣點；
- 一首典型的 $4$ 分鐘（$240\text{ s}$）流行歌曲，總取樣點數高達 $240 \times 44{,}100 = 10{,}584{,}000$（**超過一千萬點**！）。

如果直接對每一個輸入取樣點都做一次 $N$-point FFT，計算量與輸出矩陣記憶體將迅速爆炸。

### 2.2 1.6 秒三拍和弦音樂訊號的時頻圖與倍頻（Harmonics）

[▶ 10:29](https://youtu.be/bhetkO9-t48?t=629) 對應講義 `TFW4.pdf` p. 136（課堂報舊版 p. 116）與筆跡檔 `TFW_Write2.pdf` p. 136。

考慮一段僅有 $3$ 個拍子、總長度約 $1.6077\text{ s}$ 的音樂訊號，以標準音訊取樣間隔 $\Delta_\tau = \dfrac{1}{44100}\text{ s}$ 取樣，總輸入點數已達：

$$
T = 44{,}100 \times 1.6077 + 1 = 70{,}902\text{ 點}
$$

> ⚠️ 逐字稿缺字：[▶ 10:29](https://youtu.be/bhetkO9-t48?t=629) 原字幕誤記「總共有 9.6 秒」，緊接著老師即說「$44100 \times 1.6$ 大致上就是 $70902$ 點」，對照講義 `TFW4.pdf` p. 136 應為 $1.6\text{ s}$（精確值 $1.6077\text{ s}$）。

#### 各拍音高與頻率對應

【課堂討論】[▶ 11:33](https://youtu.be/bhetkO9-t48?t=693) 老師複習音樂基本常識：標準 Do（中央 C）的頻率是多少？學生回答 $260\text{ Hz}$，老師記學號加分並補充更精確的數值為 **$261.63\text{ Hz}$**。

這段音樂每拍約 $0.5\text{ s}$，由**低八度**的三音和弦組成（見 `TFW_Write2.pdf` p. 136 五線譜與紅字標註 `低 Do`、`低 Mi`、`低 So`）：

1. **第一拍（$0\text{–}0.5\text{ s}$）：低音 Do–Mi–So**（[▶ 12:37](https://youtu.be/bhetkO9-t48?t=757)）
   - 低音 Do（低一個八度，頻率減半）：
     $$f_{\text{Do}} = \frac{261.63}{2} \approx 130.81\text{ Hz} \quad\text{（課堂約估 } 130\text{ Hz）}$$
   - 低音 Mi（比 Do 高 $4$ 個半音，依十二平均律每升一個半音乘以 $2^{1/12}$）：
     $$f_{\text{Mi}} = f_{\text{Do}} \times 2^{4/12} \approx 164.81\text{ Hz} \quad\text{（課堂約估 } 160\text{ Hz 附近）}$$
   - 低音 So（比 Do 高 $7$ 個半音）：
     $$f_{\text{So}} = f_{\text{Do}} \times 2^{7/12} \approx 196.00\text{ Hz} \quad\text{（課堂約估 } 200\text{ Hz 附近）}$$
2. **第二拍（$0.5\text{–}1.0\text{ s}$）：低音 Do–Mi–La**（[▶ 16:19](https://youtu.be/bhetkO9-t48?t=979)）
   - 前兩個音 Do、Mi 維持不變，第三個音從 So 稍微升高為 La（$f_{\text{La}} = f_{\text{Do}} \times 2^{9/12} \approx 220\text{ Hz}$）。
3. **第三拍（$1.0\text{–}1.6\text{ s}$）：低音 Re–Fa–La**（[▶ 16:19](https://youtu.be/bhetkO9-t48?t=979)）
   - 第三個音維持 La（$220\text{ Hz}$），第一、二個音分別從 Do、Mi 升高至 Re（$f_{\text{Re}} \approx 146.83\text{ Hz}$）與 Fa（$f_{\text{Fa}} \approx 174.61\text{ Hz}$）。

> ⚠️ 逐字稿缺字：[▶ 16:19](https://youtu.be/bhetkO9-t48?t=979) 原字幕將第二拍和弦「Do-Mi-La」聽成「濃縮」、第三拍和弦「Re-Fa-La」聽成「綿芭拉」（另於 [▶ 36:00](https://youtu.be/bhetkO9-t48?t=2160) 將「So 變成 La」聽成「瘦變成大」）；對照 `TFW_Write2.pdf` p. 136 五線譜與時頻圖基頻／倍頻位置（$147, 175, 220\text{ Hz}$ 及其整數倍 $294, 349, 440, 524, 698, 880\text{ Hz}$）可確證為 Do–Mi–So $\to$ Do–Mi–La $\to$ Re–Fa–La。

#### 為何時頻圖上出現大量高頻亮帶？——倍頻現象（Harmonics）

[▶ 13:41](https://youtu.be/bhetkO9-t48?t=821) 觀察 `TFW4.pdf` p. 136 的時頻圖會發現：在第一拍中，能量並非只出現在 $130, 165, 196\text{ Hz}$ 這三條主亮帶，還會在它們的整數倍頻率（如 $2 \times 130 \approx 260\text{ Hz}$、$3 \times 130 \approx 390\text{ Hz}$、$2 \times 165 \approx 330\text{ Hz}$、$2 \times 196 \approx 392\text{ Hz}$ 等）出現亮帶（`TFW_Write2.pdf` p. 136 紅字標註：$f_0$ 為**基頻 fundamental frequency**，$k f_0$ 為**倍頻／諧波 harmonics**）。

**物理原因**（[▶ 14:41](https://youtu.be/bhetkO9-t48?t=881)）：
- 若訊號是頻率 $f_0 = 130\text{ Hz}$ 的**理想弦波（ideal sinusoid）**，其傅立葉轉換只在 $f = \pm 130\text{ Hz}$ 有能量。
- 然而自然界中的人聲哼唱或樂器演奏，雖然仍具有週期性（週期為 $T_0 = 1/f_0$），但在單一週期內的波形**並不是理想弦波**（例如近似三角波或其他複合波形）。
- 對「週期為 $1/f_0$ 但非理想弦波」的訊號做傅立葉轉換（傅立葉級數展開），其能量必然會分布於基頻 $f_0$ 及其整數倍 $k f_0$（$k = 1, 2, 3, \dots$），這就是聲音訊號中極為常見的**倍頻（harmonic）現象**。因此上方多出來的亮帶並不代表樂曲同時按下了超過三個音。

### 2.3 直接令 Δt = Δτ 的記憶體與速度災難

[▶ 16:50](https://youtu.be/bhetkO9-t48?t=1010) 若直接沿用上週四種演算法（輸出時間間隔與輸入相同，$\Delta_t = \Delta_\tau = \frac{1}{44100}\text{ s}$）計算上述 $1.6\text{ s}$ 音樂訊號：

- 頻率軸範圍若取 $80\text{–}1000\text{ Hz}$（間隔 $1\text{ Hz}$ 約 $F \approx 920$ 點）；
- 時間軸有 $T = 70{,}902$ 點；
- 輸出二維矩陣元素總數約為 $920 \times 70{,}902 \approx 6.5 \times 10^7$（**六千多萬個複數**）。

[▶ 17:52](https://youtu.be/bhetkO9-t48?t=1072) 在 2008 年剛開課時的個人電腦上，這麼大的矩陣會直接觸發 **Out of Memory** 而根本算不出來（老師補充：錄影當時的個人電腦大約可處理 $10^8$ 個點以下的矩陣；現行新版講義 `TFW4.pdf` p. 137 補充 2022 年電腦雖算得出來，但仍需 **`15.262140 sec`**）。

---

## 3. 不平衡取樣（Unbalanced Sampling）的 STFT 快速演算法

[▶ 18:54](https://youtu.be/bhetkO9-t48?t=1134)

對應講義 `TFW4.pdf` pp. 132–134 與筆跡檔 `TFW_Write2.pdf` pp. 132–134（章節 **IV-E Unbalanced Sampling for STFT and WDF**）。

### 3.1 核心想法：分離輸入間隔 Δτ 與輸出間隔 Δt

原本的快速演算法強制讓輸入訊號時間變數 $\tau$ 與輸出時頻圖時間軸 $t$ 共用同一個取樣間隔 $\Delta_t$：

$$
\tau = p\Delta_t, \qquad t = n\Delta_t
$$

但這兩者其實扮演完全不同的角色，**不必相等（$\Delta_t \ne \Delta_\tau$）**：

- **$\Delta_\tau$（輸入訊號取樣間隔）**：受限於原始訊號格式與反混疊條件（例如音檔固定的 $\Delta_\tau = \frac{1}{44100}\text{ s}$），無法隨意放大。
- **$\Delta_t$（輸出時頻圖 $t$-軸取樣間隔）**：取決於「頻率隨時間變化有多快」。以上述音樂訊號為例，每拍長達 $0.5\text{ s}$，頻率每隔約 $0.5\text{ s}$ 才有劇烈變化，根本沒有必要每隔 $\frac{1}{44100}\text{ s}$ 就輸出一個時間切片！只要取 **$\Delta_t = 0.01\text{ s} = \frac{1}{100}\text{ s}$**（每秒 $100$ 點），就能畫出相當清晰的時頻圖（[▶ 20:58](https://youtu.be/bhetkO9-t48?t=1258)）。

定義輸出與輸入時間間隔的比值為 $S$：

$$
S = \frac{\Delta_t}{\Delta_\tau}
$$

講義特別強調：**實務上最好令 $S = \Delta_t / \Delta_\tau$ 為正整數**（讓每個輸出時間點 $n\Delta_t = nS\Delta_\tau$ 都精準對齊到輸入取樣格點，無需對輸入訊號做分數延遲內插）。

以音樂訊號為例：
- $\Delta_\tau = \dfrac{1}{44100}\text{ s}$，$\Delta_t = \dfrac{1}{100}\text{ s} = 0.01\text{ s}$；
- $S = \dfrac{1/100}{1/44100} = 441$；
- 輸出時間軸點數從 $70{,}902$ 點大幅縮減為 $\dfrac{1.6}{0.01} + 1 = 161$ 點（[▶ 21:59](https://youtu.be/bhetkO9-t48?t=1319)）。

### 3.2 離散化公式推導（與平衡版的兩處關鍵修正）

[▶ 23:02](https://youtu.be/bhetkO9-t48?t=1382) 從連續時間 STFT 定義出發（`TFW4.pdf` p. 132）：

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j2\pi f\tau}\, d\tau
$$

令：
$$
t = n\Delta_t = nS\Delta_\tau, \qquad f = m\Delta_f, \qquad \tau = p\Delta_\tau, \qquad B = Q\Delta_\tau
$$
（假設窗函數 $w\left(t\right) \approx 0$ for $\left|t\right| > B$，故窗半寬在輸入取樣格點下為 $Q = B/\Delta_\tau$）。

與原本平衡版（`TFW4.pdf` p. 115，舊版 p. 97）相比，會產生**兩處關鍵修正**（[▶ 24:34](https://youtu.be/bhetkO9-t48?t=1474)）：

1. **窗函數引數修正**：
   $$
   t - \tau = n\Delta_t - p\Delta_\tau = n\left(S\Delta_\tau\right) - p\Delta_\tau = \left(nS - p\right)\Delta_\tau
   $$
   因為輸出索引 $n$ 每增加 $1$，時間前進 $\Delta_t = S\Delta_\tau$，相當於輸入索引 $p$ 前進 $S$ 點，所以原本的 $\left(n - p\right)\Delta_t$ 改為 $\left(nS - p\right)\Delta_\tau$。
2. **加總上下限修正**：
   窗函數非零的條件為 $\left|t - \tau\right| \le B \iff \left|\left(nS - p\right)\Delta_\tau\right| \le Q\Delta_\tau \iff \left|nS - p\right| \le Q$，因此 $p$ 的加總範圍從原本的 $\left[n-Q,\, n+Q\right]$ 改為 **$\left[nS-Q,\, nS+Q\right]$**。

此外，積分微元 $d\tau$ 對應輸入取樣間隔 $\Delta_\tau$，指數項 $f\tau = m\Delta_f \cdot p\Delta_\tau = pm\Delta_\tau\Delta_f$。因此得到 Unbalanced 離散化公式：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = nS - Q}^{nS + Q} w\left(\left(nS - p\right)\Delta_\tau\right) x\left(p\Delta_\tau\right) e^{-j2\pi p m \Delta_\tau \Delta_f}\, \Delta_\tau
$$

### 3.3 搭配 N-Point FFT 的推導與三個限制條件

[▶ 25:35](https://youtu.be/bhetkO9-t48?t=1535) 對應講義 `TFW4.pdf` p. 133（舊版 p. 113）與筆跡檔 `TFW_Write2.pdf` p. 133。

#### 三個限制條件（全部以輸入間隔 $\Delta_\tau$ 為基準）

因為指數核中出現的是 $\Delta_\tau\Delta_f$（而非 $\Delta_t\Delta_f$），FFT-Based 方法的限制條件必須同步改以**輸入取樣間隔 $\Delta_\tau$** 為基準（[▶ 26:38](https://youtu.be/bhetkO9-t48?t=1598)）：

1. **DFT 核對齊條件**：
   $$
   \Delta_\tau \Delta_f = \frac{1}{N} \qquad \text{（}\Delta_\tau \Delta_f \text{ 為正整數的倒數即可）}
   $$
2. **窗長容納條件**：
   $$
   N = \frac{1}{\Delta_\tau \Delta_f} \ge 2Q + 1
   $$
   （確保 $N$ 點 FFT 足以裝下窗內 $2Q+1$ 個非零樣本。註：`TFW4.pdf` p. 133 印刷版寫 `>`，`TFW_Write2.pdf` p. 133 老師手寫加底線修正為 $\ge$，與 p. 119 一致。）
3. **反混疊條件（Nyquist sampling condition）**：
   $$
   \Delta_\tau < \frac{1}{2\Omega}
   $$
   其中 $\Omega$ 為加窗後訊號 $w\left(\tau - t\right)x\left(\tau\right)$ 的頻寬，即當 $\left|f\right| > \Omega$ 時，$\left|\mathrm{FT}\left\{w\left(\tau - t\right)x\left(\tau\right)\right\}\right| = \left|X\left(t, f\right)\right| \approx 0$。

#### 一步步變數變換推導

[▶ 27:10](https://youtu.be/bhetkO9-t48?t=1630) 滿足上述條件後，將 $\Delta_\tau \Delta_f = \dfrac{1}{N}$ 代入離散化公式：

$$
X\left(n\Delta_t, m\Delta_f\right) = \sum_{p = nS - Q}^{nS + Q} w\left(\left(nS - p\right)\Delta_\tau\right) x\left(p\Delta_\tau\right) e^{-j\frac{2\pi p m}{N}}\, \Delta_\tau
$$

接著做與平衡版相同的平移變數變換，令：

$$
q = p - \left(nS - Q\right) \quad\Longleftrightarrow\quad p = \left(nS - Q\right) + q
$$

逐項代換：
- **加總上下限**：當 $p = nS - Q \implies q = 0$；當 $p = nS + Q \implies q = 2Q$。
- **窗函數引數**（[▶ 28:14](https://youtu.be/bhetkO9-t48?t=1694)）：
  $$
  nS - p = nS - \left(nS - Q + q\right) = Q - q
  $$
- **指數項拆解**：
  $$
  e^{-j\frac{2\pi p m}{N}} = e^{-j\frac{2\pi \left(nS - Q + q\right) m}{N}} = e^{j\frac{2\pi \left(Q - nS\right) m}{N}} \, e^{-j\frac{2\pi q m}{N}}
  $$

將與 $q$ 無關的因子 $\Delta_\tau\, e^{j\frac{2\pi \left(Q - nS\right) m}{N}}$ 提到加總外面，並把長度 $2Q+1$ 的窗內資料補零（zero-padding）成標準長度 $N$ 的序列 $x_1\left(q\right)$：

$$
X\left(n\Delta_t, m\Delta_f\right) = \Delta_\tau\, e^{j\frac{2\pi \left(Q - nS\right) m}{N}} \sum_{q=0}^{N-1} x_1\left(q\right) e^{-j\frac{2\pi q m}{N}}
$$

其中補零後的輸入序列定義為：

$$
x_1\left(q\right) = \begin{cases}
w\left(\left(Q - q\right)\Delta_\tau\right) x\left(\left(nS - Q + q\right)\Delta_\tau\right), & 0 \le q \le 2Q, \\
0, & 2Q < q < N.
\end{cases}
$$

**對稱窗（偶函數）簡化**：若窗函數滿足 $w\left(t\right) = w\left(-t\right)$（常見的矩形窗、高斯窗皆滿足），令相對偏移指標 $k = q - Q$（$-Q \le k \le Q$），則 $w\left(\left(Q - q\right)\Delta_\tau\right) = w\left(-k\Delta_\tau\right) = w\left(k\Delta_\tau\right)$，且訊號索引 $nS - Q + q = nS + k$（範圍為 $nS - Q \le nS + k \le nS + Q$），於是可寫成更直觀的形式：

$$
x_1\left(q\right) = \begin{cases}
w\left(k\Delta_\tau\right) x\left(\left(nS + k\right)\Delta_\tau\right), & 0 \le q \le 2Q \quad \left(k = q - Q,\ -Q \le k \le Q\right), \\
0, & 2Q < q < N.
\end{cases}
$$

[▶ 28:49](https://youtu.be/bhetkO9-t48?t=1729) **與原平衡版（`TFW4.pdf` p. 120，舊版 p. 101）對照**：整個結構幾乎一模一樣，唯一差別只在於：
1. 所有輸入相關的取樣間隔從 $\Delta_t$ 換成 $\Delta_\tau$（包含最前方的乘數 $\Delta_\tau$ 與 $N = 1/(\Delta_\tau\Delta_f)$）；
2. 窗中心與相位補償因子中的 $n$ 全部換成 **$nS$**（例如相位因子從 $e^{j\frac{2\pi\left(Q - n\right)m}{N}}$ 變成 $e^{j\frac{2\pi\left(Q - nS\right)m}{N}}$）。

### 3.4 六步驟實作流程

對應講義 `TFW4.pdf` p. 134 與筆跡檔 `TFW_Write2.pdf` p. 134。

假設三條軸的離散點如下：
- 輸出時間軸：$t = c_0\Delta_t,\ \left(c_0+1\right)\Delta_t,\ \dots,\ \left(c_0 + C - 1\right)\Delta_t = c_0 S\Delta_\tau,\ \left(c_0 S + S\right)\Delta_\tau,\ \dots,\ \left[c_0 S + \left(C-1\right)S\right]\Delta_\tau$（共 $C$ 點）；
- 頻率軸：$f = m_0\Delta_f,\ \left(m_0+1\right)\Delta_f,\ \dots,\ \left(m_0 + F - 1\right)\Delta_f$（共 $F$ 點）；
- 輸入時間軸：$\tau = n_0\Delta_\tau,\ \left(n_0+1\right)\Delta_\tau,\ \dots,\ \left(n_0 + T - 1\right)\Delta_\tau$（共 $T$ 點），且 $S = \Delta_t / \Delta_\tau$。

完整演算法步驟：

1. **Step 1**：計算參數 $c_0, m_0, n_0, C, F, T, N, Q$（其中 $N = \dfrac{1}{\Delta_\tau \Delta_f}$，$Q = \dfrac{B}{\Delta_\tau}$）。
2. **Step 2**：初始化輸出時間索引 $n = c_0$。
3. **Step 3**：以 $x\left(nS\Delta_\tau\right)$ 為中心，擷取窗內 $2Q+1$ 點並補零至長度 $N$，建立 $x_1\left(q\right)$（`TFW_Write2.pdf` p. 134 紅字註記：「以 $x\left(nS\Delta_\tau\right)$ 為中心」）。
4. **Step 4**：計算 $N$-point FFT：$X_1\left[m\right] = \mathrm{FFT}\left\{x_1\left(q\right)\right\}$。
5. **Step 5**：依相位補償公式將 $X_1\left[m\right]$ 轉換為 $X\left(n\Delta_t, m\Delta_f\right)$：
   $$
   X\left(n\Delta_t, m\Delta_f\right) = \Delta_\tau\, e^{j\frac{2\pi\left(Q - nS\right)m}{N}} X_1\left[m_1\right], \qquad m_1 = m\ (\mathrm{mod}\ N)
   $$
   （利用 DFT 週期性 $X_1\left[m\right] = X_1\left[m + N\right]$ 對應負頻率或任意 $m$，詳見 `TFW4.pdf` p. 123）。
6. **Step 6**：令 $n \leftarrow n + 1$，回到 Step 3，直到 $n = c_0 + C - 1$ 結束。

### 3.5 運算複雜度、加速比與實測效能

[▶ 29:52](https://youtu.be/bhetkO9-t48?t=1792)

【課堂討論】[▶ 30:23](https://youtu.be/bhetkO9-t48?t=1823) 老師提問：改用 Unbalanced Form（$\Delta_t = S\Delta_\tau$）之後，總運算時間與原本的 FFT-Based 方法相差多少倍？

- 學生回答：**相差 $S$ 倍**（老師稱讚並記學號加分）。
- **推導**：
  - 對每一個固定的輸出索引 $n$，仍須執行一次 $N$-point FFT，單次複雜度不變，仍是 $\mathcal{O}\left(N\log N\right)$；
  - 差別在於輸出時間點的個數 $C$ 從原本的 $T$ 個縮減為原來的 $\dfrac{1}{S}$ 倍，即 $C \approx \dfrac{T}{S}$；
  - 因此總運算複雜度為（`TFW_Write2.pdf` p. 117）：
    $$
    \text{Complexity} = \mathcal{O}\!\left(C N \log N\right) = \mathcal{O}\!\left(\frac{T}{S}\, N \log N\right)
    $$

[▶ 32:12](https://youtu.be/bhetkO9-t48?t=1932) **加速效果有多驚人？**
- 以音樂訊號 $S = 441$ 為例：原本需要花 $441\text{ s}$（約 $7$ 分鐘）才能算完的時頻分析，現在只需 **$1\text{ s}$** 即可完成！
- 在前述 $70{,}902$ 點音樂訊號實測中（[▶ 33:14](https://youtu.be/bhetkO9-t48?t=1994)，`TFW4.pdf` p. 137）：
  - 原本 $\Delta_t = \Delta_\tau$：2008 年直接 **Out of Memory**（2022 年實測 `15.262140 sec`）。
  - 改採 $\Delta_t = 0.01 = 441\Delta_\tau$（$161$ 點）：即使在 2008 年電腦也只需 **`1.0940 sec`**；老師口頭估計錄影當時電腦快約 10 倍，只需約 **`0.11 sec`**；2022 年新版講義實測更僅需 **`0.041053 sec`**。
- **核心地位**：**FFT-Based Method 搭配 Unbalanced Form** 是目前實務上最常用的時頻分析計算方法。

【口頭】[▶ 34:18](https://youtu.be/bhetkO9-t48?t=2058) **作業與實務價值提醒**：
- 第二、三次作業都會要求使用 MATLAB 的 `tic` 與 `toc`（如同按下與停止碼錶）回報程式執行時間。若寫到第三次作業時，能對很長的訊號在**不到 $1\text{ s}$ 內**算完時頻分析並繪圖，這門課就已經學到一半。
- 市面上商用的時頻分析套裝軟體有時要價高達新台幣 **16 萬元**（原版 MATLAB 價格亦相當昂貴），只要掌握快速演算法的實作原理，就能自己寫出高效能程式，把這筆費用省下來。

---

## 4. 非均勻輸出取樣間隔（Non-Uniform / Adaptive Δt）

[▶ 35:26](https://youtu.be/bhetkO9-t48?t=2126)

對應講義 `TFW4.pdf` pp. 135, 137–138 與筆跡檔 `TFW_Write2.pdf` pp. 135, 137–138（章節 **IV-F Non-Uniform $\Delta_t$**）。

### 4.1 進一步節省算力的直覺

即便已將輸出間隔放大為均勻的 $\Delta_t = 0.01\text{ s}$（$161$ 點），計算量其實還有進一步壓縮的空間：

- 觀察音樂訊號的時頻圖（`TFW4.pdf` p. 136）：雖然瞬時頻率會隨時間變化，但**真正劇烈變化的時刻只集中在少數幾個節拍交界處**（$t \approx 0.5\text{ s}$ 處 So $\to$ La；$t \approx 1.0\text{ s}$ 處 Do, Mi $\to$ Re, Fa）。
- 在每一拍內部（例如 $0.2\text{–}0.4\text{ s}$、$0.6\text{–}0.8\text{ s}$、$1.2\text{–}1.6\text{ s}$），頻譜幾乎保持恆定！

因此不必在整條時間軸都固定取 $\Delta_t = 0.01\text{ s}$，而是改採**非均勻（non-uniform）**的**適應性輸出取樣間隔（adaptive output sampling intervals）**：
- 瞬時頻率**劇烈變化處** $\implies$ 用較細的間隔（例如 $0.01\text{ s}$）；
- 瞬時頻率**平穩處** $\implies$ 用較粗的間隔（例如 $0.05\text{ s}$ 甚至 $0.2\text{ s}$），中間直接用**內插（interpolation）**補齊即可（[▶ 37:07](https://youtu.be/bhetkO9-t48?t=2227)）。

### 4.2 多階層自適應細分演算法

[▶ 38:07](https://youtu.be/bhetkO9-t48?t=2287) 實作上如何事先知道哪裡變化劇烈？採用**由粗到細的多階層（multi-level / hierarchical）細分策略**（`TFW4.pdf` p. 135）：

1. **(A) 第一階層（粗網格）**：
   先選用一個較大的時間間隔 $\Delta_t$（例如 $\Delta_t = 0.2\text{ s}$），用 Unbalanced FFT-Based 方法算出粗格點上的時頻分布 $X\left(n\Delta_t, m\Delta_f\right)$。
2. **(B) 第二階層（中網格細分）**：
   檢查相鄰兩點振幅 $\left|X\left(n\Delta_t, m\Delta_f\right)\right|$ 與 $\left|X\left(\left(n+1\right)\Delta_t, m\Delta_f\right)\right|$ 的差異：
   - 若差異不大（例如 $t = 0.2\text{ s}$ 與 $0.4\text{ s}$ 都在第一拍內，頻譜幾乎相同）$\implies$ 不必再細算，中間直接做**內插（interpolation）**。
   - 若差異很大（例如 $t = 0.4\text{ s}$ 與 $0.6\text{ s}$ 跨越第一、二拍交界）$\implies$ 在區間 $\left[n\Delta_t,\, \left(n+1\right)\Delta_t\right]$ 內改用較小的間隔 $\Delta_{t1}$（例如 $\Delta_{t1} = 0.05\text{ s}$），且滿足整除條件：
     $$
     \Delta_\tau < \Delta_{t1} < \Delta_t, \qquad \frac{\Delta_t}{\Delta_{t1}} \in \mathbb{Z}^+,\quad \frac{\Delta_{t1}}{\Delta_\tau} \in \mathbb{Z}^+
     $$
     再用 p. 132 的 Unbalanced 方法補算出中間各點：
     $$
     X\left(n\Delta_t + \Delta_{t1}, m\Delta_f\right),\ X\left(n\Delta_t + 2\Delta_{t1}, m\Delta_f\right),\ \dots,\ X\left(\left(n+1\right)\Delta_t - \Delta_{t1}, m\Delta_f\right)
     $$
     （例如在 $0.4\text{ s}$ 與 $0.6\text{ s}$ 之間補算 $0.45, 0.5, 0.55\text{ s}$）。
3. **(C) 第三階層（細網格遞迴細分）**：
   以此類推，針對第二階層相鄰兩點 $\left|X\left(n\Delta_t + k\Delta_{t1}, m\Delta_f\right)\right|$ 與 $\left|X\left(n\Delta_t + \left(k+1\right)\Delta_{t1}, m\Delta_f\right)\right|$ 再次檢查：
   - 差異不大者直接內插；
   - 差異仍然太大者（例如 $0.45\text{–}0.5\text{ s}$ 或 $0.95\text{–}1.0\text{ s}$），則選用更小的間隔 $\Delta_{t2}$（例如 $\Delta_{t2} = 0.01\text{ s}$），同樣滿足整除條件：
     $$
     \Delta_\tau < \Delta_{t2} < \Delta_{t1}, \qquad \frac{\Delta_{t1}}{\Delta_{t2}} \in \mathbb{Z}^+,\quad \frac{\Delta_{t2}}{\Delta_\tau} \in \mathbb{Z}^+
     $$
     補算出更精細的時頻切片。

> ⚠️ 逐字稿缺字：[▶ 39:41](https://youtu.be/bhetkO9-t48?t=2381) 原字幕將「0.95 到 1」誤記為「0.95 到 0.1」，且將「0.05 秒」聽成「0.0.5 秒」；對照前文 [▶ 37:07](https://youtu.be/bhetkO9-t48?t=2227) 與 `TFW4.pdf` p. 137 應為 $0.95\text{–}1\text{ s}$ 與 $0.05\text{ s}$。

### 4.3 三種取樣策略實測比較（70,902 → 161 → 41 / 29 點）

[▶ 38:07](https://youtu.be/bhetkO9-t48?t=2287) 對照講義 `TFW4.pdf` pp. 137–138，在同一段 $1.6077\text{ s}$、$\Delta_\tau = \frac{1}{44100}\text{ s}$（$70{,}902$ 點）音樂訊號上，比較三種輸出取樣策略：

| 策略 | 輸出取樣間隔 $\Delta_t$ | 輸出 $t$-軸點數 | 執行時間（2008 年） | 執行時間（2022 年，`TFW4.pdf` p. 137） |
|---|---|---|---|---|
| **(A) 平衡取樣** | $\Delta_t = \Delta_\tau = \dfrac{1}{44100}\text{ s}$ | $70{,}902$ 點 | Out of Memory | $15.262140\text{ s}$ |
| **(B) 均勻不平衡取樣** | $\Delta_t = 0.01\text{ s} = 441\Delta_\tau$ | $161$ 點 | $1.0940\text{ s}$ （影片口頭估計當時約 $0.11\text{ s}$） | $0.041053\text{ s}$ |
| **(C) 多階層非均勻取樣** | $0.2\text{ s} \to 0.05\text{ s} \to 0.01\text{ s}$ | 影片口頭（舊版）：$29$ 點<br>現行講義（p. 137）：$41$ 點 | $0.2970\text{ s}$ | $0.010594\text{ s}$ |

> **影片與現行講義版本差異說明**：
> - 影片中 [▶ 37:07](https://youtu.be/bhetkO9-t48?t=2227)–[▶ 38:07](https://youtu.be/bhetkO9-t48?t=2287) 使用的舊版投影片僅在少數轉折段加密，總計 **$29$ 個點**。
> - 現行新版講義 `TFW4.pdf` p. 137 列出更完整的 **$41$ 個點**（於 $0\text{–}0.05$、$0.45\text{–}0.55$、$0.95\text{–}1.05$ 採 $0.01\text{ s}$；於 $0.05\text{–}0.2$、$0.4\text{–}0.45$、$0.55\text{–}0.6$、$0.8\text{–}0.95$、$1.05\text{–}1.2$ 採 $0.05\text{ s}$；於 $0.2\text{–}0.4$、$0.6\text{–}0.8$、$1.2\text{–}1.4\text{–}1.6$ 維持 $0.2\text{ s}$；註：講義原文數字列表中 `046` 為 `0.46` 之筆誤），其分布視覺化見 `TFW4.pdf` p. 138——藍色垂直線在起始與節拍切換處高度密集，平穩段極為稀疏，但內插後的時頻圖清晰度與 $161$ 點版本幾乎無異，執行時間卻又再縮短近 $4$ 倍（$0.041\text{ s} \to 0.0106\text{ s}$）！

---

## 5. 結尾預告與作業提醒

[▶ 40:41](https://youtu.be/bhetkO9-t48?t=2441)

- 第四章「時頻分析快速演算法（Implementation）」講解完畢。
- **下集預告**：進入時頻分析的另一個重要大家族——**韋格納分布（Wigner Distribution Function, WDF）**。
  > ⚠️ 逐字稿缺字：[▶ 40:41](https://youtu.be/bhetkO9-t48?t=2441) 原字幕將「Wigner 分布」聽成「Wait a lot 分布」。
- 【口頭】作業繳交：寫好的同學可先放講桌右側，或於當天下午繳交。
- 【講義補充】`TFW4.pdf` p. 139 另附「附錄七：和 Dirac Delta Function 相關的常用公式」（含 $\int e^{-j2\pi tf}dt = \delta(f)$、縮放性質、合成函數 $\delta(g(f))$ 與篩選性質），本集課堂未講，留待後續 WDF 推導使用。

---

## 6. 一頁速查表

### 1. 五種 STFT 實作方法總對比

| 方法 | 運算複雜度 | 關鍵限制／前提 | 核心推導與實務定位 |
|---|---|---|---|
| Direct Implementation | $\mathcal{O}\left(TFQ\right)$ | 僅需 $\Delta_t < \dfrac{1}{2\Omega}$ | 最簡單、最彈性，但三參數相乘最慢 |
| FFT-Based（平衡版） | $\mathcal{O}\left(TN\log N\right)$ | $\Delta_t\Delta_f = \dfrac{1}{N}$，$N \ge 2Q+1$ | 每個 $n$ 做一次 $N$-point FFT |
| Recursive Method | $\mathcal{O}\left(TF\right)$ | **僅適用矩形窗** | $X\left(n\right)$ 由 $X\left(n-1\right)$ 減舊點加新點得，理論最快 |
| Chirp-Z Transform | $\mathcal{O}\left(TN\log N\right)$ | 無 $\Delta_t\Delta_f = 1/N$ 限制 | 靠線性卷積（每次需 3 個 FFT），實測約 FFT-Based 的 3 倍時間 |
| **Unbalanced FFT-Based** | **$\mathcal{O}\!\left(\dfrac{T}{S} N\log N\right)$** | $S = \dfrac{\Delta_t}{\Delta_\tau} \in \mathbb{Z}^+$，$\Delta_\tau\Delta_f = \dfrac{1}{N}$，$N \ge 2Q+1$ | 輸出點數由 $T$ 降至 $C \approx \dfrac{T}{S}$，**實務最常用** |

### 2. Unbalanced FFT-Based STFT 核心公式（`TFW4.pdf` pp. 132–134）

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 間隔與整數比 | $t = n\Delta_t = nS\Delta_\tau,\ \tau = p\Delta_\tau,\ f = m\Delta_f,\ S = \dfrac{\Delta_t}{\Delta_\tau} \in \mathbb{Z}^+$ | 分離輸入（受反混疊限制）與輸出（依頻率變化速率決定）間隔 |
| 離散化公式 | $X\left(n\Delta_t, m\Delta_f\right) = \displaystyle\sum_{p = nS - Q}^{nS + Q} w\left(\left(nS - p\right)\Delta_\tau\right) x\left(p\Delta_\tau\right) e^{-j2\pi p m \Delta_\tau \Delta_f}\, \Delta_\tau$ | 原公式中的 $n$ 全面替換為 $nS$，$\Delta_t$ 換為 $\Delta_\tau$ |
| 三大條件 | （1）$\Delta_\tau\Delta_f = \dfrac{1}{N}$；（2）$N \ge 2Q+1$；（3）$\Delta_\tau < \dfrac{1}{2\Omega}$ | 全部改以**輸入間隔 $\Delta_\tau$** 為基準 |
| FFT 快速公式 | $X\left(n\Delta_t, m\Delta_f\right) = \Delta_\tau\, e^{j\frac{2\pi\left(Q - nS\right)m}{N}} X_1\left[m_1\right]$，$m_1 = m\ (\mathrm{mod}\ N)$ | 令 $q = p - \left(nS - Q\right)$，將 $p$-和平移成 $0 \le q \le N-1$ 的標準 DFT |
| 補零序列（一般窗） | $x_1\left(q\right) = w\left(\left(Q-q\right)\Delta_\tau\right) x\left(\left(nS-Q+q\right)\Delta_\tau\right)$（$0 \le q \le 2Q$），其餘為 $0$ | 若偶對稱窗 $w\left(t\right)=w\left(-t\right)$，令 $k=q-Q$ 得 $w\left(k\Delta_\tau\right)x\left(\left(nS+k\right)\Delta_\tau\right)$ |

### 3. Non-Uniform $\Delta_t$ 多階層細分準則（`TFW4.pdf` p. 135）

- 先用粗間隔 $\Delta_t$（例：$0.2\text{ s}$）計算；
- 若 $\left|X\left(n\Delta_t, m\Delta_f\right)\right|$ 與 $\left|X\left(\left(n+1\right)\Delta_t, m\Delta_f\right)\right|$ 差異小 $\implies$ 直接**內插（interpolation）**；
- 若差異大 $\implies$ 細分改用 $\Delta_{t1}$（滿足 $\Delta_\tau < \Delta_{t1} < \Delta_t$ 且 $\Delta_t/\Delta_{t1},\, \Delta_{t1}/\Delta_\tau \in \mathbb{Z}^+$），遞迴至 $\Delta_{t2}$ 等更細階層（例：$0.2 \to 0.05 \to 0.01\text{ s}$）。

### 4. 音訊與倍頻速查（`TFW4.pdf` p. 136）

- 標準音訊取樣率：$f_s = 44{,}100\text{ Hz}$（因人耳上限 $\approx 20\text{ kHz}$，須 $> 40\text{ kHz}$）。
- 中央 C（標準 Do）$= 261.63\text{ Hz}$；低音 Do $\approx 130.81\text{ Hz}$；升 $k$ 個半音乘以 $2^{k/12}$。
- **倍頻（Harmonics）**：週期為 $1/f_0$ 但**非理想弦波**的週期訊號，能量必出現在基頻 $f_0$ 的整數倍 $k f_0$。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Unbalanced Sampling（$\Delta_t = S\Delta_\tau$）與 FFT-Based 實作 | Ch. V（`TFW5.pdf`）Wigner Distribution Function（WDF）的快速離散實作（本節標題即已標明 *for STFT and WDF*），以及 HW2、HW3 程式實作 |
| Non-Uniform / Adaptive $\Delta_t$ 細分思想 | 長時音訊、語音與生醫訊號之即時或低算力時頻分析實作 |
| 音樂訊號基頻與倍頻（Harmonics） | Ch. V（`TFW5.pdf`）說明 WDF 為何在多頻率／多諧波訊號上會產生交叉項（cross-term）干擾 |
| `TFW4.pdf` p. 139 附錄七 Dirac Delta 公式（本集未講） | 第 11 集起推導 WDF 定義、例題與數學性質的基礎工具 |

---

## 附：本集一句話總結

> **在實務音訊時頻分析中，輸入取樣間隔 $\Delta_\tau$ 受反混疊限制而極小、點數 $T$ 極大，但輸出時間軸間隔 $\Delta_t$ 只需配合頻率變化速率——透過 Unbalanced Sampling（$\Delta_t = S\Delta_\tau$，將所有 $n$ 換成 $nS$）即可立即把 FFT 複雜度再降 $S$ 倍至 $\mathcal{O}\!\left(\frac{T}{S}N\log N\right)$，再配合由粗到細的 Non-Uniform $\Delta_t$ 自適應細分與內插，就能在毫秒級時間內算完長訊號的清晰時頻圖。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/bhetkO9-t48?t=0) 開頭課務提醒處逐字稿記為「選擇用這個編輯圖特的方式來強調我們節目的作業」（推測原話為「編輯 tutorial 的方式來繳交期末作業」），因講義未載，確切詞彙待直接回聽原片開頭 30 秒確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/11-1 錄影逐字稿（whisper large-v3-turbo，41:01）與講義 `TFW4.pdf`、`TFW_Write2.pdf` 整理。*
