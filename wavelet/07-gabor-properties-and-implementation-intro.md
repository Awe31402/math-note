---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 7
lecture: 10/4-1（第四週第一節）
date: 10/4
video: https://youtu.be/NqBqZ0ZqIWY
notes: 講義 `TFW3.pdf`（III. Gabor Transform）pp. 94–104（筆跡檔 `TFW_Write2.pdf` pp. 94–104）；前情回顧 `TFW1.pdf` p. 19、`TFW2.pdf` p. 68、`TFW3.pdf` pp. 83–93；銜接 `TFW4.pdf`（IV. Implementation）導論
---

# 第 7 集 · 10/4-1：Gabor Transform 模擬範例、性質、縮放版本與第四章實作導論 [▶ 影片](https://youtu.be/NqBqZ0ZqIWY)

← 上一集：[06](06-gabor-transform-and-uncertainty-principle.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[08](08-stft-direct-implementation-and-sampling.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 7 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（46:24，whisper large-v3-turbo）＋ 講義 `TFW3.pdf` pp. 94–104（回顧 pp. 83–93）、`TFW_Write2.pdf` pp. 94–104、`TFW1.pdf` p. 19、`TFW2.pdf` p. 68
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Gabor transform」常聽成「Gaper / Gamer / GAP / Gabber / Gavin 存貨／存放／成功／隨風／存縫」，「short-time Fourier transform (STFT)」聽成「修泰伏利2存放／胸袋忽略／熱修態浮力的存縫」，「時頻分析」聽成「士兵分析／視頻分析／食品分析／實體分析」，「傅立葉轉換」聽成「伏利的轉換／複裂轉化／副業轉換／忽略轉換」，「rectangular window / function」聽成「Retangular / Lentangular / The Young / 倫丁甲／人跟 window／翻群」，「sinc function」聽成「Sync / 星合 / 性格翻群」，「convolution」聽成「考古學／Concruge／Compuch／卡姆勳／conclusion／Compute」，「sidelobe」聽成「腮肉粉／塞漏盆」，「Gaussian function」聽成「高四／高尸／高濕函數」，「standard deviation」聽成「Standard dbH / Expanded Dimension」，「測不準原理」聽成「側／遜／射／測誤組／測試原理」，「chirp」聽成「ChipFASH / CHOOP / 球的翻群」，「phase」聽成「FACE / 配色」，「amplitude」聽成「政府／ampitude／entertu」，「modulation」聽成「Mundulation」，「Dirac delta function」聽成「Delete Data / data function」，「time / frequency domain」聽成「PyDomain / Titelman / TileMate / Frigged / Fugger / Thuger domain」，「resolution」聽成「RESEN LUTH / 冷存錄取／倫時錄取／列車如許／認為神怒血」，「$\sigma$ (sigma)」聽成「十個碼／SIGR／細個碼／機格」，「exponential」聽成「evolentia / インポレンジェル / 以分領鉛 / Plinetian」，「積分」聽成「微分／幾分／晉氛／氣氛／晶分」，「MATLAB」聽成「MainLab」。以下正文一律依講義還原為正確術語，關鍵數值或專有名詞誤聽另行標註。

> 這一集完成第三章 **Gabor Transform** 的收尾並銜接第四章 **Implementation** 導論：先快速回顧為何高斯視窗能同時消除旁瓣（sidelobe）並達到海森堡測不準原理下限，接著透過**高斯訊號、Chirp 訊號與疊加訊號**的模擬圖展示 Gabor Transform 的對稱性與線性性質；再聚焦其核心性質——特別是對 $\delta\left(t\right)$ 與 $1$ 的**時頻完美對稱**；最後引入具可調參數 $\sigma$ 的**縮放蓋伯轉換（Scaled Gabor Transform）**，討論時頻解析度權衡、音樂與氣候訊號的實務參數選取與有限積分截斷近似，並以 1D 與 2D 運算量差異破題引入下一集的快速實作演算法。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 開場與上週回顧：為何選擇高斯視窗？](#1-開場與上週回顧為何選擇高斯視窗)
- [2. Gabor Transform 模擬範例（III-D）](#2-gabor-transform-模擬範例iii-d)
  - [2.1 範例一：高斯函數（Gabor Transform vs. Rec-STFT）](#21-範例一高斯函數gabor-transform-vs-rec-stft)
  - [2.2 範例二：Chirp 訊號 s(t) 與高斯調變 Chirp r(t)](#22-範例二chirp-訊號-st-與高斯調變-chirp-rt)
  - [2.3 範例三：疊加訊號 s(t) + r(t) 與線性性質](#23-範例三疊加訊號-st--rt-與線性性質)
- [3. Gabor Transform 的核心性質（III-E）](#3-gabor-transform-的核心性質iii-e)
  - [3.1 繼承自傅立葉轉換與 Rec-STFT 的性質](#31-繼承自傅立葉轉換與-rec-stft-的性質)
  - [3.2 特殊輸入 δ(t) 與 1：完美的時頻對稱性](#32-特殊輸入-δt-與-1完美的時頻對稱性)
- [4. 縮放蓋伯轉換（Scaled Gabor Transform，III-F）](#4-縮放蓋伯轉換scaled-gabor-transformiii-f)
  - [4.1 定義、測不準原理下限與能量正規化因子](#41-定義測不準原理下限與能量正規化因子)
  - [4.2 參數 σ 對時頻解析度的權衡](#42-參數-σ-對時頻解析度的權衡)
  - [4.3 實務選取 σ 與單位轉換：音樂訊號 vs. 氣候訊號](#43-實務選取-σ-與單位轉換音樂訊號-vs-氣候訊號)
  - [4.4 有限積分區間近似](#44-有限積分區間近似)
- [5. 第四章導論：為何需要時頻分析的快速演算法？](#5-第四章導論為何需要時頻分析的快速演算法)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的講義頁碼比現行新版 `TFW3.pdf` 少 12 頁（課堂口頭報的 p. 82、84、85、86–89 依序對應新版 `TFW3.pdf` p. 94、96、97、98–101）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 開場提醒與上週回顧（高斯視窗、無旁瓣、測不準原理下限） | [▶ 00:00](https://youtu.be/NqBqZ0ZqIWY?t=0) | `TFW3.pdf` pp. 83–93, 95（回顧） |
| III-D 模擬範例：高斯訊號、Chirp 訊號 $s\left(t\right)$ 與 $r\left(t\right)$、疊加與線性性質 | [▶ 06:38](https://youtu.be/NqBqZ0ZqIWY?t=398) | `TFW3.pdf` pp. 94–97；`TFW_Write2.pdf` pp. 94–97 |
| III-E Gabor Transform 性質（位移、調變、線性、能量守恆與特殊輸入 $\delta\left(t\right), 1$） | [▶ 19:32](https://youtu.be/NqBqZ0ZqIWY?t=1172) | `TFW3.pdf` pp. 98–101；`TFW_Write2.pdf` pp. 98–99；`TFW2.pdf` p. 68 |
| III-F 縮放蓋伯轉換（定義、$\sigma$ 權衡、實務選取、有限積分近似） | [▶ 25:43](https://youtu.be/NqBqZ0ZqIWY?t=1543) | `TFW3.pdf` pp. 86, 102–104；`TFW_Write2.pdf` p. 102；`TFW1.pdf` p. 19 |
| 第四章導論：時頻分析的運算量瓶頸與快速演算法動機 | [▶ 42:48](https://youtu.be/NqBqZ0ZqIWY?t=2568) | 銜接 `TFW4.pdf`（IV. Implementation） |

---

## 1. 開場與上週回顧：為何選擇高斯視窗？

[▶ 00:00](https://youtu.be/NqBqZ0ZqIWY?t=0)

【口頭】影片開頭承接課前行政提醒，老師鼓勵同學上網查資料並踴躍參與課程 tutorial（⚠️ 逐字稿缺字：原字幕誤聽為「讀頭流」）的編寫，隨後正式回顧上週進入的第三章 **Gabor Transform（蓋伯轉換）**（`TFW3.pdf` pp. 83–93）。

### Gabor Transform 在 STFT 中的定位

[▶ 00:30](https://youtu.be/NqBqZ0ZqIWY?t=30) Gabor Transform 由 Dennis Gabor 於 **1946 年**提出，是時頻分析最早發展的理論之一。雖然許多文獻直接把 Gabor Transform 稱為**短時距傅立葉轉換（Short-Time Fourier Transform, STFT）**，但嚴格來說，Gabor Transform 只是眾多 STFT 定義中的一個特例（`TFW3.pdf` pp. 84–85）：

- 一般 STFT 的架構是「將輸入訊號乘上某個視窗函數（window function），再做傅立葉轉換（Fourier transform, FT）」，視窗有各種選擇：
  1. **矩形視窗（Rectangular window）**（[▶ 01:02](https://youtu.be/NqBqZ0ZqIWY?t=62)）：視窗內為 $1$、視窗外為 $0$，運算速度最快。但時域乘以矩形函數，等價於在頻域沿 $f$ 軸與 $\mathrm{sinc}$ 函數做**卷積（convolution）**，因而產生大量**旁瓣／尾影（sidelobe）**。
  2. **三角視窗（Triangular window）**（[▶ 02:02](https://youtu.be/NqBqZ0ZqIWY?t=122)）：可視為矩形函數與自己做卷積，頻域對應 $\mathrm{sinc}^2$；平方後大者更大、小者更小，旁瓣問題大幅減輕。
  3. **高斯視窗（Gaussian window）**（[▶ 02:20](https://youtu.be/NqBqZ0ZqIWY?t=140)）：矩形函數與自己做**無限多次卷積**的極限就是高斯函數。

### 高斯視窗的兩大核心優勢

【課堂討論】[▶ 02:34](https://youtu.be/NqBqZ0ZqIWY?t=154) 老師提問：「高斯函數的傅立葉轉換是什麼？」同學回答：**還是高斯函數**——高斯函數是傅立葉轉換的**特徵函數（eigenfunction）**。由此衍生出使用高斯函數當視窗的兩個關鍵優點：

1. **完全沒有旁瓣（Sidelobe）問題**（[▶ 03:04](https://youtu.be/NqBqZ0ZqIWY?t=184)）：
   - 頻域是沿著 $f$ 軸與高斯函數做卷積；因為高斯函數只有唯一一個**局部極大值（local maximum）**（⚠️ 逐字稿缺字：原字幕聽成「ロコメ斯マ」），單調向兩側衰減，所以卷積後頂多略微擴散，絕不會產生多餘的震盪旁瓣。
   - 對照分段餘弦訊號（`TFW3.pdf` p. 95：$x\left(t\right) = \cos\left(2\pi t\right)$ for $t < 10$、$\cos\left(6\pi t\right)$ for $10 \le t < 20$、$\cos\left(4\pi t\right)$ for $t \ge 20$，瞬時頻率依序為 $1 \to 3 \to 2\text{ Hz}$），改用 Gabor Transform 後原本 Rec-STFT 旁邊一條條的旁瓣完全消失。
2. **恰好達到海森堡測不準原理（Heisenberg's Uncertainty Principle）的下限**（[▶ 04:06](https://youtu.be/NqBqZ0ZqIWY?t=246)，`TFW3.pdf` pp. 89–93）：
   - 希望時域與頻域解析度都好，就需要視窗在時域與頻域的寬度同時盡量窄（時域窄才能鎖定局部時刻，頻域窄才能減少卷積帶來的擴散）。
   - 但受限於測不準原理，若以標準差（standard deviation）$\sigma_t, \sigma_f$ 衡量函數在時域與頻域的寬度，任何函數都必須滿足：
     $$
     \sigma_t \sigma_f \ge \frac{1}{4\pi}
     $$
     不可能在兩域同時無限窄（例如 $\delta\left(t\right)$ 在時域極窄，但在頻域寬度無限大）。
   - 而高斯函數 $x\left(t\right) = e^{-\pi t^2}$ 經上週證明，其時域與頻域標準差恰好均為：
     $$
     \sigma_t = \sigma_f = \frac{1}{\sqrt{4\pi}} \quad\Longrightarrow\quad \sigma_t \sigma_f = \frac{1}{4\pi}
     $$
     （⚠️ 逐字稿缺字：[▶ 06:08](https://youtu.be/NqBqZ0ZqIWY?t=368) 原字幕將「根號 $4\pi$ 分之一」誤聽成「根號 10%」，依 `TFW3.pdf` p. 93 修正為 $\frac{1}{\sqrt{4\pi}}$。）正因高斯函數達到理論下限，Gabor Transform 能在時頻兩域同時取得相對最佳的解析度。

---

## 2. Gabor Transform 模擬範例（III-D）

[▶ 06:38](https://youtu.be/NqBqZ0ZqIWY?t=398)

本節對應講義 `TFW3.pdf` pp. 94–97（課堂口頭報舊版頁碼 pp. 82–85）與筆跡檔 `TFW_Write2.pdf` pp. 94–97。標準 Gabor Transform 定義為：

$$
G_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau
$$

### 2.1 範例一：高斯函數（Gabor Transform vs. Rec-STFT）

[▶ 06:45](https://youtu.be/NqBqZ0ZqIWY?t=405) 考慮待分析訊號本身也是高斯函數 $x\left(t\right) = e^{-\pi t^2}$（`TFW3.pdf` p. 94，課堂口頭報舊版 p. 82），比較兩種轉換的時頻圖：

| 轉換方法 | 時頻圖外觀（`TFW3.pdf` p. 94） | 橫縱軸對調（旋轉 $90^\circ$）後 | 物理意義判讀 |
|---|---|---|---|
| **Gabor Transform**（左圖） | 完美**圓對稱**亮斑，集中於原點 $\left(0, 0\right)$ | 圖案**完全一模一樣** | 真實反映高斯函數作為 FT 特徵函數，在時域與頻域性質完全對稱的事實 |
| **Rec-STFT**，$B = 0.5$（右圖） | 在視窗邊緣處出現「虛虛的」、往高頻（上下兩側）擴散的尾影與凹陷輪廓（見 `TFW_Write2.pdf` p. 94 紅筆標示） | 圖案**不再一致**（不對稱） | 矩形視窗破壞了原本訊號的時頻對稱性 |

結論：雖然 Gabor Transform 的運算時間會比 Rec-STFT 略多一點，但它能更精準、真實地反映訊號本身的時頻特性。

（[▶ 09:30](https://youtu.be/NqBqZ0ZqIWY?t=570) 老師簡短帶過先前已展示過的分段餘弦 $1 \to 3 \to 2\text{ Hz}$ 範例 `TFW3.pdf` p. 95，隨即進入下一組範例。）

### 2.2 範例二：Chirp 訊號 s(t) 與高斯調變 Chirp r(t)

[▶ 09:42](https://youtu.be/NqBqZ0ZqIWY?t=582) 對應 `TFW3.pdf` p. 96（課堂口頭報舊版 p. 84）與 `TFW_Write2.pdf` p. 96，講義左右兩側各展示一個訊號的 Gabor Transform：

【課堂討論】[▶ 09:48](https://youtu.be/NqBqZ0ZqIWY?t=588) 老師問：「相位（phase）為二次多項式的訊號叫什麼函數？」同學答：**Chirp function（啁啾函數）**。

【口頭】[▶ 10:18](https://youtu.be/NqBqZ0ZqIWY?t=618) 老師提到這是希望同學記一輩子的基本常識：曾有一位畢業多年在業界工作的學長，大學和研究所的課幾乎都忘光了，唯獨還記得 chirp（因為英文原意就是「鳥叫聲」，覺得鳥叫聲居然會出現在訊號處理課裡印象太深）。老師同時補充，右側訊號 $r\left(t\right)$ 是 chirp 再乘上一個高斯包絡，後續講到**壓縮感知（compressive sensing）**（`TFW7.pdf`）時會提到，這種形式正是所謂的**四參數原子（four-parameter atom，亦即 chirplet）**（⚠️ 逐字稿缺字：[▶ 10:49](https://youtu.be/NqBqZ0ZqIWY?t=649) 原字幕誤聽為「四個參數的 A 等」與「堪徽執行」，依 `TFW7.pdf` 還原）。

#### 左圖訊號 $s\left(t\right)$：有限區間線性 Chirp

$$
s\left(t\right) = \begin{cases}
\exp\!\left(j\dfrac{t^2}{10} - j 3t\right), & -9 \le t \le 1, \\
0, & \text{otherwise.}
\end{cases}
$$

【課堂討論】[▶ 11:21](https://youtu.be/NqBqZ0ZqIWY?t=681) 老師請同學算出 $s\left(t\right)$ 的瞬時頻率（並強調「**相位微分再除以 $2\pi$**」是希望同學永遠記得的公式）：

1. 抽出相位 $\phi_s\left(t\right) = \dfrac{t^2}{10} - 3t$；
2. 對 $t$ 微分得 $\phi_s'\left(t\right) = \dfrac{2t}{10} - 3 = \dfrac{t}{5} - 3$；
3. 除以 $2\pi$ 得瞬時頻率：
   $$
   f_s\left(t\right) = \frac{\phi_s'\left(t\right)}{2\pi} = \frac{t}{10\pi} - \frac{3}{2\pi}
   $$
4. **代數檢驗時頻圖位置**（[▶ 13:39](https://youtu.be/NqBqZ0ZqIWY?t=819)）：
   - 估算常數：$10\pi \approx 31.4 \approx 30$，$\dfrac{3}{2\pi} \approx 0.48 \approx 0.5$。
   - 在左端點 $t = -9$：$f_s\left(-9\right) = \dfrac{-9}{10\pi} - \dfrac{3}{2\pi} \approx -0.29 - 0.48 \approx -0.76 \approx -0.8\text{ Hz}$。
   - 在右端點 $t = 1$：$f_s\left(1\right) = \dfrac{1}{10\pi} - \dfrac{3}{2\pi} \approx 0.03 - 0.48 \approx -0.45 \approx -0.5\text{ Hz}$。
   - 對照時頻圖：在 $t \in \left[-9, 1\right]$ 之間確為一條從約 $-0.8\text{ Hz}$ 微幅斜向上升至約 $-0.5\text{ Hz}$ 的亮帶。雖然受限於測不準原理，亮帶在頻率方向仍有一定寬度（解析度有限），但已能清楚看出瞬時頻率隨時間緩慢上升的趨勢。

#### 右圖訊號 $r\left(t\right)$：高斯包絡調變的 Chirp

$$
r\left(t\right) = \exp\!\left(j\frac{t^2}{2} + j 6t\right) \exp\!\left[-\frac{\left(t - 4\right)^2}{10}\right]
$$

[▶ 14:43](https://youtu.be/NqBqZ0ZqIWY?t=883) 老師特別提醒：後方的實數高斯項 $\exp\!\left[-\left(t - 4\right)^2 / 10\right]$ 代表的是**振幅包絡（amplitude）**——在 $t = 4$ 處振幅最大、往兩側逐漸衰減——計算瞬時頻率時不需管這個實數包絡，只看前方複指數的相位即可。

【課堂討論】[▶ 15:14](https://youtu.be/NqBqZ0ZqIWY?t=914) 同學計算 $r\left(t\right)$ 的瞬時頻率（對照 `TFW_Write2.pdf` p. 96 板書）：

1. 抽出相位 $\phi_r\left(t\right) = \dfrac{t^2}{2} + 6t$；
2. 微分得 $\phi_r'\left(t\right) = t + 6$（⚠️ 逐字稿缺字：[▶ 15:46](https://youtu.be/NqBqZ0ZqIWY?t=946) 原字幕誤將「$t + 6$」聽成「$t$ 加 $36$」，依 `TFW_Write2.pdf` p. 96 板書與後續算式還原）；
3. 除以 $2\pi$ 得瞬時頻率：
   $$
   f_r\left(t\right) = \frac{\phi_r'\left(t\right)}{2\pi} = \frac{t + 6}{2\pi} = \frac{t}{2\pi} + \frac{3}{\pi}
   $$
4. **代數檢驗時頻圖位置**（[▶ 16:22](https://youtu.be/NqBqZ0ZqIWY?t=982)）：
   - 在 $t = 0$：$f_r\left(0\right) = \dfrac{3}{\pi} \approx 0.95 \approx 1\text{ Hz}$（⚠️ 逐字稿缺字：[▶ 16:30](https://youtu.be/NqBqZ0ZqIWY?t=990) 字幕緊接著誤記為「$3$ 除以 $2\pi$ 是 $1$ 左右，所以 $t=1$ 瞬時頻率為 $1$」，實為前一句所說 $t = 0$ 時 $3/\pi \approx 1\text{ Hz}$）。
   - 在 $t = 5$：$f_r\left(5\right) = \dfrac{5}{2\pi} + \dfrac{3}{\pi} \approx 0.80 + 0.95 \approx 1.75 \approx 1.8\text{ Hz}$。
   - 對照時頻圖：能量集中在高斯包絡中心 $t = 4$ 附近，且呈明顯往右上傾斜的橢圓亮帶，瞬時頻率隨時間線性增加。

### 2.3 範例三：疊加訊號 s(t) + r(t) 與線性性質

[▶ 17:15](https://youtu.be/NqBqZ0ZqIWY?t=1035) 講義 `TFW3.pdf` p. 97（課堂口頭報舊版 p. 85）展示 $s\left(t\right) + r\left(t\right)$ 的 Gabor Transform，結果恰好就是前頁 $s\left(t\right)$ 與 $r\left(t\right)$ 兩張時頻圖的直接疊加。

這是因為 **STFT 與傅立葉轉換一樣，都是線性運算（linear operation）**：若輸入為線性組合 $z\left(\tau\right) = \alpha x\left(\tau\right) + \beta y\left(\tau\right)$，其輸出必滿足

$$
G_z\left(t, f\right) = \alpha G_x\left(t, f\right) + \beta G_y\left(t, f\right)
$$

[▶ 18:28](https://youtu.be/NqBqZ0ZqIWY?t=1108) **通用線性判斷準則**：只要對單一輸入訊號 $x\left(\tau\right)$ 乘上任意核函數（kernel）$K\left(t, f, \tau\right)$ 再做積分：

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} K\left(t, f, \tau\right) x\left(\tau\right)\,d\tau
$$

不論視窗 $w\left(t - \tau\right)$ 選矩形函數、三角函數或高斯函數，這類積分轉換**一律都是線性運算**。（這也預告了之後進入非線性轉換——例如 Wigner Distribution Function——時會產生「交叉項 cross term」的對比。）

---

## 3. Gabor Transform 的核心性質（III-E）

[▶ 19:32](https://youtu.be/NqBqZ0ZqIWY?t=1172)

講義 `TFW3.pdf` pp. 98–101（課堂口頭報舊版 pp. 86–89）列出 Gabor Transform 的八項性質。老師不逐條細證，而是歸納出**兩大重點**。

### 3.1 繼承自傅立葉轉換與 Rec-STFT 的性質

[▶ 19:45](https://youtu.be/NqBqZ0ZqIWY?t=1185) 因為 Gabor Transform 本質上就是傅立葉轉換多乘一個高斯視窗，所以傅立葉轉換與 Rec-STFT 擁有的許多經典性質，在 Gabor Transform 中幾乎全部保留：

| 性質（`TFW3.pdf` pp. 98, 101） | 數學敘述 | 幾何／物理意義 |
|---|---|---|
| **(2) 位移性質（Shifting property）** | 若 $y\left(t\right) = x\left(t - t_0\right)$，則 $G_y\left(t, f\right) = G_x\left(t - t_0, f\right) e^{-j 2\pi f t_0}$ | 時域平移 $t_0$ $\implies$ 時頻圖沿**橫軸（$t$ 軸）**平移 $t_0$（僅多一不影響振幅的相位因子） |
| **(3) 調變性質（Modulation property）** | 若 $y\left(t\right) = x\left(t\right) e^{j 2\pi f_0 t}$，則 $G_y\left(t, f\right) = G_x\left(t, f - f_0\right)$ | 時域乘上一次相位複指數 $\implies$ 時頻圖沿**縱軸（$f$ 軸）**平移 $f_0$ |
| **同時位移與調變** | 若 $y\left(t\right) = x\left(t - t_0\right) e^{j 2\pi f_0 t}$ | 時頻圖同時沿橫軸與縱軸平移 |
| **(6) 線性性質（Linearity property）** | $z = \alpha x + \beta y \implies G_z = \alpha G_x + \beta G_y$ | 滿足疊加原理，無交叉項干擾 |
| **(8) 能量總和／廣義能量守恆（Energy sum property）** | $\displaystyle \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} G_x\left(t, f\right) G_y^*\left(t, f\right)\,df\,dt = \int_{-\infty}^{\infty} x\left(\tau\right) y^*\left(\tau\right)\,d\tau$ | 取 $y = x$ 即為能量守恆（Parseval 類定理）* |

> *註（正規化常數補充）：依 `TFW3.pdf` p. 98 未正規化定義 $G_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau$，因為 $\int_{-\infty}^{\infty} e^{-2\pi\left(\tau - t\right)^2}\,dt = \frac{1}{\sqrt{2}}$，嚴格而言 `TFW3.pdf` p. 101 式 (8) 右側係數為 $1$ 的形式對應的是 `TFW3.pdf` p. 83 的能量正規化版本 $G_{x,2}\left(t, f\right) = 2^{1/4} G_x\left(t, f\right)$；若用未正規化版本，右側會差一個常數倍數 $\frac{1}{\sqrt{2}}$。

> 【講義補充】`TFW3.pdf` pp. 98, 100–101 尚列有 **(1) Integration property**（特別是 $k = 1$ 時的訊號重建公式 $\int_{-\infty}^{\infty} G_x\left(t, f\right) e^{j 2\pi t f}\,df = x\left(t\right)$）、**(5) Power decayed property** 與 **(7) Power integration property**，本集課堂未展開細講。

### 3.2 特殊輸入 δ(t) 與 1：完美的時頻對稱性

[▶ 22:08](https://youtu.be/NqBqZ0ZqIWY?t=1328) 這是本節老師特別強調的第二個重點（`TFW3.pdf` p. 99、`TFW_Write2.pdf` p. 99）。我們知道脈衝函數 $\delta\left(t\right)$ 與常數函數 $1$ 互為傅立葉轉換對（FT pair）：

$$
\delta\left(t\right) \xleftrightarrow{\text{FT}} 1
$$

#### 先看 Rec-STFT 的不對稱缺點（回顧 `TFW2.pdf` p. 68）

- 當 $x\left(\tau\right) = \delta\left(\tau\right)$：
  $$
  X\left(t, f\right) = \begin{cases} 1, & -B < t < B, \\ 0, & \text{otherwise.} \end{cases}
  $$
  沿 $t$ 軸是**矩形函數**分布。
- 當 $x\left(\tau\right) = 1$：
  $$
  X\left(t, f\right) = 2B\,\mathrm{sinc}\left(2Bf\right) e^{-j 2\pi f t}
  $$
  沿 $f$ 軸是 **$\mathrm{sinc}$ 函數**分布（在 $f = 0$ 處最大，向兩側震盪衰減）。

雖然 $\delta\left(t\right)$ 與 $1$ 互為傅立葉轉換對，但在 Rec-STFT 下兩者的時頻圖形態完全不同（一為矩形、一為 $\mathrm{sinc}$），無法呈現時頻對稱性。

#### 改用 Gabor Transform 的完整推導與結果（`TFW_Write2.pdf` p. 99）

**(a) 當 $x\left(\tau\right) = \delta\left(\tau\right)$**：利用 Dirac delta 函數的篩選性質（sifting property，僅取 $\tau = 0$ 處的函數值）：

$$
G_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} \delta\left(\tau\right)\,d\tau = \left. e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} \right|_{\tau = 0} = e^{-\pi t^2}
$$

**(b) 當 $x\left(\tau\right) = 1$**：依筆跡檔 `TFW_Write2.pdf` p. 99 展開平方並套用高斯積分公式 $\displaystyle \int_{-\infty}^{\infty} e^{-a\tau^2 - b\tau}\,d\tau = \sqrt{\frac{\pi}{a}}\,e^{b^2 / \left(4a\right)}$（`TFW3.pdf` p. 88）：

$$
\begin{aligned}
G_x\left(t, f\right) &= \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau}\,d\tau \\
&= e^{-\pi t^2} \int_{-\infty}^{\infty} e^{-\pi \tau^2 + 2\pi t \tau - j 2\pi f \tau}\,d\tau \\
&= e^{-\pi t^2} \int_{-\infty}^{\infty} e^{-\pi \tau^2 - \left(j 2\pi f - 2\pi t\right)\tau}\,d\tau
\end{aligned}
$$

取 $a = \pi$、$b = j 2\pi f - 2\pi t$，計算 $b^2 = \left(j 2\pi f - 2\pi t\right)^2 = -4\pi^2 f^2 - j 8\pi^2 f t + 4\pi^2 t^2$，代入公式：

$$
\begin{aligned}
G_x\left(t, f\right) &= e^{-\pi t^2} \sqrt{\frac{\pi}{\pi}} \exp\!\left(\frac{-4\pi^2 f^2 - j 8\pi^2 f t + 4\pi^2 t^2}{4\pi}\right) \\
&= e^{-\pi t^2} \cdot e^{-\pi f^2 - j 2\pi f t + \pi t^2} \\
&= e^{-j 2\pi f t} e^{-\pi f^2}
\end{aligned}
$$

（若直接做變數變換 $u = \tau - t$ 並利用 $\mathcal{F}\!\left\{e^{-\pi u^2}\right\} = e^{-\pi f^2}$，亦立即可得 $e^{-j 2\pi f t} e^{-\pi f^2}$。）若只看振幅（不計相位項 $e^{-j 2\pi f t}$）：

$$
\left|G_x\left(t, f\right)\right| = e^{-\pi f^2}
$$

#### 幾何對比（[▶ 24:39](https://youtu.be/NqBqZ0ZqIWY?t=1479)）

- **$x\left(\tau\right) = \delta\left(\tau\right)$**：$\left|G_x\left(t, f\right)\right| = e^{-\pi t^2}$，是一條以縱軸 $t = 0$ 為中心、沿水平方向呈高斯衰減的**垂直亮帶**。
- **$x\left(\tau\right) = 1$**：$\left|G_x\left(t, f\right)\right| = e^{-\pi f^2}$，是一條以橫軸 $f = 0$ 為中心、沿垂直方向呈高斯衰減的**水平亮帶**。

兩張時頻圖皆為一模一樣的高斯分布條帶，只是**恰好旋轉了 $90^\circ$**！這再次證明 Gabor Transform 完整保留了訊號在時域與頻域之間的對稱性。

---

## 4. 縮放蓋伯轉換（Scaled Gabor Transform，III-F）

[▶ 25:43](https://youtu.be/NqBqZ0ZqIWY?t=1543)

本節對應講義 `TFW3.pdf` pp. 102–104 與筆跡檔 `TFW_Write2.pdf` p. 102。

### 4.1 定義、測不準原理下限與能量正規化因子

[▶ 26:14](https://youtu.be/NqBqZ0ZqIWY?t=1574) 標準 Gabor Transform 的視窗固定為 $e^{-\pi t^2}$。如果我們對這個高斯視窗做時間軸的**縮放（scaling）**，改成 $e^{-\sigma \pi t^2}$（例如 $e^{-2\pi t^2}$、$e^{-3\pi t^2}$ 或 $e^{-0.5\pi t^2}$、$e^{-0.1\pi t^2}$），它是否仍然滿足海森堡測不準原理的下限？

【課堂討論】[▶ 26:47](https://youtu.be/NqBqZ0ZqIWY?t=1607) 老師發問，同學答對：**是的！**因為根據傅立葉轉換的**縮放性質（scaling property）**，當函數在時域變窄（或變寬）時，頻域必然按倒數比例變寬（或變窄），因此兩域標準差的乘積仍維持定值 $\dfrac{1}{4\pi}$！

我們可直接用代數驗證：令縮放高斯視窗為 $w_0\left(t\right) = e^{-\sigma\pi t^2} = e^{-\pi\left(\sqrt{\sigma}\,t\right)^2}$（其中 $\sigma > 0$）。由傅立葉轉換縮放性質 $g\left(a t\right) \xrightarrow{\text{FT}} \frac{1}{\left|a\right|} G\!\left(\frac{f}{a}\right)$ 取 $a = \sqrt{\sigma}$：

$$
W_0\left(f\right) = \frac{1}{\sqrt{\sigma}} e^{-\pi\left(f/\sqrt{\sigma}\right)^2} = \frac{1}{\sqrt{\sigma}} e^{-\frac{\pi}{\sigma} f^2}
$$

因此其時域標準差縮為原來的 $\dfrac{1}{\sqrt{\sigma}}$ 倍、頻域標準差擴為原來的 $\sqrt{\sigma}$ 倍：

$$
\sigma_t = \frac{1}{\sqrt{4\pi\sigma}}, \qquad \sigma_f = \frac{\sqrt{\sigma}}{\sqrt{4\pi}} \quad\Longrightarrow\quad \sigma_t \sigma_f = \frac{1}{4\pi}
$$

對任意 $\sigma > 0$ 皆精準滿足測不準原理下限。

#### 縮放蓋伯轉換的定義（`TFW3.pdf` p. 102）

[▶ 27:54](https://youtu.be/NqBqZ0ZqIWY?t=1674) 引入正實數參數 $\sigma > 0$（希臘字母讀作 sigma），定義 **Scaled Gabor Transform**：

$$
G_x\left(t, f\right) = \sigma^{1/4} \int_{-\infty}^{\infty} e^{-\sigma\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau
$$

**為何積分外要乘上 $\sigma^{1/4} = \sqrt[4]{\sigma}$？**（[▶ 30:20](https://youtu.be/NqBqZ0ZqIWY?t=1820)）為了**能量守恆（能量平衡）**：
- 當 $\sigma$ 較大時，高斯視窗變窄，視窗本身的積分能量變小，因此外部需要乘上一個較大的係數 $\sigma^{1/4}$ 補償；反之 $\sigma$ 較小時，視窗變寬，外部乘上較小的係數 $\sigma^{1/4}$。
- 驗證視窗 $w\left(t\right) = \sigma^{1/4} e^{-\sigma\pi t^2}$ 的能量：
  $$
  \int_{-\infty}^{\infty} \left|\sigma^{1/4} e^{-\sigma\pi t^2}\right|^2 dt = \sqrt{\sigma} \int_{-\infty}^{\infty} e^{-2\sigma\pi t^2}\,dt = \sqrt{\sigma} \cdot \sqrt{\frac{\pi}{2\sigma\pi}} = \frac{1}{\sqrt{2}}
  $$
  結果與 $\sigma$ 無關（恆等於標準 $\sigma = 1$ 時的視窗能量）。

### 4.2 參數 σ 對時頻解析度的權衡

[▶ 29:15](https://youtu.be/NqBqZ0ZqIWY?t=1755) 參數 $\sigma$ 直接控制高斯視窗的衰減速率（decay rate）與寬度，進而決定時域與頻域解析度的消長（完全類比 Rec-STFT 中視窗半寬 $B$ 的反向作用）：

| 參數選擇 | 時域視窗 $e^{-\sigma\pi t^2}$ | 頻域視窗 $\propto e^{-\frac{\pi}{\sigma} f^2}$ | 時域解析度 | 頻域解析度 | 類比 Rec-STFT |
|---|---|---|---|---|---|
| **$\sigma$ 較大** | 衰減快 $\implies$ 視窗**窄**（narrow） | 較**寬**（卷積擴散大） | **較高（較好）** | **較低（較差）** | 較小的 $B$ |
| **$\sigma$ 較小** | 衰減慢 $\implies$ 視窗**寬**（wide） | 較**窄**（卷積擴散小） | **較低（較差）** | **較高（較好）** | 較大的 $B$ |

> 【講義補充】`TFW3.pdf` p. 103 附有高斯訊號 $e^{-\pi t^2}$ 在 $\sigma = 0.2$（水平扁橢圓：頻域窄而清晰、時域拉寬）與 $\sigma = 5$（垂直長橢圓：時域窄而清晰、頻域拉寬）的對比模擬圖，直觀呈現上述權衡。

### 4.3 實務選取 σ 與單位轉換：音樂訊號 vs. 氣候訊號

[▶ 33:06](https://youtu.be/NqBqZ0ZqIWY?t=1986) 既然時域解析度與頻域解析度「魚與熊掌不可兼得」，實務上該調大還是調小 $\sigma$？原則是**看分析訊號的物理性質與所使用的單位**（`TFW3.pdf` p. 104）：

#### 案例一：音樂／語音訊號 $\implies$ 時間解析度較重要，選較大的 $\sigma$

【口頭】[▶ 33:39](https://youtu.be/NqBqZ0ZqIWY?t=2019) 假設時間單位為「秒（sec）」、頻率單位為「赫茲（Hz）」：
- **時間軸**：音樂訊號差 $1\text{ s}$ 通常已經隔了一兩個拍子，完全換成不同音符了；
- **頻率軸**：頻率差 $1\text{ Hz}$ 人耳幾乎聽不出差別（例如中央 Do 為 $262\text{ Hz}$、Re 約 $294\text{ Hz}$，每差一個半音頻率比為 $2^{1/12} \approx 1.06$ 倍，兩音之間差了幾十赫茲）。

因此對音樂或聲音訊號而言，**時間解析度遠比頻率解析度關鍵**，通常選取較大的 $\sigma$（約 $\sigma \in \left[100, 1000\right]$）：
- **回顧實例**（[▶ 35:14](https://youtu.be/NqBqZ0ZqIWY?t=2114)）：第一週／第 1 集展示的分段音樂時頻圖（`TFW1.pdf` p. 19），就是取 **$\sigma = 200$**。由於指數項可寫成 $-\sigma\pi t^2 = -\pi\left(\sqrt{\sigma}\,t\right)^2$，取 $\sigma = 200$ 會使**時域解析度提升為原本的 $\sqrt{200}$ 倍**，而**頻域解析度降為原本的 $\dfrac{1}{\sqrt{200}}$ 倍**（⚠️ 逐字稿缺字：[▶ 35:47](https://youtu.be/NqBqZ0ZqIWY?t=2147) 原字幕將「$\frac{1}{\sqrt{200}}$ 倍」誤聽成「根號 $1.2$ 倍」）。
- **等價觀點：更改時間與頻率單位**（[▶ 36:00](https://youtu.be/NqBqZ0ZqIWY?t=2160)，`TFW3.pdf` p. 104）：與其調大 $\sigma$，另一種等價做法是直接調整座標單位——例如將原本的 $\left(t\text{ 單位：}1\text{ s},\ f\text{ 單位：}1\text{ Hz}\right)$ 改成 $\left(t\text{ 單位：}0.1\text{ s},\ f\text{ 單位：}10\text{ Hz}\right)$（相當於 $\sigma = 100$）。改完單位後，差 $0.1\text{ s}$ 通常仍在同一個拍子內，而差 $10\text{ Hz}$ 開始略微有感，時頻兩域解析度就取得良好平衡。

#### 案例二：地球科學／氣候週期訊號 $\implies$ 頻率解析度較重要，選較小的 $\sigma$

【口頭】[▶ 36:51](https://youtu.be/NqBqZ0ZqIWY?t=2211) 假設要分析全球氣溫變化的週期，時間單位取「年（year）」、頻率單位取「每年幾個週期（cycles/year）」：
- **頻率軸**：一年四季對應 $1\text{ cycle/year}$；如果頻率誤差達 $1$（變成 $2\text{ cycles/year}$），意義就完全不同（地球上只有赤道附近才會有氣溫一年兩週期的現象），故差 $1$ 個頻率單位就非常嚴重。
- **時間軸**：雖然氣候會出現暖化或冰河期，但相隔一年之間週期變化極為緩慢，時間解析度相對可容忍。

因此這類頻率變化敏感度極高的訊號，應選取**較小的 $\sigma$** 來換取更高的頻率解析度。

### 4.4 有限積分區間近似

[▶ 38:45](https://youtu.be/NqBqZ0ZqIWY?t=2325) 實作時不可能真的從 $-\infty$ 積分到 $+\infty$。回顧標準 Gabor Transform（$\sigma = 1$，`TFW3.pdf` p. 86）：當 $\left|a\right| > 1.9143$ 時，

$$
e^{-\pi a^2} < 10^{-5} = 0.00001
$$

（⚠️ 逐字稿缺字：[▶ 39:32](https://youtu.be/NqBqZ0ZqIWY?t=2372) 原字幕將「$10^{-5}$」誤聽成「吃了負字翻」、[▶ 41:35](https://youtu.be/NqBqZ0ZqIWY?t=2495) 誤聽成「$10^{-13}$」，依 `TFW3.pdf` p. 86 修正為 $10^{-5}$。）該處視窗值小到足以忽略，故原本從 $-\infty$ 到 $+\infty$ 的積分可截斷為 $\left[t - 1.9143,\, t + 1.9143\right]$。

【課堂討論】[▶ 39:55](https://youtu.be/NqBqZ0ZqIWY?t=2395) 老師問：「現在換成 Scaled Gabor Transform，指數多了 $\sigma$，有限積分範圍應該從 $t \pm 1.9143$ 改成 $t \pm$ 多少？」

同學答對：**$t \pm \dfrac{1.9143}{\sqrt{\sigma}}$**！

**驗證**：令 $\left|\tau - t\right| = \dfrac{1.9143}{\sqrt{\sigma}}$，代入高斯視窗指數項：

$$
\sigma\pi\left(\tau - t\right)^2 = \sigma\pi \left(\frac{1.9143}{\sqrt{\sigma}}\right)^2 = \sigma\pi \cdot \frac{1.9143^2}{\sigma} = \pi\left(1.9143\right)^2
$$

$\sigma$ 與 $\left(\sqrt{\sigma}\right)^2$ 剛好相消，使視窗衰減至相同的 $10^{-5}$ 門檻！因此 Scaled Gabor Transform 的**有限區間近似式**為（`TFW_Write2.pdf` p. 102 板書）：

$$
G_x\left(t, f\right) \approx \sigma^{1/4} \int_{t - 1.9143/\sqrt{\sigma}}^{t + 1.9143/\sqrt{\sigma}} e^{-\sigma\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau
$$

從上下限可再次直觀看出：$\sigma$ 越大，有效積分區間越窄；$\sigma$ 越小，有效積分區間越寬。

> 【講義補充】`TFW3.pdf` p. 105 另介紹 **III-G 具適應性視窗寬度的 Gabor Transform**（將常數 $\sigma$ 推廣為隨時間變動的函數 $\sigma\left(t\right)$：瞬時頻率變化快時取較大 $\sigma$、變化慢時取較小 $\sigma$），pp. 106–114 則為附錄五與附錄六（MATLAB／Python 寫程式原則與常用指令），本集課堂均未講解。

---

## 5. 第四章導論：為何需要時頻分析的快速演算法？

[▶ 42:48](https://youtu.be/NqBqZ0ZqIWY?t=2568)

講完第三章 Gabor Transform 後，老師正式開啟第四章 **Implementation（時頻分析的實作與快速演算法）** 的序幕（銜接 `TFW4.pdf`）。

【口頭】時頻分析理論早在西元 **1932 年**（Wigner distribution）就已經提出，距授課當時已有八十多年歷史；但直到近一、二十年才開始普及到一般民生產品（⚠️ 逐字稿缺字：[▶ 43:18](https://youtu.be/NqBqZ0ZqIWY?t=2598) 原字幕誤聽為「名稱產品」），早年絕大多數產品仍只使用傅立葉轉換。

【課堂討論】[▶ 43:45](https://youtu.be/NqBqZ0ZqIWY?t=2625) 老師提問：「時頻分析明明能精準分析時變瞬時頻率，為何直到二十多年前仍不普及？」同學答：**傅立葉轉換是一維（1D）的，時頻分析是二維（2D）的**（⚠️ 逐字稿缺字：原字幕誤聽為「突然緣緣的」），因此**運算量差距非常大**。

【口頭】[▶ 44:22](https://youtu.be/NqBqZ0ZqIWY?t=2662) 老師以親身經驗對比過去與現在的算力與演算法進展：

| 時期 | 訊號規模 | 計算工具與耗時 |
|---|---|---|
| **二十多年前**（老師讀書時期） | 約 $90$ 萬點醫學訊號 | 回家前啟動時頻分析程式跑一整晚，隔天早上還沒算完 |
| **現今（傅立葉轉換 FFT）** | 約 $100$ 萬點訊號 | 約 $0.001\text{ s}$（$10^{-3}\text{ s}$）即可算完 |
| **現今（時頻分析＋快速實作）** | 約 $100$ 多萬點訊號 | 即使在相對較慢的 **MATLAB** 下，只要演算法與程式寫法適當，**不到 $1\text{ s}$** 就能算完 |

從「跑一整晚跑不完」進步到「不到 $1$ 秒」，靠的不只是硬體升級，更關鍵的是**快速演算法與良好的實作方法**——這正是下一集第四章要系統性探討的核心主題。（影片於 [▶ 46:24](https://youtu.be/NqBqZ0ZqIWY?t=2784) 結束。）

---

## 6. 一頁速查表

### Gabor Transform 模擬與性質速查（`TFW3.pdf` pp. 94–101）

| 主題 | 公式／結果 | 關鍵一步／物理意義 |
|---|---|---|
| 標準 Gabor Transform | $G_x\left(t, f\right) = \displaystyle\int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau$ | 高斯視窗為 FT 特徵函數 $\implies$ 無旁瓣、達測不準原理下限 $\sigma_t\sigma_f = \frac{1}{4\pi}$ |
| 瞬時頻率（Chirp 範例） | $s\left(t\right) = e^{j\left(t^2/10 - 3t\right)} \implies f_s = \dfrac{t}{10\pi} - \dfrac{3}{2\pi}$<br>$r\left(t\right) = e^{j\left(t^2/2 + 6t\right)} e^{-\left(t-4\right)^2/10} \implies f_r = \dfrac{t}{2\pi} + \dfrac{3}{\pi}$ | 相位微分除以 $2\pi$；實數振幅包絡不影響瞬時頻率 |
| 線性性質 | $G_{\alpha x + \beta y}\left(t, f\right) = \alpha G_x\left(t, f\right) + \beta G_y\left(t, f\right)$ | 凡可寫成 $\int K\left(t,f,\tau\right) x\left(\tau\right)\,d\tau$ 之轉換必為線性，無交叉項 |
| 位移與調變性質 | $x\left(t - t_0\right) \to G_x\left(t - t_0, f\right) e^{-j 2\pi f t_0}$<br>$x\left(t\right) e^{j 2\pi f_0 t} \to G_x\left(t, f - f_0\right)$ | 時域平移 $\to$ 橫移；乘一次相位複指數 $\to$ 縱移 |
| 特殊輸入對稱性（vs. Rec-STFT） | $x\left(\tau\right) = \delta\left(\tau\right) \implies G_x\left(t, f\right) = e^{-\pi t^2}$<br>$x\left(\tau\right) = 1 \implies G_x\left(t, f\right) = e^{-j 2\pi f t} e^{-\pi f^2}$ | 兩者振幅圖皆為高斯條帶、彼此旋轉 $90^\circ$；Rec-STFT 卻分別得矩形與 $\mathrm{sinc}$ 而失對稱 |

### 縮放蓋伯轉換（Scaled Gabor Transform）速查（`TFW3.pdf` pp. 102–104）

| 項目 | 公式／規則 | 關鍵一步／物理意義 |
|---|---|---|
| 定義 | $G_x\left(t, f\right) = \sigma^{1/4} \displaystyle\int_{-\infty}^{\infty} e^{-\sigma\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau$ | $\sigma^{1/4}$ 維持視窗能量為定值 $\frac{1}{\sqrt{2}}$；由縮放性質得 $\sigma_t = \frac{1}{\sqrt{4\pi\sigma}},\,\sigma_f = \sqrt{\frac{\sigma}{4\pi}} \implies \sigma_t\sigma_f = \frac{1}{4\pi}$ 仍達下限 |
| 有限區間近似 | $G_x\left(t, f\right) \approx \sigma^{1/4} \displaystyle\int_{t - 1.9143/\sqrt{\sigma}}^{t + 1.9143/\sqrt{\sigma}} e^{-\sigma\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\,d\tau$ | 取 $\sqrt{\sigma}\left|\tau - t\right| \le 1.9143$ 使 $\sigma$ 相消、邊界衰減低於 $10^{-5}$ |
| 選取 $\sigma$ 的實務準則 | **大 $\sigma$**：窄視窗 $\to$ 高時域解析度、低頻域解析度<br>**小 $\sigma$**：寬視窗 $\to$ 高頻域解析度、低時域解析度 | 音樂／語音（秒 vs. Hz）：選大 $\sigma \approx 100\text{–}1000$（或改單位 $0.1\text{ s} / 10\text{ Hz}$）；氣候週期（年 vs. cycles/yr）：選小 $\sigma$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Scaled Gabor Transform 有限積分半寬 $B = \dfrac{1.9143}{\sqrt{\sigma}}$ | 第 8 集（`TFW4.pdf` p. 115）：離散化 STFT 與 Scaled Gabor Transform 實作時決定截斷點數 $Q = \lfloor B / \Delta_t \rfloor$ |
| 時頻分析為 2D 運算的複雜度瓶頸 | 第 8–9 集（`TFW4.pdf` Ch. IV）：比較直接實作、FFT 法、遞迴法與 Chirp-Z Transform 四大快速演算法複雜度 |
| STFT／Gabor Transform 的線性性質（無交叉項） | Ch. V（`TFW5.pdf`）：與非線性的 Wigner Distribution Function（高解析度但有交叉項）對比，並結合出 Gabor-Wigner Transform |
| 高斯包絡 Chirp $r\left(t\right)$（四參數原子 / Chirplet） | Ch. VII（`TFW7.pdf`）：Matching Pursuit、Four-Parameter Atom 與壓縮感知（Compressive Sensing） |

---

## 附：本集一句話總結

> **高斯視窗賦予 Gabor Transform「無旁瓣、達測不準原理下限、維持時頻完美對稱且具線性無交叉項」四大優勢；透過參數 $\sigma$ 的縮放與 $t \pm 1.9143/\sqrt{\sigma}$ 的截斷近似，能依音樂或氣候等不同訊號的物理尺度彈性權衡時頻解析度，而二維計算的高複雜度則正式引出下一章的快速演算法。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/4-1 錄影逐字稿（whisper large-v3-turbo，46:24）與講義 `TFW3.pdf`、`TFW_Write2.pdf`、`TFW1.pdf`、`TFW2.pdf` 整理。*
