---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 6
lecture: 9/27-3（第三週第三節）
date: 9/27
video: https://youtu.be/skLR_8dtANE
notes: 講義 `TFW3.pdf`（III. Gabor Transform）pp. 83–93, 95（筆跡檔 `TFW_Write2.pdf` pp. 83, 86–93, 95）；回顧 `TFW2.pdf` pp. 68, 71–72
---

# 第 6 集 · 9/27-3：Gabor Transform 定義、有限截斷與海森堡測不準原理 [▶ 影片](https://youtu.be/skLR_8dtANE)

← 上一集：[05](05-stft-examples-and-spectrogram.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[07](07-gabor-properties-and-implementation-intro.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 6 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（50:27，whisper large-v3-turbo）＋ 講義 `TFW3.pdf` pp. 83–93, 95、`TFW_Write2.pdf` pp. 83, 86–93, 95（回顧 `TFW2.pdf` pp. 68, 71–72）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Gabor transform」常聽成「GAP的存縫／Gabertron／Gable存縫／Gamer存貨／根本存放」，「short-time Fourier transform (STFT)」聽成「修泰伏利二唇峰／舊待復業純縫」，「Gaussian window / function」聽成「高濕函數／考試函數／告示函數／寒酥」，「sidelobe」聽成「腮肉本／SYLOC／SideLock」，「convolution」聽成「卡路循／Commelouch／砍過去／看過去」，「eigenfunction」聽成「埃根翻訊」，「uncertainty principle」聽成「測不足原理／遲不準原理／車路水原理」，「standard deviation / variance」聽成「Standard.vh／Standard dmH／Valience／Lalliance」，「$\frac{1}{4\pi}$」常聽成「1.1／四太分之一／四百分之一／4%／10%」，「$\mu_t$」聽成「MUT／VUT／UT」，「$\sigma_t$」聽成「七個碼T／心碼地圖」，「Dirac delta function」聽成「Delete Data翻群」，「Hanning window」聽成「Penny版權」，「local maximum」聽成「Locomase」，「trade-off」聽成「垂斗幅」，「scaling」聽成「SPEAR／Scan」，「shifting / modulation」聽成「胃衣／Magulation／markination」，「phase」聽成「費時／配值」，「even / odd function」聽成「一分翻形／up function」，「$\exp\left(-\pi t^2\right)$」聽成「Inputation 負拍T平方／以分連接負拍體平方」，「取樣」聽成「取暗」，「時頻分析」聽成「視頻分析／實評分析」。以下正文一律依講義與筆跡檔還原為正確術語，不再逐處標註。

> 這一集正式進入第三章 **Gabor Transform**：承接上一集引出的高斯窗 STFT，先整理 Gabor Transform 的**標準定義與四種常見替代定義**，並透過模擬圖展示它為何能**徹底消除矩形窗 STFT 的旁瓣（sidelobe）問題**；接著說明實務計算上如何以 $10^{-5}$ 為門檻將無窮積分**截斷為有限區間**；最後深入探討選用高斯函數的兩大核心理由——它是傅立葉轉換的**特徵函數（eigenfunction）**，且在所有函數中**剛好達到海森堡測不準原理（Heisenberg's uncertainty principle）的下限 $\sigma_t \sigma_f = \frac{1}{4\pi}$**——並完整推導此下限與驗證高斯函數在**振幅縮放、時間縮放、時間位移與頻率調變**四種變形下皆保持不變。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. Gabor Transform 的標準定義與四種替代定義](#1-gabor-transform-的標準定義與四種替代定義)
- [2. 消除旁瓣（Sidelobe）的效果與原因](#2-消除旁瓣sidelobe的效果與原因)
- [3. 歷史背景、參考文獻與 STFT 的從屬關係](#3-歷史背景參考文獻與-stft-的從屬關係)
- [4. Gabor Transform 的有限區間近似](#4-gabor-transform-的有限區間近似)
- [5. 為何選用高斯函數作為窗函數？](#5-為何選用高斯函數作為窗函數)
  - [5.1 高斯函數是傅立葉轉換的特徵函數（無旁瓣、時頻對稱）](#51-高斯函數是傅立葉轉換的特徵函數無旁瓣時頻對稱)
  - [5.2 時域與頻域解析度的權衡，以及最小時頻面積](#52-時域與頻域解析度的權衡以及最小時頻面積)
- [6. 海森堡測不準原理（Heisenberg's Uncertainty Principle）](#6-海森堡測不準原理heisenbergs-uncertainty-principle)
  - [6.1 借用機率統計定義時寬與頻寬](#61-借用機率統計定義時寬與頻寬)
  - [6.2 定理陳述、極端反例與數學本質](#62-定理陳述極端反例與數學本質)
- [7. 驗證：高斯函數剛好達到測不準原理下限](#7-驗證高斯函數剛好達到測不準原理下限)
- [8. 課堂討論：高斯函數的四種變形與下限不變性](#8-課堂討論高斯函數的四種變形與下限不變性)
  - [8.1 振幅縮放（乘上常數）](#81-振幅縮放乘上常數)
  - [8.2 時間縮放（Scaling）](#82-時間縮放scaling)
  - [8.3 時間位移（Time Shifting）](#83-時間位移time-shifting)
  - [8.4 頻率調變（Modulation）](#84-頻率調變modulation)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW3.pdf` 少約 12–13 頁（課堂口頭報的舊版 p. 71、pp. 76–78、p. 83 分別對應新版 `TFW3.pdf` p. 83、pp. 89–91、p. 95；報的舊版 p. 58 對應新版 `TFW2.pdf` p. 68／pp. 71–72）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| Gabor Transform 標準定義與四種替代定義 | [▶ 00:00](https://youtu.be/skLR_8dtANE?t=0) | `TFW3.pdf` p. 83；`TFW_Write2.pdf` p. 83 |
| 消除旁瓣（sidelobe）的模擬示範與原理 | [▶ 02:44](https://youtu.be/skLR_8dtANE?t=164) | `TFW3.pdf` p. 95；`TFW_Write2.pdf` p. 95 |
| 歷史背景（1946 年）、參考文獻與 STFT 從屬關係 | [▶ 04:46](https://youtu.be/skLR_8dtANE?t=286) | `TFW3.pdf` pp. 83–85 |
| 有限區間截斷近似（$10^{-5}$ 門檻） | [▶ 09:01](https://youtu.be/skLR_8dtANE?t=541) | `TFW3.pdf` p. 86；`TFW_Write2.pdf` p. 86 |
| 選用高斯窗的理由：FT 特徵函數與時頻解析度權衡 | [▶ 12:09](https://youtu.be/skLR_8dtANE?t=729) | `TFW3.pdf` pp. 87–88；`TFW_Write2.pdf` pp. 87–88 |
| 海森堡測不準原理（定義、直覺與數學本質） | [▶ 23:46](https://youtu.be/skLR_8dtANE?t=1426) | `TFW3.pdf` pp. 89–91；`TFW_Write2.pdf` p. 89 |
| 逐步驗證：高斯函數滿足 $\sigma_t \sigma_f = \frac{1}{4\pi}$ | [▶ 34:06](https://youtu.be/skLR_8dtANE?t=2046) | `TFW3.pdf` pp. 92–93；`TFW_Write2.pdf` p. 92 |
| 課堂討論：高斯函數四種變形的下限不變性 | [▶ 42:44](https://youtu.be/skLR_8dtANE?t=2564) | `TFW_Write2.pdf` p. 89（紅筆補充） |

---

## 1. Gabor Transform 的標準定義與四種替代定義

[▶ 00:00](https://youtu.be/skLR_8dtANE?t=0)

承接上一集結尾，**Gabor 轉換（Gabor transform）**就是以**高斯窗函數（Gaussian window）** $w\left(\tau\right) = e^{-\pi \tau^2}$ 作為短時距傅立葉轉換（short-time Fourier transform, STFT）的窗函數（`TFW3.pdf` p. 83、`TFW_Write2.pdf` p. 83）。

### 標準定義（Standard Definition）

$$
G_x\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau
$$

### 四種常見的替代定義（Alternative Definitions）

不同文獻會因性質需求或頻率記號習慣，在標準定義上做微調：

1. **相位修正版（具旋轉性質，with rotation property）**（[▶ 00:00](https://youtu.be/skLR_8dtANE?t=0)）：
   $$
   G_{x,1}\left(t, f\right) = \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f\left(\tau - \frac{t}{2}\right)} x\left(\tau\right)\, d\tau = e^{j \pi f t} G_x\left(t, f\right)
   $$
   - 指數項的 $\tau$ 改為 $\tau - \frac{t}{2}$，相當於在標準定義外乘上一個純相位因子 $e^{j \pi f t}$。
   - > ⚠️ 逐字稿缺字：[▶ 00:00](https://youtu.be/skLR_8dtANE?t=0) 原字幕在此處卡住重複「它只會影響到達到達到…」，依筆跡檔 `TFW_Write2.pdf` p. 83 與緊接著的 [▶ 00:30](https://youtu.be/skLR_8dtANE?t=30) 說明，應為「它只會影響到**相位（phase）**」，當我們只看時頻圖的**振幅** $\left|G_{x,1}\left(t, f\right)\right| = \left|e^{j\pi f t}\right| \left|G_x\left(t, f\right)\right| = \left|G_x\left(t, f\right)\right|$ 時，此項完全沒有影響。
   - [▶ 00:30](https://youtu.be/skLR_8dtANE?t=30) 加上 $-\frac{t}{2}$ 是為了讓 Gabor 轉換滿足**旋轉性質（rotation property）**，後續單元談到時頻分布的幾何變換時會再次說明（課堂口頭稱舊版第七單元，對應現行講義 Ch. VIII `TFW8.pdf`）。
   - > ⚠️ 逐字稿缺字：[▶ 00:30](https://youtu.be/skLR_8dtANE?t=30) 原字幕記作「講到時頻分析的這個位移的時候 我問你的時候」，依講義 `TFW3.pdf` p. 83 `with rotation property` 應與時頻平面的幾何變換（位移／旋轉 rotation）有關。

2. **能量守恆正規化版（normalization）**（[▶ 01:10](https://youtu.be/skLR_8dtANE?t=70)）：
   $$
   G_{x,2}\left(t, f\right) = \sqrt[4]{2} \int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau
   $$
   - 在標準定義前乘上常數 $2^{1/4} = \sqrt[4]{2}$，目的是滿足**能量守恆定理（Parseval's theorem）**，保證轉換後輸出的總能量與輸入訊號 $x\left(t\right)$ 的總能量完全相等（可呼應本集第 7 節算出的窗能量 $\int_{-\infty}^{\infty} \left|e^{-\pi\tau^2}\right|^2 d\tau = \frac{1}{\sqrt{2}}$，因此窗函數需乘 $2^{1/4}$ 才具單位能量）。

3. **角頻率版（使用 $\omega = 2\pi f$）**（[▶ 01:41](https://youtu.be/skLR_8dtANE?t=101)）：
   $$
   G_{x,3}\left(t, \omega\right) = \int_{-\infty}^{\infty} e^{-\left(\tau - t\right)^2 / 2} e^{-j\omega\tau} x\left(\tau\right)\, d\tau
   $$
   - 以角頻率（angular frequency）$\omega = 2\pi f$ 取代一般頻率 $f$，高斯窗指數同步寫成 $-\frac{\left(\tau - t\right)^2}{2}$。

4. **角頻率＋正規化＋相位修正版**（[▶ 01:41](https://youtu.be/skLR_8dtANE?t=101)）：
   $$
   G_{x,4}\left(t, \omega\right) = \sqrt{\frac{1}{2\pi}} \int_{-\infty}^{\infty} e^{-\frac{\left(\tau - t\right)^2}{2}} e^{-j\omega\left(\tau - \frac{t}{2}\right)} x\left(\tau\right)\, d\tau
   $$

[▶ 02:12](https://youtu.be/skLR_8dtANE?t=132) 本課程後續主要採用最簡潔的**標準定義 $G_x\left(t, f\right)$** 來推導性質與特例。（此處老師宣布課間休息十分鐘，影片剪接後直接續講。）

---

## 2. 消除旁瓣（Sidelobe）的效果與原因

[▶ 02:44](https://youtu.be/skLR_8dtANE?t=164)

先回顧矩形窗短時距傅立葉轉換（rectangular-window STFT, rec-STFT）的缺點：**旁瓣（sidelobe）問題**。因為矩形函數（rectangular function）的傅立葉轉換是 $\mathrm{sinc}$ 函數，時域乘上矩形窗等價於頻域沿 $f$ 軸與 $\mathrm{sinc}$ 做**卷積（convolution）**，而 $\mathrm{sinc}$ 函數有許多遞減的震盪波峰，便會在主頻率上下拖出大量偽影。

[▶ 03:15](https://youtu.be/skLR_8dtANE?t=195) 跳至講義 `TFW3.pdf` p. 95（課堂報舊版 p. 83，`TFW_Write2.pdf` p. 95），對上一集同一分段餘弦訊號（瞬時頻率依序為 $1\text{ Hz} \to 3\text{ Hz} \to 2\text{ Hz}$）：

$$
x\left(t\right) = \begin{cases}
\cos\!\left(2\pi t\right), & t < 10 \quad \left(f = 1\text{ Hz}\right), \\
\cos\!\left(6\pi t\right), & 10 \le t < 20 \quad \left(f = 3\text{ Hz}\right), \\
\cos\!\left(4\pi t\right), & t \ge 20 \quad \left(f = 2\text{ Hz}\right),
\end{cases}
$$

改以高斯窗計算 Gabor Transform 後，對照先前 `TFW2.pdf` pp. 71–72 的 rec-STFT 結果，可以明顯看到原本散佈在主頻率周圍的旁瓣條紋**全部消失**（筆跡檔 `TFW_Write2.pdf` p. 95 標註 `no sidelobe problem`）。

[▶ 03:45](https://youtu.be/skLR_8dtANE?t=225) **根本原因**：
- 高斯函數的傅立葉轉換**仍然是高斯函數**。
- 因此，時域乘以高斯窗等價於頻域沿 $f$ 軸與一個高斯函數做卷積。
- 由於高斯函數從中心向兩側單調遞減、**只有一個局部極大值（local maximum）**，沒有次級震盪波峰，與它做卷積只會讓原本的頻率線條稍微模糊一點點，但**絕不會產生旁瓣問題**。

---

## 3. 歷史背景、參考文獻與 STFT 的從屬關係

[▶ 04:46](https://youtu.be/skLR_8dtANE?t=286)

回到講義 `TFW3.pdf` pp. 83–85（課堂報舊版 p. 71 起）：

- **提出者與年代**（[▶ 05:16](https://youtu.be/skLR_8dtANE?t=316)，`TFW3.pdf` p. 84）：為紀念提出者 **Dennis Gabor** 而命名，他在 **1946 年**發表論文 *"Theory of communication"*（*J. Inst. Elec. Eng.*, vol. 93, pp. 429–457, Nov. 1946），是最早提出 Gabor Transform 的文獻。
- 【課堂討論】[▶ 05:46](https://youtu.be/skLR_8dtANE?t=346) 老師提問：1946 年是第二次世界大戰結束的隔年，在工程界也是跨時代的一年，那一年發明了什麼？同學回答**第一代電腦**，老師記下學號加分。
- 【口頭】[▶ 06:16](https://youtu.be/skLR_8dtANE?t=376) 老師簡述早期電腦發展：第一代用真空管（體積大到如一整棟大樓）、第二代用電晶體、第三代用大型積體電路。在 1946 年時不僅運算效能無法與今日相比，甚至連一般計算機都尚未普及，人們仍以**手算**為主。所幸當時已有許多優秀數學家推導出各類函數乘上高斯函數後的積分公式，早期研究便仰賴查表與數學解析法進行分析；直到電腦技術進步後，STFT 與 Gabor Transform 的數值計算問題才逐一解決。
- **Gabor Transform 與 STFT 的關係**（[▶ 07:57](https://youtu.be/skLR_8dtANE?t=477)，`TFW3.pdf` p. 85）：
  - 許多學術論文會直接將 Gabor Transform 稱為 STFT，但必須釐清：**Gabor Transform 只是眾多 STFT 定義中的一個特例（special case）**。
  - STFT 還可選用其他窗函數，例如方波（rectangular window）、三角波（triangular window）或 Hanning window。
  - **取捨比較**：相較於其他窗函數，Gabor Transform 在**計算量上不一定佔優勢**，但在**時頻分析效果上具有明顯優勢**（可完全避免 sidelobe 問題）。

---

## 4. Gabor Transform 的有限區間近似

[▶ 09:01](https://youtu.be/skLR_8dtANE?t=541)

對應講義 `TFW3.pdf` p. 86 與筆跡檔 `TFW_Write2.pdf` p. 86（課堂回指標準定義時口頭誤報舊版「70 頁」，實指 p. 83）。

**問題**：高斯窗 $e^{-\pi\left(\tau - t\right)^2}$ 理論上無論 $\left|\tau - t\right|$ 多大都不會嚴格等於 $0$，因此標準定義的積分範圍是 $-\infty$ 到 $+\infty$，在實際數值計算上無法直接算無窮區間。

**解決方法**：高斯函數的衰減速度極快。在工程計算上，通常以 **$10^{-5} = 0.00001$** 作為截斷門檻——當窗函數數值小於 $10^{-5}$ 時，對最終積分的貢獻已微乎其微、可以忽略（[▶ 09:31](https://youtu.be/skLR_8dtANE?t=571)）：

1. **一般頻率 $f$ 的標準高斯窗 $e^{-\pi a^2}$**：
   $$
   e^{-\pi a^2} < 0.00001 \qquad \text{當 } \left|a\right| > 1.9143
   $$
   （檢算：$\pi \times 1.9143^2 \approx 11.5129 \approx \ln\!\left(10^5\right)$。）
   令 $a = \tau - t$，在 $\left|\tau - t\right| > 1.9143$ 的區間外高斯窗皆小於 $10^{-5}$，故可將無窮積分簡化為以 $t$ 為中心的有限區間：
   $$
   G_x\left(t, f\right) \approx \int_{t - 1.9143}^{t + 1.9143} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau
   $$

2. **角頻率 $\omega$ 的高斯窗 $e^{-a^2 / 2}$**（[▶ 11:36](https://youtu.be/skLR_8dtANE?t=696)）：
   $$
   e^{-a^2 / 2} < 0.00001 \qquad \text{當 } \left|a\right| > 4.7985 \quad \text{（課堂口頭約略說 } 4.8\text{）}
   $$
   （檢算：$4.7985^2 / 2 \approx 11.5128 \approx \ln\!\left(10^5\right)$。）
   故積分區間可簡化為 $\left[t - 4.7985,\, t + 4.7985\right]$：
   $$
   G_{x,4}\left(t, \omega\right) \approx \sqrt{\frac{1}{2\pi}} \int_{t - 4.7985}^{t + 4.7985} e^{-\frac{\left(\tau - t\right)^2}{2}} e^{-j\omega\left(\tau - \frac{t}{2}\right)} x\left(\tau\right)\, d\tau
   $$
   > **註（講義印刷記號勘誤）**：`TFW3.pdf` p. 86 第二條近似式左側印為 $G_{x,3}\left(t, \omega\right) =$，但右側的 $\sqrt{\frac{1}{2\pi}}$ 與 $e^{-j\omega\left(\tau - t/2\right)}$ 實際對應 p. 83 的 $G_{x,4}\left(t, \omega\right)$（對 $G_{x,3}\left(t, \omega\right)$ 本身亦適用相同的 $\left[t - 4.7985,\, t + 4.7985\right]$ 近似區間）。

> 【講義補充】筆跡檔 `TFW_Write2.pdf` p. 86 另手寫補充含縮放參數 $\sigma$ 的高斯窗截斷界線：$e^{-\pi \sigma a^2} < 10^{-5}$ 當 $\left|a\right| > \dfrac{1.9143}{\sqrt{\sigma}}$，本集課堂未展開講解。

---

## 5. 為何選用高斯函數作為窗函數？

[▶ 12:09](https://youtu.be/skLR_8dtANE?t=729)

對應講義 `TFW3.pdf` pp. 87–88 與筆跡檔 `TFW_Write2.pdf` pp. 87–88。選用高斯函數作為 STFT 窗函數（mask），主要有兩大核心理由。

### 5.1 高斯函數是傅立葉轉換的特徵函數（無旁瓣、時頻對稱）

[▶ 12:09](https://youtu.be/skLR_8dtANE?t=729)

1. **與矩形函數的特殊關係（無旁瓣直覺）**：
   - > ⚠️ 逐字稿缺字：[▶ 12:09](https://youtu.be/skLR_8dtANE?t=729) 原字幕誤聽成「因為這個高式函數 它可以讓它自己跟自己做五千多次的砍過去」，對應 `TFW3.pdf` p. 87 第 (2) 點 *Special relation between the Gaussian function and the rectangular function*，實指**無窮多次卷積（convolution）**（矩形函數自我卷積無窮多次會趨近高斯函數，高斯函數自我卷積也仍是高斯函數），使旁瓣被壓到消失。
2. **傅立葉轉換的特徵函數（eigenfunction）**（[▶ 12:43](https://youtu.be/skLR_8dtANE?t=763)，`TFW3.pdf` p. 88）：
   - 呼應線性代數的觀念：若一個函數經過某個轉換（運算）之後，結果仍等於它自己（或它自己乘上一個常數），就稱該函數為這個轉換的**特徵函數（eigenfunction）**。
   - 利用數學手冊的高斯積分公式 $\int_{-\infty}^{\infty} e^{-\left(at^2 + bt\right)}\, dt = \sqrt{\dfrac{\pi}{a}}\, e^{b^2 / \left(4a\right)}$，令 $a = \pi$、$b = j 2\pi f$，可得（`TFW_Write2.pdf` p. 88）：
     $$
     \int_{-\infty}^{\infty} e^{-\pi t^2} e^{-j 2\pi f t}\, dt = \sqrt{\frac{\pi}{\pi}} \, e^{\frac{\left(j 2\pi f\right)^2}{4\pi}} = e^{-\pi f^2}
     $$
   - 因此，標準高斯函數 $e^{-\pi t^2}$ 是傅立葉轉換的 **eigenfunction**（特徵值為 $1$）。這不僅讓它完全沒有 sidelobe，也讓 Gabor Transform 在**時域與頻域的性質互相對稱**。

> 【講義補充】`TFW3.pdf` p. 88 另附角頻率形式的高斯積分（註：該行講義右側印作 $e^{-f^2/2}$，實應為 $\sqrt{2\pi}\, e^{-\omega^2/2}$）並註記高斯函數也是光學、雷達等電磁波系統的 eigenmode（將於第 8 週說明），本集課堂未展開。

### 5.2 時域與頻域解析度的權衡，以及最小時頻面積

[▶ 13:14](https://youtu.be/skLR_8dtANE?t=794)

【課堂討論】老師先複習上週的重要定理：**一個訊號的時頻分布面積 ＝ 對該訊號取樣所需點數的下限**。面積越小，所需取樣點數就越少。接著老師提問：「世界上所有訊號當中，哪一個訊號的時頻分布面積最小？」同學回答**高斯函數**，老師記下學號加分（[▶ 14:21](https://youtu.be/skLR_8dtANE?t=861)）。

為什麼「窗函數的時頻分布面積最小」對時頻分析這麼重要？[▶ 15:22](https://youtu.be/skLR_8dtANE?t=922) 老師以 rec-STFT（窗寬度為 $\left[-B, B\right]$，回顧 `TFW2.pdf` p. 68 與 pp. 71–72，課堂口頭報舊版 p. 58）為例，用直觀與數學兩種角度解釋**時域解析度與頻域解析度的權衡（trade-off）**：

1. **若窗函數 $w\left(t\right)$ 在時域太寬（$B$ 太大）$\implies$ 時域解析度差**（[▶ 15:55](https://youtu.be/skLR_8dtANE?t=955)）：
   - STFT 的本質是截取訊號在目標時刻 $t$ 附近的一小段來算頻譜。
   - 例如想看 $t = 10\text{ s}$ 附近的瞬時頻率，若取窗半寬 $B = 100$，就等於抓了 $t \in \left[-90, 110\right]$ 這麼長一大段訊號混在一起分析，根本無法真實反映 $t = 10$ 局部的瞬時頻率變化。
   - 因此，要讓**時域解析度（time-domain resolution）**好，$w\left(t\right)$ 在時域必須**越窄越好**。

2. **若窗函數 $w\left(t\right)$ 在時域太窄（$B$ 太小）$\implies$ 頻域解析度差**（[▶ 17:58](https://youtu.be/skLR_8dtANE?t=1078)）：
   - 時域將訊號乘上 $w\left(t\right)$，等價於頻域沿 $f$ 軸與窗函數的傅立葉轉換 $W\left(f\right) = \mathrm{FT}\left[w\left(t\right)\right]$ 做**卷積**。
   - 由傅立葉轉換的**縮放性質（scaling property）**，$w\left(t\right)$ 在時域越窄，$W\left(f\right)$ 在頻域就越寬！沿 $f$ 軸與一個很寬的函數做卷積，會把頻譜抹糊，導致**頻域解析度（frequency-domain resolution）**變差。
   - 反之，要讓頻域解析度好，$W\left(f\right)$ 在頻域要窄，也就是 $w\left(t\right)$ 在時域必須**越寬越好**。

3. **折衷的最佳解**（[▶ 21:09](https://youtu.be/skLR_8dtANE?t=1269)）：
   - 我們希望 $w\left(t\right)$ 與 $W\left(f\right)$ 兩者**同時都很窄**，但受限於縮放性質，這是做不到的——時域與頻域的解析度必然存在 **trade-off**。
   - 既然無法打破此限制，便退而求其次：尋找一個函數，使它的**「時域寬度 $\times$ 頻域寬度」乘積在所有函數當中最小**。
   - **高斯函數**正是這個最佳解：它雖然無法打破測不準原理，但**剛好能達到測不準原理的下限**，因此在各種 STFT 窗函數中，最能同時兼顧時域與頻域的清晰度（`TFW3.pdf` p. 87）。

---

## 6. 海森堡測不準原理（Heisenberg's Uncertainty Principle）

[▶ 23:46](https://youtu.be/skLR_8dtANE?t=1426)

由物理學家海森堡（Heisenberg）於 **1927 年**提出（`TFW3.pdf` p. 89、`TFW_Write2.pdf` p. 89）。

### 6.1 借用機率統計定義時寬與頻寬

[▶ 24:46](https://youtu.be/skLR_8dtANE?t=1486)

要嚴格比較不同訊號的「時域寬度」與「頻域寬度」，我們借用機率與統計中**期望值（expected value）**、**變異數（variance）**與**標準差（standard deviation）**的概念：

1. **將訊號能量正規化為「機率分布」**（[▶ 27:09](https://youtu.be/skLR_8dtANE?t=1629)）：
   - 訊號 $x\left(t\right)$ 在時刻 $t$ 的瞬時功率（power）為 $\left|x\left(t\right)\right|^2$，總能量（energy）為 $\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt$。
   - 將瞬時功率除以總能量，得到非負且總積分為 $1$ 的正規化分布 $P_x\left(t\right)$，可類比為「訊號能量落在時刻 $t$ 的機率密度函數（probability distribution）」：
     $$
     P_x\left(t\right) = \frac{\left|x\left(t\right)\right|^2}{\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt}
     $$
2. **時域平均位置 $\mu_t$、變異數 $\sigma_t^2$ 與標準差 $\sigma_t$**（[▶ 28:15](https://youtu.be/skLR_8dtANE?t=1695)）：
   $$
   \mu_t = \int_{-\infty}^{\infty} t\, P_x\left(t\right)\, dt = \frac{\int_{-\infty}^{\infty} t \left|x\left(t\right)\right|^2 dt}{\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt}
   $$
   $$
   \sigma_t^2 = \int_{-\infty}^{\infty} \left(t - \mu_t\right)^2 P_x\left(t\right)\, dt = \frac{\int_{-\infty}^{\infty} \left(t - \mu_t\right)^2 \left|x\left(t\right)\right|^2 dt}{\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt}, \qquad \sigma_t = \sqrt{\sigma_t^2}
   $$
   物理意義：標準差 $\sigma_t$ 雖不直接等於幾何寬度，但與訊號在時域上的散布寬度高度正相關。

3. **頻域平均位置 $\mu_f$、變異數 $\sigma_f^2$ 與標準差 $\sigma_f$**（[▶ 29:49](https://youtu.be/skLR_8dtANE?t=1789)）：
   將上述公式中的 $x\left(t\right)$ 全部換成其傅立葉轉換 $X\left(f\right) = \mathrm{FT}\left[x\left(t\right)\right]$：
   $$
   P_X\left(f\right) = \frac{\left|X\left(f\right)\right|^2}{\int_{-\infty}^{\infty} \left|X\left(f\right)\right|^2 df}
   $$
   $$
   \mu_f = \int_{-\infty}^{\infty} f\, P_X\left(f\right)\, df, \qquad
   \sigma_f^2 = \int_{-\infty}^{\infty} \left(f - \mu_f\right)^2 P_X\left(f\right)\, df, \qquad
   \sigma_f = \sqrt{\sigma_f^2}
   $$

### 6.2 定理陳述、極端反例與數學本質

[▶ 30:23](https://youtu.be/skLR_8dtANE?t=1823)

> **定理（海森堡測不準原理，Heisenberg, 1927，`TFW3.pdf` p. 89）**：
> 對任一訊號 $x\left(t\right)$，若滿足衰減條件 $\sqrt{t}\, x\left(t\right) \to 0$ 當 $\left|t\right| \to \infty$（嚴格而言為 $\sqrt{\left|t\right|}\, x\left(t\right) \to 0$；課堂口頭簡稱在無窮遠處趨近 $0$），則其時域標準差與頻域標準差之乘積必滿足：
> $$
> \sigma_t \sigma_f \ge \frac{1}{4\pi}
> $$

世界上不存在任何一個訊號，能讓 $\sigma_t \sigma_f$ 小於 $\frac{1}{4\pi}$（更不可能等於或趨近於 $0$）。

**兩個極端例子**（[▶ 31:26](https://youtu.be/skLR_8dtANE?t=1886)）：
- **Dirac delta 函數 $\delta\left(t\right)$**：在所有訊號中時域最窄，$\sigma_t = 0$；但其傅立葉轉換為常數 $1$，頻域標準差 $\sigma_f = \infty$，兩者相乘不會為 $0$。
- **常數函數（或單一三角函數）**：傅立葉轉換為 delta 函數，$\sigma_f = 0$；但時域從 $-\infty$ 延伸至 $+\infty$，$\sigma_t = \infty$，兩者相乘同樣不會為 $0$。

【口頭】[▶ 32:26](https://youtu.be/skLR_8dtANE?t=1946) 高中與大一物理常把測不準原理講得很哲學、很玄妙（人們往往越不懂的東西越容易崇拜），但從大學工程數學的角度來看其實毫不神秘：**測不準原理的數學根源，本質上就是傅立葉轉換的縮放性質**（時域變窄、頻域必然變寬）的量化延伸。

> 【講義補充】`TFW3.pdf` pp. 90–91（課堂報舊版 pp. 77–78）附有海森堡測不準原理的完整證明（取 $\mu_t = \mu_f = 0$，利用 Parseval 定理與微分性質改寫 $\sigma_f^2$、再以 Schwarz 不等式與分部積分並代入邊界條件得出 $\sigma_t^2 \sigma_f^2 \ge \frac{1}{16\pi^2}$），課堂請同學自行核對驗算，未逐行推導。

---

## 7. 驗證：高斯函數剛好達到測不準原理下限

[▶ 34:06](https://youtu.be/skLR_8dtANE?t=2046)

對應講義 `TFW3.pdf` pp. 92–93 與筆跡檔 `TFW_Write2.pdf` p. 92。考慮標準高斯函數：

$$
x\left(t\right) = e^{-\pi t^2}, \qquad X\left(f\right) = \mathrm{FT}\left[x\left(t\right)\right] = e^{-\pi f^2}
$$

以下分四步完整計算 $\sigma_t$、$\sigma_f$ 與其乘積。

### Step 1：計算分母（總能量）

[▶ 34:37](https://youtu.be/skLR_8dtANE?t=2077)

$$
\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt = \int_{-\infty}^{\infty} e^{-2\pi t^2}\, dt
$$

引用數學工具書（M. R. Spiegel, *Mathematical Handbook of Formulas and Tables*, McGraw-Hill, 3rd Ed., 2009）的標準高斯積分公式：

$$
\int_{-\infty}^{\infty} e^{-\left(a t^2 + b t\right)}\, dt = \sqrt{\frac{\pi}{a}} \, e^{b^2 / \left(4a\right)}
$$

比較指數係數得 $a = 2\pi$、$b = 0$，代入得：

$$
\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt = \sqrt{\frac{\pi}{2\pi}} \cdot e^0 = \sqrt{\frac{1}{2}} = 2^{-1/2}
$$

### Step 2：計算平均時間 $\mu_t$

[▶ 35:44](https://youtu.be/skLR_8dtANE?t=2144)

由於 $\left|x\left(t\right)\right|^2 = e^{-2\pi t^2}$ 是**偶函數（even function）**，而 $t$ 是**奇函數（odd function）**，偶函數與奇函數在對稱區間 $\left(-\infty, \infty\right)$ 上相乘積分（內積）必為 $0$，因此無須展開計算即得：

$$
\mu_t = \frac{\int_{-\infty}^{\infty} t\, e^{-2\pi t^2}\, dt}{\int_{-\infty}^{\infty} e^{-2\pi t^2}\, dt} = 0
$$

### Step 3：計算分子 $\int_{-\infty}^{\infty} t^2 \left|x\left(t\right)\right|^2 dt$

[▶ 36:15](https://youtu.be/skLR_8dtANE?t=2175)

因為 $\mu_t = 0$，變異數簡化為 $\sigma_t^2 = \dfrac{\int_{-\infty}^{\infty} t^2 \left|x\left(t\right)\right|^2 dt}{\int_{-\infty}^{\infty} \left|x\left(t\right)\right|^2 dt}$。先算分子，利用被積函數 $t^2 e^{-2\pi t^2}$ 為偶函數，將雙邊積分改寫為單邊積分的兩倍（[▶ 37:48](https://youtu.be/skLR_8dtANE?t=2268)）：

$$
\int_{-\infty}^{\infty} t^2 \left|x\left(t\right)\right|^2 dt = \int_{-\infty}^{\infty} t^2 e^{-2\pi t^2}\, dt = 2 \int_{0}^{\infty} t^2 e^{-2\pi t^2}\, dt
$$

引用數學手冊中與 **Gamma 函數（Gamma function）** 相關的積分公式（[▶ 36:47](https://youtu.be/skLR_8dtANE?t=2207)）：

$$
\int_{0}^{\infty} t^m e^{-a t^2}\, dt = \frac{\Gamma\!\left(\dfrac{m + 1}{2}\right)}{2 a^{\left(m + 1\right)/2}}
$$

其中 Gamma 函數具有以下基本性質：

$$
\Gamma\!\left(\frac{1}{2}\right) = \sqrt{\pi}, \qquad \Gamma\!\left(n + 1\right) = n\,\Gamma\!\left(n\right)
$$

代入 $n = \frac{1}{2}$ 得：

$$
\Gamma\!\left(\frac{3}{2}\right) = \frac{1}{2}\,\Gamma\!\left(\frac{1}{2}\right) = \frac{\sqrt{\pi}}{2}
$$

將 $m = 2$、$a = 2\pi$ 代入分子（[▶ 38:24](https://youtu.be/skLR_8dtANE?t=2304)）：

$$
\begin{aligned}
\int_{-\infty}^{\infty} t^2 e^{-2\pi t^2}\, dt
&= 2 \cdot \frac{\Gamma\!\left(\dfrac{3}{2}\right)}{2 \left(2\pi\right)^{3/2}} \\
&= \frac{\dfrac{1}{2}\pi^{1/2}}{2^{3/2} \pi^{3/2}} \\
&= \frac{1}{2^{5/2} \pi} = 2^{-5/2} \pi^{-1}
\end{aligned}
$$

> ⚠️ 逐字稿缺字：[▶ 38:55](https://youtu.be/skLR_8dtANE?t=2335) 化簡分母時原字幕誤記「2 的 5 分之 5 次方乘上拍的 3 分之 3 次方」，依筆跡檔 `TFW_Write2.pdf` p. 92 應為 $2^{5/2}$ 與 $\pi^{3/2}$（分子 $\frac{1}{2}\pi^{1/2}$ 與分母 $2^{3/2}\pi^{3/2}$ 相約後得 $2^{-5/2}\pi^{-1}$）。

### Step 4：求 $\sigma_t$、$\sigma_f$ 及其乘積

[▶ 41:11](https://youtu.be/skLR_8dtANE?t=2471)

將分子與分母相除（`TFW_Write2.pdf` p. 92、`TFW3.pdf` p. 93）：

$$
\sigma_t^2 = \frac{2^{-5/2} \pi^{-1}}{2^{-1/2}} = 2^{-2} \pi^{-1} = \frac{1}{4\pi} \implies \sigma_t = \sqrt{\frac{1}{4\pi}}
$$

[▶ 41:42](https://youtu.be/skLR_8dtANE?t=2502) 由於標準高斯函數是傅立葉轉換的特徵函數，$X\left(f\right) = e^{-\pi f^2}$ 與 $x\left(t\right) = e^{-\pi t^2}$ 的函數形式完全一模一樣，因此頻域標準差也完全相同：

$$
\sigma_f = \sqrt{\frac{1}{4\pi}}
$$

兩者相乘得：

$$
\sigma_t \sigma_f = \sqrt{\frac{1}{4\pi}} \cdot \sqrt{\frac{1}{4\pi}} = \frac{1}{4\pi}
$$

**結論**：標準高斯函數 $e^{-\pi t^2}$ **剛好達到海森堡測不準原理的下限** $\dfrac{1}{4\pi}$！

---

## 8. 課堂討論：高斯函數的四種變形與下限不變性

[▶ 42:44](https://youtu.be/skLR_8dtANE?t=2564)

對應筆跡檔 `TFW_Write2.pdf` p. 89 底部紅筆手寫補充。老師連續拋出四道課堂思考題，檢驗將標準高斯函數 $e^{-\pi t^2}$ 施以四種基本操作後，是否**依然滿足測不準原理下限** $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。

### 8.1 振幅縮放（乘上常數）

[▶ 42:44](https://youtu.be/skLR_8dtANE?t=2564)

**問題**：將高斯函數乘上一個非零常數，例如 $x_1\left(t\right) = 3 e^{-\pi t^2}$（一般化為 $A e^{-\pi t^2}$，$A \neq 0$），是否仍滿足下限？

【課堂討論】**結論：完全不影響，仍滿足 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。**

**理由**：
- 時域訊號乘以 $3$（一般為 $A$）後，$\left|x_1\left(t\right)\right|^2 = 9\left|x\left(t\right)\right|^2$（一般為 $\left|A\right|^2 \left|x\left(t\right)\right|^2$）。
- 在 $\sigma_t^2$ 的定義式中，分子與分母同時多出常數倍 $9$（$\left|A\right|^2$），上下完全消去，$\sigma_t$ 不變。
- 由傅立葉轉換的線性性質，$X_1\left(f\right) = 3 X\left(f\right)$，在 $\sigma_f^2$ 的分子與分母同樣消去，$\sigma_f$ 也不變。

### 8.2 時間縮放（Scaling）

[▶ 44:20](https://youtu.be/skLR_8dtANE?t=2660)

**問題**：將高斯函數做時間軸縮放，例如 $x_2\left(t\right) = e^{-\pi t^2 / 3}$（一般化為 $e^{-\pi \rho t^2}$，$\rho > 0$），是否仍滿足下限？

【課堂討論】**結論：完全不影響，仍滿足 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。**

**理由**（[▶ 45:24](https://youtu.be/skLR_8dtANE?t=2724)）：
- 以 $x_2\left(t\right) = e^{-\pi t^2 / 3} = e^{-\pi \left(t/\sqrt{3}\right)^2}$ 為例，時域波形被拉寬為原來的 $\sqrt{3}$ 倍，故時域標準差變為 $\sqrt{3}\,\sigma_t$。
- 由傅立葉轉換的縮放性質（`TFW_Write2.pdf` p. 89）：
  $$
  e^{-\pi \rho t^2} \xrightarrow{\text{FT}} \frac{1}{\sqrt{\rho}}\, e^{-\pi f^2 / \rho}
  $$
  令 $\rho = \frac{1}{3}$，頻譜變為 $\sqrt{3}\, e^{-3\pi f^2} = \sqrt{3}\, e^{-\pi\left(\sqrt{3} f\right)^2}$，頻域波形壓窄為原來的 $\dfrac{1}{\sqrt{3}}$ 倍，故頻域標準差變為 $\dfrac{1}{\sqrt{3}}\,\sigma_f$（前置常數 $\sqrt{3}$ 同 8.1 節在分子分母消去）。
- 兩者相乘：
  $$
  \sigma_t' \sigma_f' = \left(\sqrt{3}\,\sigma_t\right) \left(\frac{1}{\sqrt{3}}\,\sigma_f\right) = \sigma_t \sigma_f = \frac{1}{4\pi}
  $$
  一般對任意 $\rho > 0$，$\sigma_t' = \dfrac{1}{\sqrt{\rho}}\sigma_t$、$\sigma_f' = \sqrt{\rho}\,\sigma_f$，乘積恆等於 $\dfrac{1}{4\pi}$。

### 8.3 時間位移（Time Shifting）

[▶ 46:26](https://youtu.be/skLR_8dtANE?t=2786)

**問題**：將高斯函數沿時間軸平移，例如 $x_3\left(t\right) = e^{-\pi\left(t - 3\right)^2}$（一般化為 $e^{-\pi\left(t - t_0\right)^2}$），是否仍滿足下限？

【課堂討論】**結論：完全不影響，仍滿足 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。**

**理由**（[▶ 47:03](https://youtu.be/skLR_8dtANE?t=2823)）：
- **時域**：位移不會影響標準差。平移 $t_0 = 3$ 雖然會讓平均值 $\mu_t$ 增加 $3$，但在計算變異數 $\left(t - \mu_t\right)^2$ 時位移量已被減掉消除，故 $\sigma_t$ 不變。
- **頻域**（對照 `TFW_Write2.pdf` p. 89）：時域平移在頻域僅乘上線性相位因子：
  $$
  e^{-\pi\left(t - t_0\right)^2} \xrightarrow{\text{FT}} e^{-j 2\pi f t_0} e^{-\pi f^2}
  $$
  計算 $\left|X_3\left(f\right)\right|^2$ 時，純相位因子的絕對值平方 $\left|e^{-j 2\pi f t_0}\right|^2 = 1$ 直接消失，故 $\sigma_f$ 也不變。

### 8.4 頻率調變（Modulation）

[▶ 48:16](https://youtu.be/skLR_8dtANE?t=2896)

**問題**：將高斯函數乘上複指數調變項 $x_4\left(t\right) = e^{j u t} e^{-\pi t^2}$（即 $e^{j 2\pi f_0 t} e^{-\pi t^2}$，其中 $f_0 = \frac{u}{2\pi}$），是否仍滿足下限？

【課堂討論】**結論：完全不影響，仍滿足 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。**

**理由**（[▶ 48:51](https://youtu.be/skLR_8dtANE?t=2931)）：
- **頻域**：時域調變等價於頻域平移（`TFW_Write2.pdf` p. 89）：
  $$
  e^{j u t} e^{-\pi t^2} \xrightarrow{\text{FT}} e^{-\pi\left(f - \frac{u}{2\pi}\right)^2}
  $$
  與 8.3 節相同，頻域平移只改變 $\mu_f$，完全不影響頻域標準差 $\sigma_f$。
- **時域**：時域乘上 $e^{j u t}$ 只改變訊號的相位（phase），計算 $\left|x_4\left(t\right)\right|^2$ 時相位因子 $\left|e^{j u t}\right|^2 = 1$ 完全消失，因此不影響 $\mu_t$、$\sigma_t^2$ 與 $\sigma_t$。
- 綜上所述，時頻兩域標準差皆不變，乘積仍為 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$。

【口頭】[▶ 49:58](https://youtu.be/skLR_8dtANE?t=2998) 老師提醒：第一次作業（10/11 繳交）中有一題與此直接相關，沿著這四個方向思考即可順利推導完成。Gabor Transform 的其餘性質留待下次上課（第 7 集）繼續講解。

---

## 9. 一頁速查表

### Gabor Transform 定義與截斷近似（`TFW3.pdf` pp. 83, 86）

| 版本 | 公式 | 關鍵特點／用途 |
|---|---|---|
| 標準定義 | $G_x\left(t, f\right) = \displaystyle\int_{-\infty}^{\infty} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau$ | 本課程主軸；STFT 取高斯窗 $w\left(\tau\right) = e^{-\pi\tau^2}$ 的特例 |
| 相位修正版 | $G_{x,1}\left(t, f\right) = e^{j\pi f t} G_x\left(t, f\right)$（$\tau \to \tau - \frac{t}{2}$） | 具旋轉性質（rotation property）；不影響振幅 $\left|G_x\right|$ |
| 能量正規化版 | $G_{x,2}\left(t, f\right) = \sqrt[4]{2}\, G_x\left(t, f\right)$ | 滿足 Parseval 能量守恆（輸出與輸入總能量相等） |
| 角頻率版 | $G_{x,3}\left(t, \omega\right) = \displaystyle\int_{-\infty}^{\infty} e^{-\left(\tau - t\right)^2/2} e^{-j\omega\tau} x\left(\tau\right)\, d\tau$ | 使用角頻率 $\omega = 2\pi f$（另有正規化＋相位修正版 $G_{x,4}$） |
| 有限截斷（$10^{-5}$） | $G_x\left(t, f\right) \approx \displaystyle\int_{t - 1.9143}^{t + 1.9143} e^{-\pi\left(\tau - t\right)^2} e^{-j 2\pi f \tau} x\left(\tau\right)\, d\tau$ | $e^{-\pi a^2} < 10^{-5}$ 當 $\left|a\right| > 1.9143$；角頻率版 $e^{-a^2/2} < 10^{-5}$ 當 $\left|a\right| > 4.7985$ |

### 海森堡測不準原理與高斯函數驗證（`TFW3.pdf` pp. 88–89, 92–93）

| 項目 | 公式／結論 | 推導關鍵一步／物理意義 |
|---|---|---|
| 高斯 FT 特徵函數 | $\displaystyle\int_{-\infty}^{\infty} e^{-\pi t^2} e^{-j 2\pi f t}\, dt = e^{-\pi f^2}$ | 單一局部極大值 $\implies$ 無 sidelobe；時頻兩域性質對稱 |
| 時域與頻域標準差 | $P_x\left(t\right) = \dfrac{\left|x\left(t\right)\right|^2}{\int \left|x\left(t\right)\right|^2 dt}$、$\mu_t = \int t P_x\left(t\right) dt$、$\sigma_t^2 = \int \left(t - \mu_t\right)^2 P_x\left(t\right) dt$ | 類比機率 PDF 的期望值與標準差；頻域把 $x\left(t\right)$ 換成 $X\left(f\right)$ |
| 海森堡測不準原理 | $\sigma_t \sigma_f \ge \dfrac{1}{4\pi}$（條件：$\sqrt{\left|t\right|}\, x\left(t\right) \to 0$ as $\left|t\right| \to \infty$） | 數學本質為 FT 縮放性質；時域與頻域無法同時任意窄 |
| 高斯函數下限驗證 | $\int e^{-2\pi t^2} dt = 2^{-1/2}$、$\mu_t = 0$、$\int t^2 e^{-2\pi t^2} dt = 2^{-5/2}\pi^{-1}$ $\implies \sigma_t = \sigma_f = \dfrac{1}{\sqrt{4\pi}}$ | 依偶對稱＋Gamma 公式 $\Gamma\left(\frac{3}{2}\right) = \frac{\sqrt{\pi}}{2}$ 算出 $\sigma_t \sigma_f = \dfrac{1}{4\pi}$ |
| 保留下限的四種變形 | $A e^{-\pi t^2}$、$e^{-\pi \rho t^2}$、$e^{-\pi\left(t-t_0\right)^2}$、$e^{j u t} e^{-\pi t^2}$ | 振幅上下約消；縮放 $\frac{1}{\sqrt{\rho}} \cdot \sqrt{\rho} = 1$；平移不改標準差、純相位取模為 $1$ |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 消除旁瓣與 $10^{-5}$ 有限截斷近似（`TFW3.pdf` p. 86） | 第 7 集與 Ch. IV（`TFW4.pdf`）實作 Gabor Transform（以及含縮放參數 $\sigma$ 的快速演算法截斷寬度 $1.9143/\sqrt{\sigma}$） |
| 高斯函數為 FT 的 eigenfunction（時頻對稱性） | 第 7 集 Ch. III-E（`TFW3.pdf` pp. 98–104）Gabor Transform 的各項數學性質（積分還原、位移、調變、特例輸入 $\delta\left(t\right)$ 與 $1$ 的對稱表現） |
| 替代定義 $G_{x,1}\left(t, f\right)$ 的 $-\frac{t}{2}$ 相位修正項 | Ch. VIII（`TFW8.pdf`）時頻平面幾何變換與旋轉性質（rotation property）、分數傅立葉轉換（FRFT） |
| 測不準原理與時頻解析度權衡（$\sigma_t \sigma_f \ge \frac{1}{4\pi}$） | Ch. V–VII（`TFW5–7.pdf`）探討 Wigner Distribution Function、Cohen's Class 與 S Transform 如何突破固定窗寬的限制，以及 Ch. XII（`TFW12.pdf`）小波轉換的多解析度分析 |

---

## 附：本集一句話總結

> **Gabor Transform 以高斯函數作為 STFT 的窗函數，不僅因高斯函數是傅立葉轉換的特徵函數（無次級波峰）而徹底消除旁瓣、且能以 $10^{-5}$ 門檻截斷為有限區間實作，更在所有訊號中剛好達到海森堡測不準原理下限 $\sigma_t \sigma_f = \frac{1}{4\pi}$（且在振幅縮放、時間縮放、位移與調變下皆守恆），是同時兼顧時域與頻域解析度的最佳窗函數。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/27-3 錄影逐字稿（whisper large-v3-turbo，50:27）與講義 `TFW3.pdf`、`TFW_Write2.pdf`、`TFW2.pdf` 整理。*
