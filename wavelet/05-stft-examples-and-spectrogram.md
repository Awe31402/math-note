---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 5
lecture: 9/27-2（第三週第二節）
date: 9/27
video: https://youtu.be/mu3-I8paJGM
notes: 講義 `TFW2.pdf`（II. Short-Time Fourier Transform）pp. 64, 68, 71–78（筆跡檔 `TFW_Write1.pdf` pp. 68, 71–72, 75–76）
---

# 第 5 集 · 9/27-2：STFT 解析度權衡、各式窗函數、非對稱窗與 Spectrogram [▶ 影片](https://youtu.be/mu3-I8paJGM)

← 上一集：[04](04-stft-windows-and-properties.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[06](06-gabor-transform-and-uncertainty-principle.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 5 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（43:01，whisper large-v3-turbo）＋ 講義 `TFW2.pdf` pp. 64, 68, 71–78、`TFW_Write1.pdf` pp. 68, 71–72, 75–76
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／時評分析／師匹分析」，「短時傅立葉轉換（STFT）」聽成「修代複裏存控／秀太伏地存縫／SPF／STM」，「rectangular window」聽成「等級溫度／Lentina Widow／Retangar Window／人跟Window」，「Dirac delta function」聽成「the-rate data翻訓／頂部的翻訓」，「常數（constant）」聽成「闡數／傳數」，「resolution」聽成「蜀毒群／忍舊群／列子錄取／手錄去」，「time / frequency domain」聽成「Tidomain／TITLEMAY／Fuger Domain／Frigid Domain」，「$\mathrm{sinc}$」聽成「Sync／Seeker／性格／40億個／進刻」，「convolution」聽成「扛入去／卡不入訓／啃如形／CAMULUCHI／坎固群」，「ripple / side-lobe」聽成「repeat／repeater／Synelope／Sylogan／塞洛格」，「主亮帶／次亮帶」聽成「阻量代／質量代／赤量代」，「triangular window」聽成「傳應跟／傳英雄 Windows」，「Gaussian」聽成「Gauchy／高四／高色／高濕」，「Gabor transform」聽成「gaper存縫／Gable存放」，「Hanning / Hamming」聽成「Heming／Handing／Hanging／黑尼」，「phase」聽成「貝斯／face」，「real-time」聽成「virtide／RealType」，「spectrogram」聽成「Special program／spatial graph／special plan／special point／spatial plane」。以下正文一律依講義還原為正確術語，關鍵錯字另行標註。

> 這一集承接上一集矩形窗 STFT（rec-STFT）的兩大特例，先從 $x\left(t\right) = \delta\left(t\right)$ 與 $x\left(t\right) = 1$ 引出**測不準原理**，再透過分段餘弦訊號比較 $B = 1$、$0.5$、$2$ 的時頻圖，直觀展示時間解析度與頻率解析度的此消彼長；接著從頻域與 $\mathrm{sinc}$ 卷積解釋 rec-STFT 的**旁瓣（side-lobe）**問題，依序導出**三角窗、$n$ 次自卷積、高斯窗（Gabor Transform）、Hanning／Hamming 窗**，並介紹打破對稱性以減少未來資料延遲的**非對稱窗（即時處理）**，最後定義業界極常用的 **Spectrogram**，完成第二章 STFT 的全部內容。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 回顧兩大特例與測不準原理（Uncertainty Principle）](#1-回顧兩大特例與測不準原理uncertainty-principle)
- [2. 矩形窗 STFT 範例：窗寬 B 對時域與頻域解析度的權衡](#2-矩形窗-stft-範例窗寬-b-對時域與頻域解析度的權衡)
  - [2.1 分段餘弦訊號範例（B = 1）](#21-分段餘弦訊號範例b--1)
  - [2.2 比較 B = 0.5 與 B = 2：縱軸與橫軸解析度消長](#22-比較-b--05-與-b--2縱軸與橫軸解析度消長)
- [3. Rec-STFT 的優缺點與旁瓣（Side-Lobe）問題](#3-rec-stft-的優缺點與旁瓣side-lobe問題)
  - [3.1 與其他時頻分析方法的優缺點比較](#31-與其他時頻分析方法的優缺點比較)
  - [3.2 為何會有旁瓣（回影）？——時域相乘等價於頻域與 sinc 卷積](#32-為何會有旁瓣回影時域相乘等價於頻域與-sinc-卷積)
- [4. STFT 的其他對稱窗函數](#4-stft-的其他對稱窗函數)
  - [4.1 三角窗（Triangular Window）：頻譜平方壓抑旁瓣](#41-三角窗triangular-window頻譜平方壓抑旁瓣)
  - [4.2 矩形窗自卷積 n 次到無窮多次：高斯窗（Gaussian Window）與 Gabor Transform](#42-矩形窗自卷積-n-次到無窮多次高斯窗gaussian-window與-gabor-transform)
  - [4.3 Hanning Window 與 Hamming Window：高斯窗的工程近似](#43-hanning-window-與-hamming-window高斯窗的工程近似)
  - [4.4 對稱窗函數共同滿足的三項性質](#44-對稱窗函數共同滿足的三項性質)
- [5. 非對稱窗函數（Asymmetric Window）與即時處理](#5-非對稱窗函數asymmetric-window與即時處理)
  - [5.1 推導反轉窗函數與積分上下限](#51-推導反轉窗函數與積分上下限)
  - [5.2 過去資訊、未來資訊與時間延遲的即時應用權衡](#52-過去資訊未來資訊與時間延遲的即時應用權衡)
- [6. Spectrogram（時頻譜）](#6-spectrogram時頻譜)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼比現行新版 `TFW2.pdf` 少 10 頁（課堂報的 p. 54、61、62、65、66 對應新版 `TFW2.pdf` p. 64、71、72、75、76）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧兩大特例 $\delta\left(t\right)$、$1$ 與測不準原理 | [▶ 00:00](https://youtu.be/mu3-I8paJGM?t=0) | `TFW2.pdf` p. 68；`TFW_Write1.pdf` p. 68 |
| Rec-STFT 範例：分段餘弦訊號（$B = 1, 0.5, 2$） | [▶ 02:05](https://youtu.be/mu3-I8paJGM?t=125) | `TFW2.pdf` pp. 71–72（舊版 pp. 61–62）；`TFW_Write1.pdf` pp. 71–72 |
| Rec-STFT 優缺點與旁瓣（side-lobe）成因 | [▶ 09:49](https://youtu.be/mu3-I8paJGM?t=589) | `TFW2.pdf` pp. 73–74；`TFW_Write1.pdf` p. 71 |
| 其他對稱窗：三角窗、高斯窗（Gabor）、Hanning／Hamming 窗 | [▶ 14:21](https://youtu.be/mu3-I8paJGM?t=861) | `TFW2.pdf` pp. 75, 64（舊版 pp. 65, 54）；`TFW_Write1.pdf` p. 75 |
| 非對稱窗函數與即時處理（時間延遲 $B_1$） | [▶ 27:48](https://youtu.be/mu3-I8paJGM?t=1668) | `TFW2.pdf` p. 76（舊版 p. 66）；`TFW_Write1.pdf` p. 76 |
| Spectrogram 定義與實務意義 | [▶ 40:00](https://youtu.be/mu3-I8paJGM?t=2400) | `TFW2.pdf` p. 78（`TFW2.pdf` p. 77 略過） |

---

## 1. 回顧兩大特例與測不準原理（Uncertainty Principle）

[▶ 00:00](https://youtu.be/mu3-I8paJGM?t=0)

承接上一集（`TFW2.pdf` p. 68、`TFW_Write1.pdf` p. 68），考慮以矩形窗 $w\left(t\right) = \mathrm{rect}\!\left(\dfrac{t}{2B}\right)$（在 $\left[-B, B\right]$ 為 $1$，其餘為 $0$）計算短時傅立葉轉換（rectangular mask STFT, rec-STFT）：

$$
X\left(t, f\right) = \int_{t-B}^{t+B} x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

檢視兩個極端特例：

1. **特例一：狄拉克脈衝函數（Dirac delta function）$x\left(t\right) = \delta\left(t\right)$**
   - **理想時頻分布**：能量完全集中在 $t = 0$ 這條縱軸（涵蓋所有頻率 $f$），其餘時刻為 $0$。
   - **Rec-STFT 結果**：當 $t - B < 0 < t + B$（即 $-B < t < B$）時，積分區間涵蓋 $\tau = 0$，得
     $$
     X\left(t, f\right) = \begin{cases}
     1, & -B < t < B, \\
     0, & \text{otherwise.}
     \end{cases}
     $$
   - **窗寬 $B$ 的影響**：$B$ 越大，非零區間 $\left(-B, B\right)$ 越寬，越偏離理想的單一縱線 $t = 0$；故對 $\delta\left(t\right)$ 而言，**$B$ 越小越好**。

2. **特例二：常數函數（constant function）$x\left(t\right) = 1$**
   - **理想時頻分布**：只有直流成分（DC term，$f = 0$），能量完全集中在 $f = 0$ 這條橫軸（涵蓋所有時間 $t$），其餘頻率為 $0$。
   - **Rec-STFT 結果**：
     $$
     X\left(t, f\right) = 2B\,\mathrm{sinc}\!\left(2Bf\right) e^{-j 2\pi f t}, \qquad \left|X\left(t, f\right)\right| = 2B\left|\mathrm{sinc}\!\left(2Bf\right)\right|
     $$
     其中 $\mathrm{sinc}\!\left(u\right) = \dfrac{\sin\!\left(\pi u\right)}{\pi u}$ 滿足 $\mathrm{sinc}\!\left(0\right) = 1$（由羅必達法則 L'Hôpital's rule），且對非零整數 $n \in \mathbb{Z}\setminus\left\{0\right\}$ 有 $\mathrm{sinc}\!\left(n\right) = 0$。因此 $\left|X\left(t, f\right)\right|$ 的零點落在 $f = \dfrac{n}{2B}$，主瓣寬度為 $\dfrac{1}{B}$（涵蓋 $\left[-\dfrac{1}{2B}, \dfrac{1}{2B}\right]$）。
   - **窗寬 $B$ 的影響**：$B$ 越小，$\dfrac{1}{2B}$ 越大，頻率軸上的能量擴散越寬，越偏離理想的單一橫線 $f = 0$；故對 $x\left(t\right) = 1$ 而言，**$B$ 越大越好**。

### 時間與頻率解析度的權衡：測不準原理

[▶ 01:00](https://youtu.be/mu3-I8paJGM?t=60) 綜合兩大特例，得出窗寬 $B$ 對時頻解析度（resolution）的直接影響：

| 窗寬調整 | 時間軸（$t$-axis）解析度 | 頻率軸（$f$-axis）解析度 |
|---|---|---|
| $B$ 變小（窗太窄） | 上升（$\uparrow$） | 下降（$\downarrow$） |
| $B$ 變大（窗太寬） | 下降（$\downarrow$） | 上升（$\uparrow$） |

【口頭】[▶ 01:35](https://youtu.be/mu3-I8paJGM?t=95) 這種「無法透過單一次數學轉換，同時精準量測一個訊號在時域與頻域之特性」的根本限制，在物理學上就稱為**測不準原理（uncertainty principle）**。老師強調，測不準原理其實沒有什麼神秘之處，本質上就是時域與頻域的解析度無法在同一次轉換中同時做到無限精準。

---

## 2. 矩形窗 STFT 範例：窗寬 B 對時域與頻域解析度的權衡

[▶ 02:05](https://youtu.be/mu3-I8paJGM?t=125)

### 2.1 分段餘弦訊號範例（B = 1）

對應講義 `TFW2.pdf` p. 71（課堂報舊版 p. 61）與筆跡檔 `TFW_Write1.pdf` p. 71，考慮一個由三段不同頻率組成的實數餘弦訊號：

$$
x\left(t\right) = \begin{cases}
\cos\!\left(2\pi t\right), & t < 10 \quad \left(\text{瞬時頻率 } f = \pm 1\text{ Hz}\right), \\
\cos\!\left(6\pi t\right), & 10 \le t < 20 \quad \left(\text{瞬時頻率 } f = \pm 3\text{ Hz}\right), \\
\cos\!\left(4\pi t\right), & t \ge 20 \quad \left(\text{瞬時頻率 } f = \pm 2\text{ Hz}\right).
\end{cases}
$$

> ⚠️ 逐字稿缺字：[▶ 02:40](https://youtu.be/mu3-I8paJGM?t=160) 原字幕誤記「cos6πp就是正負2分子」，正確應為 $\pm 3\text{ Hz}$（`TFW_Write1.pdf` p. 71 紅字明確標註 $\pm 3\text{ Hz}$，且 [▶ 03:14](https://youtu.be/mu3-I8paJGM?t=194) 老師亦讀出 $10\text{–}20\text{ s}$ 能量最大在 $\pm 3\text{ Hz}$）。

[▶ 03:14](https://youtu.be/mu3-I8paJGM?t=194) 以灰階亮度（gray level，越白代表能量越大）畫出窗寬參數 $B = 1$ 的 rec-STFT 結果：

- $0 \le t < 10\text{ s}$：最亮處落在 $f = \pm 1\text{ Hz}$；
- $10 \le t < 20\text{ s}$：最亮處落在 $f = \pm 3\text{ Hz}$；
- $t \ge 20\text{ s}$：最亮處落在 $f = \pm 2\text{ Hz}$。

可見 rec-STFT 確實能大致反映訊號的瞬時頻率（instantaneous frequency）如何隨時間改變。

### 2.2 比較 B = 0.5 與 B = 2：縱軸與橫軸解析度消長

[▶ 03:45](https://youtu.be/mu3-I8paJGM?t=225) 接著將同一訊號的窗寬改設為 $B = 0.5$ 與 $B = 2$（`TFW2.pdf` p. 72，舊版 p. 62；`TFW_Write1.pdf` p. 72），對比結果完全驗證第 1 節的理論預測：

1. **縱軸（頻率軸 $f$）解析度**（[▶ 06:11](https://youtu.be/mu3-I8paJGM?t=371)）：
   - **$B = 0.5$（小窗）**：在 $0 \le t < 10\text{ s}$ 內，真實瞬時頻率雖為 $1\text{ Hz}$，但亮帶沿縱軸明顯擴散，大約從 $0.5\text{ Hz}$ 到 $1.5\text{ Hz}$ 都有顯著能量，頻率解析度差。
   - **$B = 2$（大窗）**：能量緊密集中在真實頻率附近（$t < 10$ 集中於 $\pm 1\text{ Hz}$、$10 \le t < 20$ 集中於 $\pm 3\text{ Hz}$、$t \ge 20$ 集中於 $\pm 2\text{ Hz}$），亮帶細而銳利，頻率解析度大幅提升。

2. **橫軸（時間軸 $t$）解析度**（[▶ 07:14](https://youtu.be/mu3-I8paJGM?t=434)）：
   - 觀察頻率切換的交界點 $t = 10\text{ s}$（`TFW_Write1.pdf` p. 72 紅虛線處）：理想上 $t < 10$ 只有 $\pm 1\text{ Hz}$，$t > 10$ 才開始出現 $\pm 3\text{ Hz}$。
   - **$B = 2$（大窗）**：由於積分窗涵蓋 $\left[t - 2, t + 2\right]$ 共 $4\text{ s}$，導致第一段 $\pm 1\text{ Hz}$ 的能量在 $t > 10$ 仍有殘留，而第二段 $\pm 3\text{ Hz}$ 的能量在 $t < 10$ 就提前出現，不同時段的成分在交界處混在一起、切不乾淨，時間解析度變差。
   - **$B = 0.5$（小窗）**：在 $t = 10\text{ s}$ 附近，第一段成分幾乎不溢出到 $t > 10$，第二段成分也幾乎不提前出現在 $t < 10$，時間邊界乾淨俐落，時間解析度較佳。

因此，要縱軸（頻率）清晰必須加大 $B$，要橫軸（時間）清晰必須縮小 $B$，這正是測不準原理在實際時頻圖上的具體呈現。

---

## 3. Rec-STFT 的優缺點與旁瓣（Side-Lobe）問題

[▶ 09:49](https://youtu.be/mu3-I8paJGM?t=589)

### 3.1 與其他時頻分析方法的優缺點比較

對應講義 `TFW2.pdf` pp. 73–74：

- 【講義補充】**與傅立葉轉換比較**（`TFW2.pdf` p. 73）：所有時頻分析方法的共同優點是能觀察瞬時頻率，共同缺點是運算複雜度較高。
- **與其他時頻分析方法比較**（`TFW2.pdf` p. 74）：
  - **優點**：在數位實作上，rec-STFT 的**運算量最少、執行時間最短**（老師補充「如果不考慮小波轉換的話」）。
    > ⚠️ 待確認：[▶ 09:49](https://youtu.be/mu3-I8paJGM?t=589) 逐字稿記為「如果我們不考慮想互轉換的話，它其實是所有的時頻分析的方法當中運算量最少的」，推測原話為「小波轉換」（因離散小波轉換 DWT 複雜度可達 $O\left(N\right)$），待直接聽原音確認。
  - **缺點**：分析**表現（performance）比其他時頻分析方法差**——除了無法逃避的測不準原理外，還會出現明顯的**旁瓣（side-lobe）**偽影。

### 3.2 為何會有旁瓣（回影）？——時域相乘等價於頻域與 sinc 卷積

[▶ 10:19](https://youtu.be/mu3-I8paJGM?t=619) 仔細觀察 `TFW2.pdf` pp. 71–72 的時頻圖（`TFW_Write1.pdf` p. 71 紅圈標示）：不論 $B = 1$、$B = 2$，甚至 $B = 0.5$（只是能量較弱不易察覺），在真實瞬時頻率的**主亮帶（main lobe）**上下兩側，都伴隨著一排排明暗交替的淡色橫紋，宛如**回影／漣波（ripple / side-lobe）**。

【課堂討論】[▶ 11:24](https://youtu.be/mu3-I8paJGM?t=684) 老師提問：為什麼 rec-STFT 的時頻圖在主亮帶旁邊會出現這些重複的淡亮帶？同學（學號 `F06942087`）正確回答：**因為在時域乘上矩形函數，轉到頻域就變成與 $\mathrm{sinc}$ 函數做卷積（convolution）**。

[▶ 11:54](https://youtu.be/mu3-I8paJGM?t=714) 完整數學機制如下：

1. 固定時間 $t$，rec-STFT 對 $\tau$ 做傅立葉轉換，其被積函數是訊號與平移矩形窗的乘積：
   $$
   X\left(t, f\right) = \mathcal{F}_{\tau}\!\left\{x\left(\tau\right)\cdot \mathrm{rect}\!\left(\frac{t - \tau}{2B}\right)\right\}
   $$
2. 由傅立葉轉換的**時域相乘＝頻域卷積**性質，且矩形窗的傅立葉轉換為 $\mathrm{sinc}$ 函數（`TFW_Write1.pdf` p. 75）：
   $$
   \mathrm{rect}\!\left(\frac{\tau}{2B}\right) \xrightarrow{\text{FT}} 2B\,\mathrm{sinc}\!\left(2Bf\right)
   $$
   （平移至中心 $t$ 僅乘上線性相位 $e^{-j 2\pi f t}$，不影響振幅譜大小。）因此沿著頻率軸 $f$，rec-STFT 的結果本質上是原訊號局部頻譜與 $\mathrm{sinc}$ 函數做卷積。
3. **$\mathrm{sinc}$ 函數的振盪特性**（[▶ 12:33](https://youtu.be/mu3-I8paJGM?t=753)）：
   - $\mathrm{sinc}\!\left(u\right) = \dfrac{\sin\!\left(\pi u\right)}{\pi u}$ 在 $u = 0$ 處有一個中央極大值（主瓣）；
   - 隨著 $\left|u\right|$ 增大，振幅逐漸衰減但持續正負來回振盪；
   - 取絕對值 $\left|\mathrm{sinc}\!\left(u\right)\right|$ 後，兩側有無窮多個遞減的局部極大值（即旁瓣），永遠不會恆等於零。
4. 因此，沿縱軸與 $\mathrm{sinc}$ 卷積，就會把每一條真實瞬時頻率線「複製」出一系列向外遞減的旁瓣橫紋。

---

## 4. STFT 的其他對稱窗函數

[▶ 14:21](https://youtu.be/mu3-I8paJGM?t=861)

為了在合理的運算量增加下有效壓抑旁瓣問題，我們可以將矩形窗換成其他窗函數（`TFW2.pdf` p. 75，舊版 p. 65；`TFW_Write1.pdf` p. 75）。

### 4.1 三角窗（Triangular Window）：頻譜平方壓抑旁瓣

【課堂討論】[▶ 14:21](https://youtu.be/mu3-I8paJGM?t=861) 老師問：若將矩形窗換成**三角窗（triangular window）** $\Lambda\!\left(\dfrac{\tau}{2B}\right)$（支撐區間 $\left[-2B, 2B\right]$，頂點在 $\tau = 0$ 處高度為 $1$），它的傅立葉轉換是什麼？同學（學號 `R07943156`）正確回答：**$\mathrm{sinc}^2$**。

**推導**（`TFW_Write1.pdf` p. 75）：

1. 三角波正是矩形波與自己做卷積（正規化使峰值為 $1$）：
   $$
   \Lambda\!\left(\frac{\tau}{2B}\right) = \frac{1}{2B}\,\mathrm{rect}\!\left(\frac{\tau}{2B}\right) * \mathrm{rect}\!\left(\frac{\tau}{2B}\right)
   $$
   （檢驗：在 $\tau = 0$ 處，$\displaystyle\int_{-B}^{B} 1\cdot 1\, d\tau = 2B$，除以 $2B$ 後峰值恰為 $1$，非零範圍擴張為 $\left[-2B, 2B\right]$。）
2. 由時域卷積＝頻域相乘，取傅立葉轉換得：
   $$
   \mathcal{F}\!\left\{\Lambda\!\left(\frac{\tau}{2B}\right)\right\} = \frac{1}{2B} \cdot \left[2B\,\mathrm{sinc}\!\left(2Bf\right)\right]^2 = 2B\,\mathrm{sinc}^2\!\left(2Bf\right)
   $$

**為何 $\mathrm{sinc}^2$ 能顯著減緩旁瓣？**（[▶ 15:56](https://youtu.be/mu3-I8paJGM?t=956)）

- $\left|\mathrm{sinc}\!\left(u\right)\right|$ 的值介於 $0$ 與 $1$ 之間；對小於 $1$ 的正數取平方，數值越小的項衰減越劇烈。
- 課堂數值直覺：假設原本主亮帶（主瓣）與次亮帶（第一旁瓣）的振幅比為 $1 : 0.2$（相差 $5$ 倍）；取平方後變成 $1^2 : 0.2^2 = 1 : 0.04$，差距一口氣拉大到 **$25$ 倍**！
- 因此改用三角窗後，頻域雖然仍與 $\mathrm{sinc}^2$ 卷積、尚未完全消除旁瓣，但主亮帶與旁瓣的能量懸殊大幅拉開，回影現象明顯減輕。

### 4.2 矩形窗自卷積 n 次到無窮多次：高斯窗（Gaussian Window）與 Gabor Transform

[▶ 17:03](https://youtu.be/mu3-I8paJGM?t=1023) 循上述思路類推：

- 若窗函數是矩形波自卷積 **$3$ 次** $\implies$ 傅立葉轉換正比於 $\mathrm{sinc}^3\!\left(2Bf\right)$ $\implies$ 旁瓣壓得更低；
- 若窗函數是矩形波自卷積 **$n$ 次** $\implies$ 傅立葉轉換正比於 $\mathrm{sinc}^n\!\left(2Bf\right)$ $\implies$ 旁瓣隨 $n$ 增大持續縮小。

【課堂討論】[▶ 18:37](https://youtu.be/mu3-I8paJGM?t=1117) 老師問：若將矩形波自己跟自己卷積**無窮多次**，最後會變成什麼函數？同學答出：**高斯函數（Gaussian function）**！

【口頭】[▶ 19:43](https://youtu.be/mu3-I8paJGM?t=1183) **機率論直覺——中央極限定理（Central Limit Theorem, CLT）**（`TFW_Write1.pdf` p. 75）：

- 高斯函數對應機率論中的常態分布（normal distribution），而獨立隨機變數相加的機率密度函數（PDF）正對應各別 PDF 的卷積。
- 課堂中老師以「非 $1$ 即 $0$、類似二項分布（binomial distribution）」比喻方波（嚴格而言，連續矩形脈衝對應均勻分布 uniform distribution 的 PDF，而二項分布則是多個獨立伯努利試驗之和；兩者皆受中央極限定理支配）：大量獨立同分布隨機變數相加（即方波不斷自卷積），極限下必收斂至常態分布——也就是高斯函數。

#### 高斯窗及其傅立葉轉換

[▶ 20:15](https://youtu.be/mu3-I8paJGM?t=1215) 高斯窗的定義為（`TFW2.pdf` p. 75、`TFW_Write1.pdf` p. 75）：

$$
w\left(t\right) = \exp\!\left(-\pi \sigma t^2\right), \qquad \sigma > 0
$$

老師強調這是一條必記的基本常識：**高斯函數的傅立葉轉換依然是高斯函數**，僅尺度（scale）隨參數 $\sigma$ 改變：

$$
\exp\!\left(-\pi \sigma t^2\right) \xrightarrow{\text{FT}} \frac{1}{\sqrt{\sigma}} \exp\!\left(-\pi \frac{f^2}{\sigma}\right)
$$

（推導確認：利用配方法 $-\pi\sigma t^2 - j 2\pi f t = -\pi\sigma\left(t + \dfrac{jf}{\sigma}\right)^2 - \pi \dfrac{f^2}{\sigma}$，再由標準高斯積分 $\displaystyle\int_{-\infty}^{\infty} e^{-\pi \sigma u^2}\, du = \dfrac{1}{\sqrt{\sigma}}$ 即得上式。）

**高斯窗的重大優勢與 Gabor Transform**（[▶ 21:25](https://youtu.be/mu3-I8paJGM?t=1285)）：

- 高斯函數在 $f = 0$ 處取得唯一最大值，向兩側嚴格單調遞減、沒有任何振盪 $\implies$ **完全沒有旁瓣（side-lobe）問題**！
- 若系統允許運算量略微增加、以換取最佳的時頻分析品質，通常優先採用高斯窗。
- **定義預告**：以高斯函數作為窗函數的 STFT，即稱為**加伯轉換（Gabor transform）**，正是下一章（第三份講義 `TFW3.pdf`）的主角。

### 4.3 Hanning Window 與 Hamming Window：高斯窗的工程近似

[▶ 22:26](https://youtu.be/mu3-I8paJGM?t=1346) 除了矩形、三角與高斯窗外，文獻與 MATLAB 內建函式中還非常常用兩個拼法極相似的窗函數：**Hanning window**（兩個 `n`）與 **Hamming window**（兩個 `m`）（`TFW2.pdf` p. 75、`TFW_Write1.pdf` p. 75）。

#### 1. Hanning Window（漢寧窗）

$$
w\left(t\right) = \begin{cases}
0.5 + 0.5\cos\!\left(\dfrac{\pi t}{B}\right), & \left|t\right| \le B, \\
0, & \text{otherwise.}
\end{cases}
$$

- **形狀構造**（[▶ 22:56](https://youtu.be/mu3-I8paJGM?t=1376)）：當 $t$ 從 $-B$ 變化到 $+B$ 時，角度 $\dfrac{\pi t}{B}$ 從 $-\pi$（$-180^\circ$）變化到 $+\pi$（$+180^\circ$），因此 $\cos\!\left(\dfrac{\pi t}{B}\right)$ 從 $-1$ 升到 $+1$ 再降回 $-1$；乘上 $0.5$ 後變成 $\left[-0.5, 0.5\right]$，再加上 $0.5$ 後即平滑地從 $0$ 升到 $1$ 再降回 $0$，在邊界 $t = \pm B$ 處連續歸零。
- **工程上常用 Hanning 窗近似／取代高斯窗的三大理由**（[▶ 24:31](https://youtu.be/mu3-I8paJGM?t=1471)）：
  1. **外型近似高斯函數**：同樣呈現中間高、兩側平滑遞減的鐘形。
  2. **嚴格有限支撐（finite support）**：理論上高斯函數 $\exp\!\left(-\pi\sigma t^2\right)$ 無論 $\left|t\right|$ 多大都永遠大於 $0$，而 Hanning 窗可保證 $\left|t\right| > B$ 時嚴格為 $0$，直接截斷運算範圍。
  3. **頻域結構極簡、易於計算**（[▶ 25:39](https://youtu.be/mu3-I8paJGM?t=1539)）：將餘弦拆開為 $0.5 + 0.5\cos\!\left(\dfrac{\pi t}{B}\right) = 0.5 + 0.25 e^{j 2\pi \frac{1}{2B} t} + 0.25 e^{-j 2\pi \frac{1}{2B} t}$，其頻率成分集中在 **$f = 0$、$+\dfrac{1}{2B}$、$-\dfrac{1}{2B}$ 三個點**（未截斷時為三個 impulse；計入截斷 $\mathrm{rect}\!\left(\dfrac{t}{2B}\right)$ 後，其連續傅立葉轉換為 $B\,\mathrm{sinc}\!\left(2Bf\right) + \dfrac{B}{2}\,\mathrm{sinc}\!\left(2Bf - 1\right) + \dfrac{B}{2}\,\mathrm{sinc}\!\left(2Bf + 1\right)$，在離散頻率格點 $f = \dfrac{k}{2B}$ 上亦恰僅於 $k = 0, \pm 1$ 三點非零、其餘格點皆為 $0$），故在頻域做卷積運算時特別省事。
     > ⚠️ 逐字稿缺字：[▶ 26:10](https://youtu.be/mu3-I8paJGM?t=1570)–[▶ 26:42](https://youtu.be/mu3-I8paJGM?t=1602) 原字幕嚴重聽錯為「就只有上個地攤有值 比率等於是T除以2B和負T除以2B的地方有值……只有在上個地方是以2次 下一個地方都為例」，還原為「就只有三個地方有值：頻率等於 $0$、$\dfrac{1}{2B}$ 和 $-\dfrac{1}{2B}$ 的地方有值……只有在三個地方是 impulse（有值），其他地方都為零」。

#### 2. Hamming Window（漢明窗）

[▶ 27:00](https://youtu.be/mu3-I8paJGM?t=1620) Hanning 窗的修正版本，係數微調為 $0.54$ 與 $0.46$，性質與 Hanning 窗十分相近：

$$
w\left(t\right) = \begin{cases}
0.54 + 0.46\cos\!\left(\dfrac{\pi t}{B}\right), & \left|t\right| \le B, \\
0, & \text{otherwise.}
\end{cases}
$$

> 【講義補充】依筆跡檔 `TFW_Write1.pdf` p. 75 手繪圖示，Hamming 窗在邊界 $t = \pm B$ 處的值為 $w\left(\pm B\right) = 0.54 - 0.46 = 0.08$，而非像 Hanning 窗一樣降到 $0$，因此兩端有一個高度 $0.08$ 的小階躍。

### 4.4 對稱窗函數共同滿足的三項性質

[▶ 27:17](https://youtu.be/mu3-I8paJGM?t=1637) 上述 `TFW2.pdf` p. 75 所列的五種窗函數（Rectangle、Triangle、Hanning、Hamming、Gaussian），全部滿足先前在 `TFW2.pdf` p. 64（課堂報舊版 p. 54）歸納的標準窗函數三大性質：

1. **偶對稱（even）**：$w\left(t\right) = w\left(-t\right)$；
2. **原點為最大值**：$\max w\left(t\right) = w\left(0\right)$（且隨 $\left|t\right|$ 增大而遞減或非增）；
3. **遠離原點趨近於零**：當 $\left|t\right|$ 很大時，$w\left(t\right) \approx 0$。

---

## 5. 非對稱窗函數（Asymmetric Window）與即時處理

[▶ 27:48](https://youtu.be/mu3-I8paJGM?t=1668)

對應講義 `TFW2.pdf` p. 76（課堂報舊版 p. 66）與筆跡檔 `TFW_Write1.pdf` p. 76。某些特殊應用中，我們會刻意**打破上述第一項「偶對稱」性質**，改用**非對稱窗（asymmetric window）**。

設定一個以 $\tau = 0$ 為頂點的非對稱三角窗 $w\left(\tau\right)$：

- 非零區間為 $\tau \in \left[-B_1, B_2\right]$，且 **$0 < B_1 < B_2$**；
- 也就是 $w\left(\tau\right)$ 在左側 $\left[-B_1, 0\right]$ 較窄、上升較陡，在右側 $\left[0, B_2\right]$ 較寬、下降較緩。

### 5.1 推導反轉窗函數與積分上下限

[▶ 28:53](https://youtu.be/mu3-I8paJGM?t=1733) 將 $w\left(\tau\right)$ 代入 STFT 定義式：

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} x\left(\tau\right)\, w\left(t - \tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

固定觀測時刻 $t$，將橫軸視為積分變數 $\tau$，逐點確認 $w\left(t - \tau\right)$ 的位置（`TFW_Write1.pdf` p. 76）：

1. **頂點位置**：自變數 $t - \tau = 0 \implies \tau = t$。
2. **對應原左端點 $-B_1$**：令 $t - \tau = -B_1 \implies \tau = t + B_1$（翻轉後落在 $\tau = t$ 的**右側**）。
3. **對應原右端點 $+B_2$**：令 $t - \tau = B_2 \implies \tau = t - B_2$（翻轉後落在 $\tau = t$ 的**左側**）。

換言之，由於變數為 $t - \tau$（對 $\tau$ 取負號再平移 $t$），$w\left(t - \tau\right)$ 其實是將 $w\left(\tau\right)$ **左右翻轉**後移到中心 $\tau = t$：

$$
-B_1 \le t - \tau \le B_2 \quad\Longleftrightarrow\quad t - B_2 \le \tau \le t + B_1
$$

因此，STFT 的有效積分範圍成為：

$$
X\left(t, f\right) = \int_{t - B_2}^{t + B_1} x\left(\tau\right)\, w\left(t - \tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

> ⚠️ 逐字稿缺字：[▶ 32:01](https://youtu.be/mu3-I8paJGM?t=1921) 原字幕將「$t - B_2$ 到 $t + B_1$」聽成「$t - B_1$ 一直到 $t + B_1$」，[▶ 33:06](https://youtu.be/mu3-I8paJGM?t=1986) 又將上限聽成「$T - B_1$」；筆跡檔 `TFW_Write1.pdf` p. 76 與老師緊接著在 [▶ 33:38](https://youtu.be/mu3-I8paJGM?t=2018) 的敘述皆明確為「從 $t - B_2$ 積分到 $t + B_1$」。

### 5.2 過去資訊、未來資訊與時間延遲的即時應用權衡

[▶ 33:38](https://youtu.be/mu3-I8paJGM?t=2018) 觀察上述積分區間 $\left[t - B_2, t + B_1\right]$ 相對於當前時刻 $t$ 的物理意義（老師舉例：設今天 $t$ 是 9 月 27 日）：

- **$\tau < t$（即 $\left[t - B_2, t\right]$，例如 9 月 26 日）**：屬於**過去資訊（past information）**，當下已經取得、隨時可用。
- **$\tau > t$（即 $\left[t, t + B_1\right]$，例如 9 月 28 日）**：屬於**未來資訊（future information）**，在時刻 $t$ 尚未發生！

由此得到關鍵結論（[▶ 35:13](https://youtu.be/mu3-I8paJGM?t=2113)）：

1. **$B_1$ 直接決定即時分析的時間延遲（time delay）**：
   - 要算出時刻 $t$ 的時頻結果 $X\left(t, f\right)$，必須用到直至 $\tau = t + B_1$ 的訊號值。
   - 就算電腦運算速度無限快，也必須等到真實時間走到 **$t + B_1$**，才能蒐集齊所有輸入資料並完成計算。
   - 若 $B_1 = 1\text{ s}$，系統就整整延遲 $1\text{ s}$；若 $B_1 = 2\text{ s}$，就延遲 $2\text{ s}$；若縮小為 $B_1 = 0.1\text{ s}$，延遲便縮短為 $0.1\text{ s}$。

2. **安全相關的即時處理（real-time processing）應用**（`TFW2.pdf` p. 76，[▶ 36:16](https://youtu.be/mu3-I8paJGM?t=2176)）：
   - **地震波分析（seismic wave analysis）**：遠方海底測站偵測到地震波後，須立刻分析並發布預警通知避難，幾乎不容許延遲。
   - **碰撞偵測（collision detection）**：需即時判斷異常衝擊並觸發保護處置。
   - 這類應用都要求 $B_1$ **越小越好**，以盡量壓低對未來資訊的依賴。

3. **為何不能把整個窗（包含 $B_2$）一起縮到很小？**（[▶ 38:50](https://youtu.be/mu3-I8paJGM?t=2330)）：
   - 依測不準原理，若窗的總寬度太小，**頻域解析度會嚴重惡化**，導致頻率分辨不清。
   - **折衷之道**：將未來側 $B_1$ 設得很小（降低即時延遲），同時把**過去側 $B_2$ 拉大**（多利用已經收到的歷史訊號），使整體窗寬 $B_1 + B_2$ 維持足夠大，兼顧「低延遲即時反應」與「夠好的頻率解析度」。

> 【講義補充】`TFW2.pdf` p. 77 另有「動腦思考：(1) Are there other ways to choose the mask of the STFT? (2) Which mask is better?（沒有一定的答案）」，本集課堂未逐字停頓講解，直接進入 II-F 節。

---

## 6. Spectrogram（時頻譜）

[▶ 40:00](https://youtu.be/mu3-I8paJGM?t=2400)

對應講義 `TFW2.pdf` p. 78（`TFW_Write1.pdf` p. 78）。

### 定義

將短時傅立葉轉換（STFT）取**絕對值平方（squared magnitude）**，即稱為 **Spectrogram（時頻譜）**：

$$
SP_x\left(t, f\right) = \left|X\left(t, f\right)\right|^2 = \left|\int_{-\infty}^{\infty} w\left(t - \tau\right) e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau\right|^2
$$

> ⚠️ 逐字稿缺字：[▶ 40:32](https://youtu.be/mu3-I8paJGM?t=2432)–[▶ 42:38](https://youtu.be/mu3-I8paJGM?t=2558) whisper 將「絕對值平方」聽成「之類的質疑／絕對質疑反」，並將「spectrogram」聽成「special program／spatial graph／special point／spatial plane」；依 `TFW2.pdf` p. 78 確認定義為 STFT 的絕對值平方 $\left|X\left(t, f\right)\right|^2$。

### 與 Spectrum 的類比與物理意義

- 【講義補充】**對照傅立葉轉換**（`TFW2.pdf` p. 78）：
  - **Spectrum（頻譜）** $=$ 傅立葉轉換的絕對值平方 $\left|X\left(f\right)\right|^2$；
  - **Spectrogram（時頻譜）** $=$ STFT 的絕對值平方 $\left|X\left(t, f\right)\right|^2$。
- **為何直接丟棄相位（phase）？**（[▶ 41:38](https://youtu.be/mu3-I8paJGM?t=2498)）：做 STFT 分析時，我們通常高度關心各瞬時頻率的**振幅／能量分布**，對**相位**較不重視。取絕對值平方正好把相位拿掉，直接反映時頻能量分布。

【口頭】[▶ 40:32](https://youtu.be/mu3-I8paJGM?t=2432) **業界實務與面試故事**：在許多工程領域與文獻中，「spectrogram」一詞出現的頻率甚至比「STFT」還高、更有名，但兩者**本質上幾乎是完全相同的東西**（僅差一個絕對值平方）。老師分享曾有修過本課程的同學，去公司應徵訊號處理相關職務時，面試官問「什麼是 spectrogram？」竟然當場愣住答不出來，非常可惜——務必把這個名詞與 STFT 連結記牢。

（[▶ 42:38](https://youtu.be/mu3-I8paJGM?t=2558) 老師開始銜接下一章「以高斯函數作為窗函數的 STFT——Gabor Transform」，錄影於轉場句結束，後續內容接第 06 集。）

---

## 7. 一頁速查表

### Rec-STFT 兩大特例與解析度權衡（`TFW2.pdf` pp. 68, 71–72）

| 特例／參數 | Rec-STFT 結果 | 關鍵一步／解析度結論 |
|---|---|---|
| $x\left(t\right) = \delta\left(t\right)$ | $X\left(t, f\right) = 1$（$\left|t\right| < B$），其餘為 $0$ | 理想為 $t=0$ 縱線 $\implies$ **$B$ 越小**，時間解析度越好 |
| $x\left(t\right) = 1$ | $X\left(t, f\right) = 2B\,\mathrm{sinc}\!\left(2Bf\right) e^{-j 2\pi f t}$ | 零點在 $f = \dfrac{n}{2B}$，主瓣寬 $\dfrac{1}{B}$ $\implies$ **$B$ 越大**，頻率解析度越好 |
| 測不準原理 | $B \downarrow \implies \text{時解析}\uparrow,\ \text{頻解析}\downarrow$；反之亦然 | 單一次數學轉換無法同時精準量測時域與頻域特性 |

### 常見 STFT 窗函數與頻譜特性比較（`TFW2.pdf` pp. 75–76；`TFW_Write1.pdf` pp. 75–76）

| 窗函數 | 時域定義 $w\left(t\right)$ | 頻域特性／推導關鍵一步 | 旁瓣與實務定位 |
|---|---|---|---|
| Rectangular（矩形窗） | $\mathrm{rect}\!\left(\dfrac{t}{2B}\right)$（$\left|t\right| \le B$） | $\xrightarrow{\text{FT}} 2B\,\mathrm{sinc}\!\left(2Bf\right)$ | 運算最快，但 $\mathrm{sinc}$ 振盪造成明顯旁瓣（回影） |
| Triangular（三角窗） | $\Lambda\!\left(\dfrac{t}{2B}\right) = \dfrac{1}{2B}\,\mathrm{rect} * \mathrm{rect}$（$\left|t\right| \le 2B$） | $\xrightarrow{\text{FT}} 2B\,\mathrm{sinc}^2\!\left(2Bf\right)$ | 小於 $1$ 的旁瓣平方後大幅縮小（如 $1:0.2 \to 1:0.04$） |
| Gaussian（高斯窗） | $\exp\!\left(-\pi\sigma t^2\right)$ | 方波自卷積無窮多次（CLT）；$\xrightarrow{\text{FT}} \dfrac{1}{\sqrt{\sigma}}\exp\!\left(-\pi\dfrac{f^2}{\sigma}\right)$ | **完全無旁瓣**；對應 **Gabor Transform**；理論支撐無窮大 |
| Hanning（漢寧窗） | $0.5 + 0.5\cos\!\left(\dfrac{\pi t}{B}\right)$（$\left|t\right| \le B$） | 近似鐘形、$\left|t\right| > B$ 嚴格為 $0$、離散頻域僅 $0, \pm\dfrac{1}{2B}$ 三點非零 | 高斯窗的工程簡化替代，運算較省 |
| Hamming（漢明窗） | $0.54 + 0.46\cos\!\left(\dfrac{\pi t}{B}\right)$（$\left|t\right| \le B$） | Hanning 修正版，邊界 $w\left(\pm B\right) = 0.08$ | 性質與 Hanning 相近 |
| Asymmetric（非對稱窗） | 支撐 $\left[-B_1, B_2\right]$，$0 < B_1 < B_2$ | 翻轉 $w\left(t - \tau\right)$ 得積分區間 $\left[t - B_2, t + B_1\right]$ | 破壞偶對稱；小 $B_1$ 壓低即時延遲，大 $B_2$ 保住頻率解析度 |

### Spectrogram 定義（`TFW2.pdf` p. 78）

| 名稱 | 公式 | 關鍵意義 |
|---|---|---|
| Spectrogram | $SP_x\left(t, f\right) = \left|X\left(t, f\right)\right|^2 = \left|\displaystyle\int_{-\infty}^{\infty} w\left(t - \tau\right) e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau\right|^2$ | 類比 Spectrum $= \left|X\left(f\right)\right|^2$；去除相位、專注能量分布；本質等同 STFT |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 高斯窗 STFT（Gabor Transform）與零旁瓣性質 | 第 06 集起 Ch. III（`TFW3.pdf`）系統推導 Gabor Transform 定義、近似截斷、性質與反轉換 |
| 測不準原理（時域與頻域解析度權衡） | Ch. III（`TFW3.pdf`）以數學嚴格證明高斯函數恰達測不準原理下界（最小時頻乘積） |
| Rec-STFT 運算最快、Hanning／Gaussian 窗的計算量差異 | Ch. IV（`TFW4.pdf`）STFT 與 Gabor Transform 的數位實作與快速演算法複雜度分析 |
| STFT 受測不準原理限制、時頻解析度受窗寬牽制 | Ch. V–VI（`TFW5–6.pdf`）引入無窗函數的 Wigner Distribution Function（WDF）與 Cohen's Class 以突破解析度瓶頸 |
| 矩形窗與小波轉換運算量對照 | Ch. XII–XIV（`TFW12–14.pdf`）小波轉換與多解析度分析（隨頻率自動調整窗寬） |

---

## 附：本集一句話總結

> **STFT 受測不準原理制約而無法同時擁有極致的時間與頻率解析度；透過將矩形窗升級為三角窗、高斯窗（Gabor Transform）或 Hanning／Hamming 窗可大幅壓抑 $\mathrm{sinc}$ 造成的旁瓣，改採非對稱窗則能在維持頻率解析度下壓低即時處理延遲 $B_1$，而取絕對值平方即為業界習稱的 Spectrogram。**

---

## ⚠️ 待確認清單

1. [▶ 09:49](https://youtu.be/mu3-I8paJGM?t=589) 逐字稿在說明 rec-STFT 是運算量最少的時頻分析方法時，出現「如果我們不考慮想互轉換的話」；依課程脈絡推測原話應為「小波轉換」（離散小波轉換複雜度較低），待回聽原音確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/27-2 錄影逐字稿（whisper large-v3-turbo，43:01）與講義 `TFW2.pdf`、`TFW_Write1.pdf` 整理。*
