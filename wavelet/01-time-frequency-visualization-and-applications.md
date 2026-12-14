---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 1
lecture: 9/20-1（第二週第一節）
date: 9/20
video: https://youtu.be/CvH7iFAnbKk
notes: 講義 `TFW1.pdf`（I. Introduction）pp. 19–21, 25–26, 28–30（筆跡檔 `TFW_Write1.pdf` pp. 29–30）；`TFW2.pdf` 附錄三 pp. 79–80
---

# 第 1 集 · 9/20-1：時頻圖視覺化、瞬時頻率與時頻分析三大應用 [▶ 影片](https://youtu.be/CvH7iFAnbKk)

← 上一集：無 ｜ [總目錄](PROGRESS.md) ｜ 下一集：[02](02-tfa-families-and-wavelet-motivation.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 1 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（42:44，whisper large-v3-turbo）＋ 講義 `TFW1.pdf` pp. 19–21, 25–26, 28–30、`TFW_Write1.pdf` pp. 29–30、`TFW2.pdf` pp. 79–80
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／時評分析／食品分析」，「傅立葉轉換」聽成「複裂轉換／副業轉換／複裂轉化」，「取樣」聽成「取暗／渠量」，「頻寬（bandwidth）」聽成「平方／頻繁／頻緩／Denrich」，「$\Delta_t$」聽成「data t／βT／θT／nataG」，「cutoff frequency」聽成「顆頭幅的frequency／河頭浮水滾系／咳頭腐蜜蜜／科統許可」，「time / frequency domain」聽成「胎斗面／Tite Domain／Frigrid Domain」，「2-dimensional / 1-dimensional」聽成「複賴媒學／圖短媒學／圖展美學／關短媒學」，「aliasing effect」聽成「Edit Affair」，「convolution」聽成「扛入群旋徑／Compolution／擴入訊」，「phase」聽成「face」，「rectangular function」聽成「Lentangular / Retangial function」，「DC」聽成「DP」，「MATLAB」聽成「Malab／MateLab／Veleven」，「都卜勒效應」聽成「物流效應」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集是本播放清單的第 1 部（實際為第二週 9/20 第一節，承接第一週未錄影的時頻分析導論）：先介紹如何用**二維灰階圖與 MATLAB 指令**呈現時頻分析結果，再透過**瞬時頻率**說明為何自然界絕大多數訊號都非頻率恆定，最後從**取樣定理（面積定理與適應性取樣）、時間縮放不變性、調變頻寬動態利用、時變濾波器設計**展示時頻分析如何全面升級傳統傅立葉轉換的頻譜應用。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場回顧與學習態度](#1-開場回顧與學習態度)
- [2. 時頻圖的二維表示與 MATLAB 灰階繪圖技巧](#2-時頻圖的二維表示與-matlab-灰階繪圖技巧)
- [3. 瞬時頻率與「頻率恆定」訊號的罕見性](#3-瞬時頻率與頻率恆定訊號的罕見性)
- [4. 傅立葉轉換兩大應用與時頻分析的取代範圍](#4-傅立葉轉換兩大應用與時頻分析的取代範圍)
- [5. 應用一：取樣定理的時頻觀點——取樣點數 = 時頻分布面積](#5-應用一取樣定理的時頻觀點取樣點數--時頻分布面積)
  - [5.1 例題一：分段餘弦音樂訊號（990 點）](#51-例題一分段餘弦音樂訊號990-點)
  - [5.2 一般化取樣定理（面積定理）的推導](#52-一般化取樣定理面積定理的推導)
  - [5.3 例題二：線性 Chirp 訊號（19,200 點）](#53-例題二線性-chirp-訊號19200-點)
- [6. 適應性取樣（Adaptive Sampling）](#6-適應性取樣adaptive-sampling)
  - [6.1 例題一改採分段取樣間隔（990 → 812 點）](#61-例題一改採分段取樣間隔990--812-點)
  - [6.2 例題二改採每秒調整一次（19,200 → 15,600 點）與實務取捨](#62-例題二改採每秒調整一次19200--15600-點與實務取捨)
- [7. 課堂思考題：時間縮放（Scaling）對取樣點數有沒有影響？](#7-課堂思考題時間縮放scaling對取樣點數有沒有影響)
- [8. 應用二：調變與頻寬的動態利用](#8-應用二調變與頻寬的動態利用)
- [9. 應用三：時變濾波器設計](#9-應用三時變濾波器設計)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼比現行新版 `TFW1.pdf` 少約 3 頁（課堂報的 p. 16、22、26 對應新版 `TFW1.pdf` p. 19、25、29；課堂說的「附錄二」對應新版 `TFW2.pdf` 附錄三 pp. 79–80）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場回顧與研究所學習態度 | [▶ 00:00](https://youtu.be/CvH7iFAnbKk?t=0) | `TFW1.pdf` p. 19（回顧） |
| 時頻圖二維灰階表示與 MATLAB 繪圖指令 | [▶ 02:18](https://youtu.be/CvH7iFAnbKk?t=138) | `TFW1.pdf` p. 19、`TFW2.pdf` 附錄三 pp. 79–80 |
| 瞬時頻率與頻率恆定訊號的嚴格條件 | [▶ 05:45](https://youtu.be/CvH7iFAnbKk?t=345) | `TFW1.pdf` pp. 20–21, 26 |
| 傅立葉轉換兩大應用與時頻分析定位 | [▶ 09:45](https://youtu.be/CvH7iFAnbKk?t=585) | `TFW1.pdf` p. 28 |
| 取樣定理的面積觀點與兩道例題 | [▶ 11:15](https://youtu.be/CvH7iFAnbKk?t=675) | `TFW1.pdf` pp. 19, 25, 29；`TFW_Write1.pdf` p. 29 |
| 適應性取樣（減少取樣點數） | [▶ 20:50](https://youtu.be/CvH7iFAnbKk?t=1250) | `TFW1.pdf` p. 30 Q2 |
| 時間縮放對取樣點數的影響 | [▶ 31:20](https://youtu.be/CvH7iFAnbKk?t=1880) | `TFW1.pdf` p. 30 Q1；`TFW_Write1.pdf` p. 30 |
| 應用二：調變與頻寬的動態利用 | [▶ 36:10](https://youtu.be/CvH7iFAnbKk?t=2170) | `TFW1.pdf` p. 28（延伸講解） |
| 應用三：時變低通濾波器濾除白雜訊 | [▶ 40:00](https://youtu.be/CvH7iFAnbKk?t=2400) | `TFW1.pdf` p. 28（延伸講解） |

---

## 1. 開場回顧與學習態度

[▶ 00:00](https://youtu.be/CvH7iFAnbKk?t=0)

【課堂討論】影片一開始承接上週（第一週）對分段音樂訊號的提問：同學回答訊號在 $0\text{–}0.5\text{ s}$ 出現 $220\text{ Hz}$、$0.5\text{–}1\text{ s}$ 出現 $330\text{ Hz}$、$1\text{ s}$ 之後出現 $262\text{ Hz}$，老師記下同學學號加分。

> ⚠️ 待確認：[▶ 00:00](https://youtu.be/CvH7iFAnbKk?t=0) 開頭 `00:00–00:50` 學生離麥克風較遠，whisper 出現多語亂碼（僅可辨識 220、0.5 秒、1 秒、330、262 Hz 等數字），無法還原學生的完整問答原句。

【口頭】[▶ 00:53](https://youtu.be/CvH7iFAnbKk?t=53) 老師說明課堂發言不論答對或答錯都能加分，目的是鼓勵大家在課堂上跟著思考。上了研究所之後，不應再像小學到大學那樣靠考試約束自己唸書——將來到業界或學術界都不會有人用考試逼你進修——而是要主動理解每個數學工具背後的**物理意義**，以及「為什麼工程與訊號處理上需要它」。

---

## 2. 時頻圖的二維表示與 MATLAB 灰階繪圖技巧

[▶ 02:18](https://youtu.be/CvH7iFAnbKk?t=138)

與一維（1-dimensional）的傅立葉轉換（Fourier transform, FT）不同，時頻分析（time-frequency analysis）的輸出 $X\left(t, f\right)$ 是一個**二維（2-dimensional）**函數：

- **一維函數**：橫軸放自變數（時間 $t$ 或頻率 $f$），縱軸直接畫數值大小。
- **二維時頻分布**：橫軸是時間 $t$，縱軸是頻率 $f$，兩個座標軸都已被自變數佔用，因此本課程習慣用**灰階亮度（gray level）**來表示 $\left|X\left(t, f\right)\right|$ 的大小——**越接近白色代表振幅越大，越接近黑色代表振幅越小**。

### MATLAB 繪製時頻灰階圖（`TFW2.pdf` 附錄三 pp. 79–80）

[▶ 03:30](https://youtu.be/CvH7iFAnbKk?t=210) 假設二維矩陣 `y` 是時頻分析的計算結果，對應的時間軸與頻率軸向量分別為 `t`、`f`：

```matlab
image(t, f, abs(y) / max(max(abs(y))) * C)   % C 為縮放常數，老師習慣取 C = 400
colormap(gray(256))                          % 以 256 階灰階顯示
set(gca, 'Ydir', 'normal')                   % 修正 y 軸方向（避免上下顛倒）
```

各步驟的實務理由：

1. **為何縮放常數 $C$ 取 $400$ 而非 $255$？**
   - 灰階影像的亮度上限為 $255$（`gray(256)` 對應 $0\text{–}255$），將 $\left|y\right|$ 除以全域最大值 $\max\left|y\right|$ 正規化（normalize）後，照理應乘以 $255$。
   - 但實務上只乘 $255$ 時，時頻圖中除了最強的峰值外，其餘區域會顯得偏暗。因為看時頻圖的核心目的是辨識「在每個時間點上，哪些頻率有成分」，老師習慣刻意調大為 $C \approx 400$（超過 $255$ 的部分飽和為純白），讓訊號軌跡更清楚。
2. **為何一定要加 `set(gca, 'Ydir', 'normal')`？**
   - MATLAB 的 `image` 預設採用影像座標（左上角為原點、縱軸由上往下遞增）。若不加這一行，頻率軸會上下顛倒（例如上方變成 $-400\text{ Hz}$、下方變成 $+400\text{ Hz}$）。
3. **軸標籤、字體與計時指令**（[▶ 05:01](https://youtu.be/CvH7iFAnbKk?t=301)，`TFW2.pdf` p. 80）：
   - `set(gca, 'Fontsize', 12)`、`xlabel(...)`、`ylabel(...)`、`title(...)` 用於調整字體大小與座標軸標註。
   - `tic` 與 `toc` 像按下／讀取碼錶，可用來測量程式執行時間。

> 【講義補充】`TFW2.pdf` p. 79 亦列出以 `mesh` 畫立體圖的方式（但較不清楚且耗時），p. 80 提醒第一次執行程式因含編譯時間會偏慢，第二次以後的 `tic`/`toc` 較準確；pp. 81–82（附錄四）另附 Python `matplotlib` 的等效寫法（`plt.imshow(y, cmap='gray', origin='lower')`），本集課堂未講。

---

## 3. 瞬時頻率與「頻率恆定」訊號的罕見性

[▶ 05:45](https://youtu.be/CvH7iFAnbKk?t=345)

自然界絕大多數訊號的**瞬時頻率（instantaneous frequency）**都會隨時間改變（`TFW1.pdf` p. 20），包括音樂、語音、機器噪音、動物叫聲、都卜勒效應（Doppler effect）、地震波、雷達波、光波。

### 連矩形函數（Rectangular Function）的頻率也是時變的

[▶ 06:05](https://youtu.be/CvH7iFAnbKk?t=365) 雖然工程數學教過矩形函數（`TFW1.pdf` p. 26：$x_1\left(t\right) = 1$ for $\left|t\right| \le 6$，其餘為 $0$）的傅立葉轉換是 $\mathrm{sinc}$ 函數，但 $\mathrm{sinc}$ 函數無法指出各頻率出現在哪個時刻。從時頻分析來看：

- 在矩形函數的**左右兩個邊緣**（跳變處），集中了大量**高頻成分**；
- 在邊緣以外的平坦區間，幾乎只有**直流成分（DC term，$f = 0$）**。

### 瞬時頻率公式與「頻率恆定訊號」的嚴苛條件

[▶ 07:36](https://youtu.be/CvH7iFAnbKk?t=456) 依上週定義（`TFW1.pdf` p. 21），若訊號在 $t_0$ 附近可寫成複指數（或三角函數）的線性組合：

$$
x\left(t\right) = \sum_{k=1}^{N} a_k \exp\!\left(j\,\phi_k\left(t\right)\right)
$$

則第 $k$ 個成分在 $t_0$ 處的**瞬時頻率**為相位（phase）$\phi_k\left(t\right)$ 的導數除以 $2\pi$：

$$
f_k\left(t_0\right) = \frac{\phi_k'\left(t_0\right)}{2\pi} \quad\text{（以赫茲 Hz 表示）}
$$

（若以角頻率 angular frequency 表示，則為 $\omega_k\left(t_0\right) = \phi_k'\left(t_0\right)$。）

由此檢驗一個餘弦訊號 $\cos\!\left(2\pi f_0 t + \phi\right)$：

- 若相位 $\phi\left(t\right) = 2\pi f_0 t + \phi$ 是**一次多項式**，微分後除以 $2\pi$ 得常數 $f_0$，頻率不隨時間改變。
- 若相位是**二次、三次或更高次多項式**（例如 chirp 訊號的二次相位），微分後仍含 $t$，不再是常數，瞬時頻率必然隨時間變動。

因此，真正滿足「瞬時頻率完全不隨時間改變」的訊號少之又少（鳳毛麟角），必須同時符合三個嚴苛條件：
1. 形態必須是單一三角函數（$\cos$、$\sin$）或少數幾個三角函數的線性組合；
2. 相位必須是一次多項式；
3. 頻率 $f_0$ 從 $t = -\infty$ 到 $t = +\infty$ 始終固定不變。

只要像例題一的音樂訊號那樣，在不同時段切換 $f_0$（$220 \to 330 \to 262\text{ Hz}$），就已經屬於時變頻率訊號，必須靠時頻分析才能精準刻畫。

---

## 4. 傅立葉轉換兩大應用與時頻分析的取代範圍

[▶ 09:45](https://youtu.be/CvH7iFAnbKk?t=585)

回顧大學以來學過的傅立葉轉換應用，歸納起來只有兩大類（`TFW1.pdf` p. 28）：

1. **卷積（convolution）計算**：利用「時域卷積＝頻域相乘」加速運算。這一類**較難**用時頻分析取代。
2. **頻譜分析（spectrum analysis）相關應用**：只要應用與訊號的頻譜或頻寬有關，幾乎都可以用時頻分析取代傳統傅立葉轉換，使系統變成**適應性（adaptive）**，包括：
   - 調變（modulation）與解調（demodulation）
   - 多工（multiplexing）
   - 濾波器設計（filter design）
   - 資料壓縮（data compression）
   - 訊號分析（signal analysis）與辨識（signal identification）
   - 取樣（sampling）

接下來本集依序以**取樣、調變、濾波器設計**三個核心例子，具體展示時頻分析如何帶來效能提升。

---

## 5. 應用一：取樣定理的時頻觀點——取樣點數 = 時頻分布面積

[▶ 11:15](https://youtu.be/CvH7iFAnbKk?t=675)

傳統《信號與系統》的**取樣定理（sampling theorem）**：把類比訊號每隔取樣間隔 $\Delta_t$ 取樣一次，若訊號的頻寬（bandwidth，最高正頻率）為 $B$，則為了不發生**混疊效應（aliasing effect）**並能完整重建原訊號，取樣間隔必須滿足：

$$
\Delta_t \le \frac{1}{2B}
$$

### 5.1 例題一：分段餘弦音樂訊號（990 點）

[▶ 11:55](https://youtu.be/CvH7iFAnbKk?t=715) 考慮講義 `TFW1.pdf` p. 19（課堂報舊版 p. 16）總長 $T = 1.5\text{ s}$ 的音樂訊號：

$$
x\left(t\right) = \begin{cases}
\cos\!\left(440\pi t\right), & 0 \le t < 0.5 \quad \left(f = 220\text{ Hz}\right), \\
\cos\!\left(660\pi t\right), & 0.5 \le t < 1 \quad \left(f = 330\text{ Hz}\right), \\
\cos\!\left(524\pi t\right), & 1 \le t \le 1.5 \quad \left(f = 262\text{ Hz}\right).
\end{cases}
$$

【課堂討論】依傳統取樣定理：
1. 訊號全域最大頻率為 $B = 330\text{ Hz}$，故取樣間隔必須滿足：
   $$
   \Delta_t \le \frac{1}{2 \times 330} = \frac{1}{660}\text{ s}
   $$
2. 意即每秒至少取 $660$ 點；總長度 $1.5\text{ s}$ 所需的最少取樣點數為：
   $$
   N \ge 660 \times 1.5 = 990\text{ 點}
   $$

[▶ 14:47](https://youtu.be/CvH7iFAnbKk?t=887) **幾何意義**：在時頻圖上畫一個能包住整個訊號的（金黃色）外接矩形——時間寬度為 $t \in \left[0, 1.5\right]$（寬 $1.5$），頻率高度為 $f \in \left[-330, 330\right]$（高 $660$）。這個矩形的面積剛好就是：

$$
\text{Area} = 1.5 \times 660 = 990
$$

正好等於所需的最少取樣點數！

### 5.2 一般化取樣定理（面積定理）的推導

[▶ 16:28](https://youtu.be/CvH7iFAnbKk?t=988) 對應講義 `TFW1.pdf` p. 29（課堂報舊版 p. 26）與筆跡檔 `TFW_Write1.pdf` p. 29。

假設一個訊號在時域與頻域的支撐集（supporting）分別為：
1. 時域：$x\left(t\right)$ 集中在 $t_1 \le t \le t_1 + T$（其餘區域 $x\left(t\right) \approx 0$），故**時間寬度為 $T$**；
2. 頻域：$X\left(f\right)$ 集中在 $-B \le f \le B$（其餘區域 $X\left(f\right) \approx 0$），故**總頻率寬度為 $F = 2B$**。

由傳統取樣定理 $\Delta_t \le \dfrac{1}{F}$（其中 $F = 2B$），整個時長 $T$ 所需的取樣點數 $N$ 滿足：

$$
N = \frac{T}{\Delta_t} \ge T \cdot F = 2BT
$$

而 $T \cdot F$ 正是此訊號在時頻平面上所佔矩形區域的面積。因此得到時頻分析觀點下的重要結論：

> **重要定理（取樣定理的時頻面積版）**：一個訊號所需要的**取樣點數下限**，等於它在時頻平面上**時頻分布的面積**。

### 5.3 例題二：線性 Chirp 訊號（19,200 點）

[▶ 18:34](https://youtu.be/CvH7iFAnbKk?t=1114) 考慮講義 `TFW1.pdf` pp. 23, 25（課堂報舊版 p. 22 左圖），模擬物體從高空落下時因都卜勒效應產生的線性 chirp 訊號：

$$
x\left(t\right) = 0.5 \cos\!\left(6400\pi t - 600\pi t^2\right), \qquad t \in \left[0, 3\right]
$$

先由相位 $\phi\left(t\right) = 6400\pi t - 600\pi t^2$ 算其瞬時頻率：

$$
f_{\text{inst}}\left(t\right) = \frac{\phi'\left(t\right)}{2\pi} = \frac{6400\pi - 1200\pi t}{2\pi} = 3200 - 600t\text{ (Hz)}
$$

在 $t \in \left[0, 3\right]$ 上，瞬時頻率從 $3200\text{ Hz}$ 線性下降至 $1400\text{ Hz}$。

【課堂討論】若用單一外接矩形包住它的時頻分布：
- 高度：$f \in \left[-3200, 3200\right]$，總高 $F = 6400\text{ Hz}$；
- 寬度：$t \in \left[0, 3\right]$，總寬 $T = 3\text{ s}$；
- 傳統取樣至少需要：
  $$
  N \ge 6400 \times 3 = 19{,}200\text{ 點}
  $$

---

## 6. 適應性取樣（Adaptive Sampling）

[▶ 20:50](https://youtu.be/CvH7iFAnbKk?t=1250)

傳統取樣之所以浪費點數，是因為它假設整個時間軸都要遷就「全域最大頻率 $B$」。但從時頻圖可見，訊號的最大頻寬其實是隨時間變化的函數 $B\left(t\right)$！因此我們可以把取樣條件改寫成**時變版本**：

$$
\Delta_t\left(t\right) \le \frac{1}{2 B\left(t\right)}
$$

這就是利用時頻分析進行**適應性訊號處理（adaptive signal processing）**的典型思路（`TFW1.pdf` p. 30 Q2）。

### 6.1 例題一改採分段取樣間隔（990 → 812 點）

[▶ 21:58](https://youtu.be/CvH7iFAnbKk?t=1318) 對例題一的音樂訊號，依三段時間各自的最大頻率調整 $\Delta_t$：

| 時段 | 最大頻率 $B_i$ | 雙邊頻寬 $F_i = 2B_i$ | 允許的取樣間隔 $\Delta_{t,i}$ | 該段最少點數 $F_i \cdot \Delta T_i$ |
|---|---|---|---|---|
| $0 \le t < 0.5\text{ s}$ | $220\text{ Hz}$ | $440\text{ Hz}$ | $\Delta_{t,1} \le \dfrac{1}{440}\text{ s}$ | $440 \times 0.5 = 220$ |
| $0.5 \le t < 1\text{ s}$ | $330\text{ Hz}$ | $660\text{ Hz}$ | $\Delta_{t,2} \le \dfrac{1}{660}\text{ s}$ | $660 \times 0.5 = 330$ |
| $1 \le t \le 1.5\text{ s}$ | $262\text{ Hz}$ | $524\text{ Hz}$ | $\Delta_{t,3} \le \dfrac{1}{524}\text{ s}$ | $524 \times 0.5 = 262$ |

> ⚠️ 逐字稿缺字：[▶ 25:30](https://youtu.be/CvH7iFAnbKk?t=1530) 原字幕誤記「0.5 秒到 1 秒之間的話，它最大頻率到 2622」，應為 $330\text{ Hz}$（緊接著 [▶ 26:40](https://youtu.be/CvH7iFAnbKk?t=1600) 老師明確算出 $440 \times 0.5 + 660 \times 0.5 + 524 \times 0.5 = 812$）。

【課堂討論】幾何上，原本包住訊號的金黃色大矩形（面積 $990$）縮小成貼合三段頻寬的階梯狀藍色區域，總取樣點數降為：

$$
N_{\text{adaptive}} = 440 \times 0.5 + 660 \times 0.5 + 524 \times 0.5 = 220 + 330 + 262 = 812\text{ 點}
$$

只需額外多存 $3$ 個數值（紀錄這三段各自的 $\Delta_t$），就能從 $990$ 點省下 $178$ 點。

### 6.2 例題二改採每秒調整一次（19,200 → 15,600 點）與實務取捨

[▶ 27:45](https://youtu.be/CvH7iFAnbKk?t=1665) 對例題二的 chirp 訊號（$f_{\text{inst}}\left(t\right) = 3200 - 600t$）：

- **為何不「每個瞬間都動態改 $\Delta_t$」？**【口頭】[▶ 29:54](https://youtu.be/CvH7iFAnbKk?t=1794) 理論上連續變動 $\Delta_t$ 面積最小，但實務上必須額外存下每個時刻的 $\Delta_t$ 值，反而造成巨大的額外儲存開銷，得不償失。
- **折衷做法**：每隔 $1\text{ s}$ 才調整一次 $\Delta_t$，在每個 $1\text{ s}$ 區間內取該區間的最大頻率：
  - $t \in \left[0, 1\right]$：$f_{\max} = f\left(0\right) = 3200\text{ Hz} \implies \Delta_t \le \dfrac{1}{6400}\text{ s} \implies 6400 \times 1 = 6400$ 點；
  - $t \in \left[1, 2\right]$：$f_{\max} = f\left(1\right) = 2600\text{ Hz} \implies \Delta_t \le \dfrac{1}{5200}\text{ s} \implies 5200 \times 1 = 5200$ 點；
  - $t \in \left[2, 3\right]$：$f_{\max} = f\left(2\right) = 2000\text{ Hz} \implies \Delta_t \le \dfrac{1}{4000}\text{ s} \implies 4000 \times 1 = 4000$ 點。

【課堂討論】總點數由 $19{,}200$ 點降至：

$$
N_{\text{adaptive}} = 6400 \times 1 + 5200 \times 1 + 4000 \times 1 = 15{,}600\text{ 點}
$$

---

## 7. 課堂思考題：時間縮放（Scaling）對取樣點數有沒有影響？

[▶ 31:20](https://youtu.be/CvH7iFAnbKk?t=1880)

對應講義 `TFW1.pdf` p. 30 Q1 與筆跡檔 `TFW_Write1.pdf` p. 30。

**問題**：假設訊號 $s\left(t\right)$ 原本需要 $1000$ 個取樣點。如果嫌點數太多，把訊號在時間軸上壓縮一半變成 $s\left(2t\right)$（一般化為 $s\left(\sigma t\right)$），所需要的取樣點數會減少嗎？

**結論**：**完全沒有影響（No effect）！**

【課堂討論】**推導與物理直覺**：

1. **傅立葉轉換的縮放性質（scaling property）**（`TFW_Write1.pdf` p. 30）：
   $$
   g\left(t\right) \xrightarrow{\text{FT}} G\left(f\right) \quad\Longrightarrow\quad g\left(\sigma t\right) \xrightarrow{\text{FT}} \frac{1}{\left|\sigma\right|} G\!\left(\frac{f}{\sigma}\right)
   $$
2. **時域與頻域反向伸縮**（假設 $\sigma > 1$）：
   - **時域**：訊號寬度壓縮為原來的 $\dfrac{1}{\sigma}$ 倍（例如 $\sigma = 2$ 時，$T \to \dfrac{T}{2}$）。
   - **物理直覺**：訊號被壓得更窄，代表波形在更短時間內完成同樣的變化，變化速率變快，因此頻率必定拉高。
   - **頻域**：由 $G\!\left(f/\sigma\right)$ 可知，頻譜寬度擴張為原來的 $\sigma$ 倍（例如 $\sigma = 2$ 時，$F \to 2F$）。
   > ⚠️ 逐字稿缺字：[▶ 33:43](https://youtu.be/CvH7iFAnbKk?t=2023) 原字幕在 $\sigma > 1$ 處誤記「在 time domain 的寬度的確是變寬」，應為「變窄」（前後文 [▶ 34:14](https://youtu.be/CvH7iFAnbKk?t=2054) 與 [▶ 34:50](https://youtu.be/CvH7iFAnbKk?t=2090) 老師皆明確說明時域變窄為 $1/\sigma$ 倍、頻域變寬為 $\sigma$ 倍）。
3. **時頻面積不變**：
   $$
   \text{Area}' = \left(\frac{T}{\sigma}\right) \cdot \left(\sigma F\right) = T F = \text{Area}
   $$
   面積一模一樣，故所需的最少取樣點數維持 $1000$ 點不變。反之若 $\sigma < 1$（拉寬時間），頻寬按比例變窄，面積同樣不變。

---

## 8. 應用二：調變與頻寬的動態利用

[▶ 36:10](https://youtu.be/CvH7iFAnbKk?t=2170)

【口頭】傳統廣播電台做調變（modulation）與頻分多工（multiplexing）時，因為人耳可聽見的最高頻率約為 $20\text{ kHz}$：

- 若同時考慮正負頻率，每個電台必須固定分配 $40\text{ kHz}$ 頻寬；
- 即使採用**單邊帶調變（single sideband, SSB）**只傳正頻率，每個電台也必須固定分配 $20\text{ kHz}$ 頻寬，以確保相鄰電台互不干擾。

但從時頻分析來看，這種固定配置非常浪費：
- 上週語音 demo 已顯示，頻率到了 $3\text{ kHz}$ 就已經相當刺耳；
- 一般人類說話的基頻很少超過 $2\text{ kHz}$，即使放聲尖叫也很難超過 $3\text{ kHz}$；超過 $3\text{ kHz}$ 的聲音通常是機器聲、鳥鳴／生物聲，或是週期訊號的倍頻（諧波）成分。

因此，如果系統不要求嚴格即時（real-time）或能動態排程，就可以用時頻分析監測各時段的實際頻寬：
- 只有在某個瞬間真的出現刺耳高頻時，才臨時配置到 $20\text{ kHz}$；
- 平常輕聲講話時只配給 $2\text{–}3\text{ kHz}$，把空出來的頻段動態用來傳輸其他電台訊號或其他資料，大幅提升頻譜利用率。

---

## 9. 應用三：時變濾波器設計

[▶ 40:00](https://youtu.be/CvH7iFAnbKk?t=2400)

【口頭】傳統濾波器設計常假設「低頻是訊號、高頻是雜訊」，但通訊原理中的**白雜訊（white noise）**其實均勻分布在所有頻率（從 $0$ 到 $\infty$，或 $-\infty$ 到 $+\infty$），連訊號頻帶內部也有白雜訊。

以例題一的音樂訊號（$220\text{ Hz} \to 330\text{ Hz} \to 262\text{ Hz}$）加上白雜訊為例：

- **傳統低通濾波器（low-pass filter）**：因為訊號最高頻率達 $330\text{ Hz}$，截止頻率（cutoff frequency）只能固定設在 $f_c = 330\text{ Hz}$。這雖能濾掉 $\left|f\right| > 330\text{ Hz}$ 的白雜訊，但 $0\text{–}330\text{ Hz}$ 之間的白雜訊在整個 $1.5\text{ s}$ 內都會被保留下來。
- **時變低通濾波器（time-varying low-pass filter）**：配合時頻分析，將截止頻率設成隨時間變動的函數 $f_c\left(t\right)$：
  - $0 \le t < 0.5\text{ s}$：設 $f_c = 220\text{ Hz}$，把原本會殘留的 $220\text{–}330\text{ Hz}$ 白雜訊一併濾除；
  - $0.5 \le t < 1\text{ s}$：設 $f_c = 330\text{ Hz}$；
  - $1 \le t \le 1.5\text{ s}$：設 $f_c = 262\text{ Hz}$，把 $262\text{–}330\text{ Hz}$ 的白雜訊一併濾除。

這說明只要善用時頻分析，不論是取樣、調變還是濾波器設計，都能從「靜態、遷就最壞情況」升級為「隨時間動態調整」的更高效能處理。

（[▶ 42:30](https://youtu.be/CvH7iFAnbKk?t=2550) 老師宣布下課休息 10 分鐘，本集結束。）

---

## 10. 一頁速查表

### 核心定義與公式

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 瞬時頻率（`TFW1.pdf` p. 21） | $x\left(t\right) = \sum a_k e^{j\phi_k\left(t\right)} \implies f_k\left(t\right) = \dfrac{\phi_k'\left(t\right)}{2\pi}$ | 相位為一次多項式 $\iff$ 頻率恆定；二次以上（如 chirp）$\implies$ 頻率隨時間變化 |
| 傳統取樣定理 | $\Delta_t \le \dfrac{1}{2B} = \dfrac{1}{F}$ | 避免 aliasing effect；全域固定遷就最高頻率 $B$ |
| 取樣面積定理（`TFW1.pdf` p. 29） | $N = \dfrac{T}{\Delta_t} \ge T F = 2BT$ | 時域寬 $T$、雙邊頻寬 $F=2B$ $\implies$ 最少取樣點數 $=$ 時頻分布面積 |
| 適應性取樣（`TFW1.pdf` p. 30） | $\Delta_t\left(t\right) \le \dfrac{1}{2B\left(t\right)}$ | 用分段或時變頻寬取代外接矩形；實務需權衡儲存 $\Delta_t$ 的額外開銷 |
| 時間縮放不變性（`TFW1.pdf` p. 30） | $g\left(\sigma t\right) \xrightarrow{\text{FT}} \dfrac{1}{\left|\sigma\right|} G\!\left(\dfrac{f}{\sigma}\right)$ | 時寬 $\times \dfrac{1}{\sigma}$、頻寬 $\times \sigma$ $\implies$ 時頻面積 $\left(\dfrac{T}{\sigma}\right)\left(\sigma F\right) = TF$ 不變，取樣點數無影響 |

### MATLAB 時頻灰階繪圖速查（`TFW2.pdf` pp. 79–80）

| 指令 | 作用 |
|---|---|
| `image(t, f, abs(y)/max(max(abs(y)))*400)` | 正規化後放大（$C \approx 400 > 255$ 讓弱成分更清晰）並畫 2D 圖 |
| `colormap(gray(256))` | 轉為 256 階灰階（越白振幅越大、越黑越小） |
| `set(gca, 'Ydir', 'normal')` | 修正 `image` 預設的縱軸上下顛倒 |
| `tic` / `toc` | 量測程式執行時間（第二次執行起較準確） |

### 本集三大應用對比

| 應用 | 傳統傅立葉做法 | 時頻分析適應性做法 | 本集數值範例 |
|---|---|---|---|
| 取樣 | 全程固定 $\Delta_t \le \dfrac{1}{2B_{\max}}$ | 依時段調整 $\Delta_t\left(t\right) \le \dfrac{1}{2B\left(t\right)}$ | 音樂 $990 \to 812$ 點；Chirp $19{,}200 \to 15{,}600$ 點 |
| 調變／多工 | 每電台固定配 $20\text{ kHz}$（SSB） | 依語音實際瞬時頻寬（多 $< 3\text{ kHz}$）動態重用空頻段 | 20 kHz vs. 2–3 kHz |
| 濾波器設計 | 固定 $f_c = B_{\max}$ 低通，帶內白雜訊殘留 | 時變截止頻率 $f_c\left(t\right)$ 緊貼訊號頻寬 | $f_c = 330\text{ Hz} \to 220 / 330 / 262\text{ Hz}$ |

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 2D 時頻圖灰階繪圖與 `tic`/`toc` | Ch. II–IV（`TFW2–4.pdf`）實作 STFT、Gabor Transform 與比較快速演算法運算速度 |
| 時頻面積不變性（時間縮放 $T/\sigma \times \sigma F$） | Ch. VIII（`TFW8.pdf`）時頻平面上的幾何變換（位移、縮放、旋轉、錯切與分數傅立葉轉換 FRFT） |
| 時變濾波器與適應性濾波 | Ch. IX（`TFW9.pdf`）利用時頻分析與 FRFT 進行訊號分離與濾波器設計 |
| 適應性取樣與調變多工 | Ch. X（`TFW10.pdf`）時頻分析於調變、多工、取樣與資料壓縮的系統化討論 |

---

## 附：本集一句話總結

> **自然界絕大多數訊號的瞬時頻率都隨時間變化，因此將訊號展開到二維時頻平面後，最小取樣點數就等於時頻分布面積（且在時間縮放時守恆），讓取樣、調變與濾波器設計都能從固定最壞配置升級為隨時間動態調整的適應性處理。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/CvH7iFAnbKk?t=0) 開頭 `00:00–00:50` 學生課堂回答離麥克風過遠，whisper 出現多語亂碼（僅聽出 220、330、262 Hz 與 0.5 s / 1 s 等數字），待若需完整還原學生原話時再直接回聽原影片確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/20-1 錄影逐字稿（whisper large-v3-turbo，42:44）與講義 `TFW1.pdf`、`TFW_Write1.pdf`、`TFW2.pdf` 整理。*
