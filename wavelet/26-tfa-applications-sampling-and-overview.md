---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 26
lecture: 11/29-1（第十二週第一節）
date: 11/29
video: https://youtu.be/aXZwhKitcCU
notes: 講義 `TFW10.pdf`（X. Other Applications of Time-Frequency Analysis）pp. 310–314, 318–321, 326–332, 334–338（筆跡檔 `TFW_Write5.pdf` pp. 311–313, 332–335；另回顧 `TFW1.pdf` p. 19）
---

# 第 26 集 · 11/29-1：時頻分析應用總覽、高效取樣回顧與跨領域版圖 [▶ 影片](https://youtu.be/aXZwhKitcCU)

← 上一集：[25](25-filter-design-by-time-frequency-analysis.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[27](27-hilbert-huang-transform.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 26 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（14:37，whisper large-v3-turbo）＋ 講義 `TFW10.pdf` pp. 310–314, 318–321, 326–332, 334–338、`TFW_Write5.pdf` pp. 311–313, 332–335、`TFW1.pdf` p. 19
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／時評分析／食品分析／實際分析」，「傅立葉轉換」聽成「副業轉化／福利業轉發」，「取樣（點數）」聽成「取案／取壓／血壓」，「瞬時頻率隨時間變化」聽成「順時比率隨著世界變化」，「調變解調」聽成「條件解條」，「多工（multiplexing）」聽成「水晶程序」，「聲調辨識」聽成「神學的電視」，「語音訊號」聽成「雲西號」，「帕金森氏症」聽成「帕迪生死」，「加速規」聽成「加速鬼／家屬會」，「心電圖／腦電圖」聽成「信念圖／信天圖／老業圖」，「心律不整」聽成「信律不分」，「經濟訊號」聽成「基金系號」，「訊號處理」聽成「7號主義／信號主力」，「地震學／地質學／天文學／海洋學」聽成「體制旋／第一次學／鐵文學／海牙學」，「地震波振幅／震源」聽成「政府／征服／正月」，「聖嬰現象／冰河期」聽成「生意氣／病核心」，「Google 學術搜尋」聽成「Google 學術手續／同學是手續」，「小波轉換」聽成「小博長／小波傳」。以下正文一律依講義還原為正確術語，特別關鍵處另行標註。

> 這一集為第十二週 11/29 第一節（承接未收錄於 YouTube 播放清單的 11/22 課程），是整門課「時頻分析」後半章節（Ch. X）的收尾：前半段簡要回顧上週以**解析訊號轉換、成分分離與錯切／旋轉**將取樣點數從 $990 \to 812 \to 30$ 以下的作法，以及調變多工、中文聲調辨識與帕金森氏症步態偵測；後半段完整介紹 `10-6 Other Applications`——涵蓋生醫、金融（Fintech）、地震、地質、天文、海洋與通訊等「從海底到外太空」的跨領域應用，說明時頻分析尚未完全取代傅立葉轉換的運算量瓶頸，最後介紹研究文獻檢索工具（Google Scholar）並預告即將轉向希爾伯特－黃轉換（HHT）與小波轉換。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 上週回顧（一）：以時頻分析大幅縮減取樣點數](#1-上週回顧一以時頻分析大幅縮減取樣點數)
  - [1.1 分段音樂訊號的三階段比較：990 → 812 → 不到 30 點](#11-分段音樂訊號的三階段比較990--812--不到-30-點)
  - [1.2 時頻取樣四步驟與精確重建公式](#12-時頻取樣四步驟與精確重建公式)
- [2. 上週回顧（二）：調變多工、中文聲調辨識與帕金森氏症步態偵測](#2-上週回顧二調變多工中文聲調辨識與帕金森氏症步態偵測)
  - [2.1 調變、解調與多工](#21-調變解調與多工)
  - [2.2 語音訊號與中文四聲辨識](#22-語音訊號與中文四聲辨識)
  - [2.3 三軸加速規與帕金森氏症步態凍結偵測](#23-三軸加速規與帕金森氏症步態凍結偵測)
- [3. 時頻分析的跨領域應用（10-6 Other Applications）](#3-時頻分析的跨領域應用10-6-other-applications)
  - [3.1 生物醫學工程：心電圖、肌電圖與腦電圖](#31-生物醫學工程心電圖肌電圖與腦電圖)
  - [3.2 經濟與金融資料分析（Fintech）](#32-經濟與金融資料分析fintech)
  - [3.3 地震學、地質學、天文學與海洋學](#33-地震學地質學天文學與海洋學)
  - [3.4 通訊系統與頻率調變](#34-通訊系統與頻率調變)
  - [3.5 總覽：從海底到外太空的應用版圖](#35-總覽從海底到外太空的應用版圖)
- [4. 為何時頻分析尚未完全取代傅立葉轉換？](#4-為何時頻分析尚未完全取代傅立葉轉換)
- [5. 研究文獻蒐尋工具與後續章節預告](#5-研究文獻蒐尋工具與後續章節預告)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：第 25 集（11/8-3）結束於 Ch. IX 濾波器設計；隔週 11/15 校慶放假，11/22 上課內容（`TFW10.pdf` pp. 309–331）未收錄於 YouTube 播放清單，本集（11/29-1）先快速回顧 11/22 重點，再把 Ch. X 剩餘部分（pp. 332–338）講完並銜接下一單元。

| 主題 | 影片 | 講義 |
|---|---|---|
| 上週回顧：時頻取樣縮減點數（990 → 812 → < 30 點） | [▶ 00:00](https://youtu.be/aXZwhKitcCU?t=0) | `TFW10.pdf` pp. 310–314；`TFW_Write5.pdf` pp. 311–313；`TFW1.pdf` p. 19 |
| 上週回顧：調變解調、中文聲調辨識、帕金森氏症步態偵測 | [▶ 01:44](https://youtu.be/aXZwhKitcCU?t=104) | `TFW10.pdf` pp. 318–321, 326–331 |
| 10-6 跨領域應用：生醫（ECG/EMG/EEG）與金融經濟（Fintech） | [▶ 03:55](https://youtu.be/aXZwhKitcCU?t=235) | `TFW10.pdf` p. 332；`TFW_Write5.pdf` p. 332 |
| 10-6 跨領域應用：地震、地質、氣象、天文、海洋與通訊（FM） | [▶ 06:41](https://youtu.be/aXZwhKitcCU?t=401) | `TFW10.pdf` pp. 332–334；`TFW_Write5.pdf` p. 332 |
| 時頻分析尚未完全取代傅立葉轉換的原因與展望 | [▶ 12:25](https://youtu.be/aXZwhKitcCU?t=745) | 課堂口頭總結 |
| 附錄十三：Google 學術搜尋與課程進度轉場預告 | [▶ 13:05](https://youtu.be/aXZwhKitcCU?t=785) | `TFW10.pdf` pp. 335–338 |

---

## 1. 上週回顧（一）：以時頻分析大幅縮減取樣點數

[▶ 00:00](https://youtu.be/aXZwhKitcCU?t=0)

影片從上週（11/22）`10-1 Sampling Theory` 的收尾開始：利用錯切（shearing）、旋轉（rotation，whisper 原字幕誤記為 `Nomation`）等時頻幾何變換，把訊號在時頻平面上的外接面積縮到最小，就能大幅減少所需的取樣點數（`TFW10.pdf` p. 310）：

$$
\text{Number of sampling points} \approx \left(\text{Sum of areas of time-frequency distributions}\right) + \left(\text{number of extra parameters}\right)
$$

### 1.1 分段音樂訊號的三階段比較：990 → 812 → 不到 30 點

[▶ 00:14](https://youtu.be/aXZwhKitcCU?t=14) 老師回到第 1 集講過的三段式餘弦音樂訊號（`TFW1.pdf` p. 19；$t \in \left[0, 1.5\right]\text{ s}$，三段頻率依序為 $220\text{ Hz}$、$330\text{ Hz}$、$262\text{ Hz}$），比較三種取樣策略所對應的時頻面積：

1. **傳統均勻取樣（外接黃色大矩形）**：
   - 全程遷就最高頻率 $B = 330\text{ Hz}$（雙邊頻寬 $F = 660\text{ Hz}$），總時長 $T = 1.5\text{ s}$，至少需要 $1.5 \times 660 = 990$ 個取樣點。
2. **適應性取樣（階梯狀藍色外框）**（[▶ 00:23](https://youtu.be/aXZwhKitcCU?t=23)）：
   - 允許取樣間隔 $\Delta_t\left(t\right)$ 隨時間調整，外框貼合三段各自的正負頻率包絡線，總面積降為 $0.5 \times \left(440 + 660 + 524\right) = 812$ 個取樣點。
   > ⚠️ 逐字稿缺字：[▶ 00:14](https://youtu.be/aXZwhKitcCU?t=14)–`00:45` 原字幕將「990 個取樣點」聽成「就看 94 個取樣點」，將「藍色的線所框過去」聽成「男子的先不錯犯過去」，將「812 個取樣點」聽成「他來一次的取樣點」；對照 `TFW_Write1.pdf` p. 19 手寫標註之黃色矩形（$990$）與藍色階梯框（$812$）還原。
3. **時頻分解取樣（三個緊貼的紅色小框）**（[▶ 00:45](https://youtu.be/aXZwhKitcCU?t=45)）：
   - 先把 **$f < 0$ 的負頻率半平面消掉**（轉為解析訊號）；
   - 再把 **$f > 0$ 的部分分解成幾個獨立成分**（本例對應三段窄頻水平條紋），分別用緊貼各成分的紅色小框對每個成分單獨取樣；
   - 三個紅色小框的總面積加起來甚至**不到 $30$ 點**（因每段時寬僅 $0.5\text{ s}$、窄頻條紋高度遠小於 $20\text{ Hz}$），相較傳統的 $990$ 點或適應性取樣的 $812$ 點，點數縮減幅度極為驚人。
   > ⚠️ 逐字稿缺字：[▶ 00:58](https://youtu.be/aXZwhKitcCU?t=58)–`01:32` 原字幕將「$f < 0$ 的地方先把它消掉」聽成「小於迪的提法屁股把它強調」，將「$f > 0$ 的部分」聽成「A4 大於迪的部分」，將「紅色框框的面積」聽成「紅水滑滑的電機」。

### 1.2 時頻取樣四步驟與精確重建公式

為使未看過 11/22 課程的讀者也能完整理解上述「消掉 $f < 0$、拆成多成分、壓縮面積再取樣」的數學機制，依講義 `TFW10.pdf` pp. 311–314 與筆跡檔 `TFW_Write5.pdf` pp. 311–313 整理完整的四步驟推導：

**取樣四步驟**：

1. **解析訊號轉換（Analytic Signal Conversion）**：對實訊號 $x\left(t\right)$ 加上其希爾伯特轉換（Hilbert transform）$x_H\left(t\right)$ 作為虛部：
   $$
   x\left(t\right) \longrightarrow x_a\left(t\right) = x\left(t\right) + j x_H\left(t\right)
   $$
   其中希爾伯特轉換在頻域相當於乘上 $-j\,\operatorname{sgn}\!\left(f\right)$，即 $X_H\left(f\right) = X\left(f\right)\cdot\left(-j\,\operatorname{sgn}\!\left(f\right)\right)$，其中符號函數定義為：
   $$
   \operatorname{sgn}\!\left(f\right) = \begin{cases}
   1, & f > 0, \\
   0, & f = 0, \\
   -1, & f < 0.
   \end{cases}
   $$
   代入求 $x_a\left(t\right)$ 的傅立葉轉換：
   $$
   X_a\left(f\right) = X\left(f\right) + j X_H\left(f\right) = \left(1 + \operatorname{sgn}\!\left(f\right)\right) X\left(f\right) = \begin{cases}
   2 X\left(f\right), & f > 0, \\
   X\left(f\right), & f = 0, \\
   0, & f < 0.
   \end{cases}
   $$
   因為實訊號頻譜滿足共軛對稱 $X\left(f\right) = X^*\!\left(-f\right)$，負頻率並未攜帶新資訊；消去 $f < 0$ 後成為單邊帶（single sideband）複數訊號，未來只需取實部 $x\left(t\right) = \operatorname{Re}\!\left\{x_a\left(t\right)\right\}$ 即可無失真還原原訊號。

2. **成分分離（Separate the Components）**：利用時頻濾波（例如 Ch. IX 的分數傅立葉轉換 FRFT 濾波器）將 $f > 0$ 上的多成分訊號拆解為 $K$ 個獨立成分：
   $$
   x_a\left(t\right) = x_1\left(t\right) + x_2\left(t\right) + \dots + x_K\left(t\right)
   $$

3. **錯切或旋轉以最小化面積（Shearing / Rotation）**：對每個傾斜的成分 $x_k\left(t\right)$ 乘上對應的 chirp 訊號（垂直錯切，或使用 FRFT／線性正則轉換 LCT）將其「拉平」，把斜向條狀變成緊湊的水平矩形，使該成分的等效頻寬 $F_k$ 最小：
   $$
   y_k\left(t\right) = \exp\!\left(j 2\pi a_k t^2\right) x_k\left(t\right), \qquad k = 1, 2, \dots, K
   $$

4. **對各成分個別進行傳統取樣**：對壓縮後的 $y_k\left(t\right)$ 選取取樣間隔 $\Delta_{t,k} < \dfrac{1}{F_k}$：
   $$
   x_{d,k}\left[n\right] = y_k\!\left(n\Delta_{t,k}\right) = \exp\!\left(j 2\pi a_k n^2 \Delta_{t,k}^2\right) x_k\!\left(n\Delta_{t,k}\right), \qquad k = 1, 2, \dots, K
   $$

**重建四步驟**（`TFW10.pdf` p. 314）：

1. 以 $\mathrm{sinc}$ 內插重建每個拉平後的成分：
   $$
   y_k\left(t\right) = \sum_{n} x_{d,k}\left[n\right] \mathrm{sinc}\!\left(\frac{t}{\Delta_{t,k}} - n\right)
   $$
2. 乘上共軛 chirp 還原錯切：
   $$
   x_k\left(t\right) = \exp\!\left(-j 2\pi a_k t^2\right) y_k\left(t\right)
   $$
3. 加總所有成分得解析訊號：$x_a\left(t\right) = \sum_{k=1}^{K} x_k\left(t\right)$。
4. 取實部還原原始實訊號：$x\left(t\right) = \operatorname{Re}\!\left\{x_a\left(t\right)\right\}$。

> 【講義補充】`TFW10.pdf` pp. 315–317 進一步討論「時限訊號不可能同時頻限」定理，並透過威格納分布（WDF）的邊際性質推導在有限矩形區域 $\left[t_1, t_2\right] \times \left[f_1, f_2\right]$ 截斷時所犧牲的能量誤差比例，本集課堂未重複推導。

---

## 2. 上週回顧（二）：調變多工、中文聲調辨識與帕金森氏症步態偵測

### 2.1 調變、解調與多工

[▶ 01:44](https://youtu.be/aXZwhKitcCU?t=104) 老師簡要複習：時頻分析不僅能大幅降低訊號取樣點數，在通訊的**調變（modulation）、解調（demodulation）與多工（multiplexing）**上同樣極為有效——只要各訊號在二維時頻平面上佔據的面積總和不超過通道允許的「時間 $\times$ 頻寬」總面積，就能透過平移、縮放、錯切與旋轉把新訊號塞入原本一維頻譜看似已塞滿的時頻空隙中。

> 【講義補充】`TFW10.pdf` pp. 318–321 詳細展示利用 Gabor-Wigner 轉換與時頻空槽（unfilled T-F slot）進行多工的數值範例及面積條件 $\text{Allowed Time} \times \text{Allowed Bandwidth} \ge \sum_{k=1}^K A_k$；另 pp. 322–325（`10-3 Electromagnetic Wave Propagation`）以 LCT／Fresnel 轉換描述光波與雷達波在自由空間與球面透鏡中的傳播，兩部分皆為上週進度，本集未展開。

### 2.2 語音訊號與中文四聲辨識

[▶ 02:02](https://youtu.be/aXZwhKitcCU?t=122) 對應講義 `TFW10.pdf` pp. 329–331（`10-5 Music and Acoustic Signal Analysis`）。

中文語音具有第一聲、第二聲、第三聲、第四聲（與輕聲）等聲調差異。不同聲調對應的**瞬時頻率隨時間變化的軌跡**截然不同，因此可透過時頻分析精準辨識中文語音的聲調（見 `TFW10.pdf` p. 330 之典型曲線與 p. 331「ㄚ1、ㄚ2、ㄚ3、ㄚ4」實測時頻圖）：

| 聲調 | 瞬時頻率 $f\left(t\right)$ 隨時間變化趨勢 | 相對能量（`TFW10.pdf` p. 330） |
|---|---|---|
| 第一聲（陰平） | 維持平穩的高頻水平線 | 較大（large energy） |
| 第二聲（陽平） | 由低往高單調上升 | 中等（middle energy） |
| 第三聲（上聲） | 先下降至低谷再微微回升（V 字形） | 較小（small energy） |
| 第四聲（去聲） | 自高處急速往低頻下降 | 較大（large energy） |

### 2.3 三軸加速規與帕金森氏症步態凍結偵測

[▶ 02:55](https://youtu.be/aXZwhKitcCU?t=175) 對應講義 `TFW10.pdf` pp. 326–328（`10-3 Accelerometer Signal Analysis`，註：講義節號重複標為 10-3）。

透過穿戴式**三軸加速規（3-D accelerometer）**量測人體步行加速度，再搭配時頻分析（STFT），可用於照護**帕金森氏症（Parkinson's disease）**患者，即時偵測「**步態凍結（freezing of gait）**」（即患者原地走碎步的發作狀態；參考論文：Y. F. Chang, J. J. Ding et al., IEEE ISCAS 2014）：

- **正常步行（未發作時）**：步伐與一般人無異，大約每 $1\text{–}2\text{ s}$ 跨出一步；時頻圖上的能量集中在**低頻**（約 $0.5\text{–}3\text{ Hz}$，主要在 $1\text{ Hz}$ 附近），且因跨步幅度大、加速度峰值明顯，**能量很大**（`TFW10.pdf` p. 328 下圖中 $0\text{–}5\text{ s}$ 與 $9\text{–}13\text{ s}$ 的明亮低頻亮塊）。
- **步態凍結（走碎步發作時）**：患者每秒在原地急促踩踏許多小步，因此時頻圖上的**頻率顯著拉高**（約落於 $3\text{–}8\text{ Hz}$ 區間，`TFW10.pdf` p. 328 上圖黑橫線 $t \approx 6\text{–}8\text{ s}$ 對應處），但因步幅極小、加速度震盪幅度微弱，**能量明顯變小**。

監測系統只要偵測到「低頻高能量」突然轉變為「高頻低能量」的時頻特徵，就能即時判斷患者發作並發出求助或輔助提示。

---

## 3. 時頻分析的跨領域應用（10-6 Other Applications）

[▶ 03:55](https://youtu.be/aXZwhKitcCU?t=235) 進入本集新進度（`TFW10.pdf` pp. 332–334，`TFW_Write5.pdf` p. 332）。核心原則一句話即可概括：**凡是頻譜（瞬時頻率）會隨時間改變的訊號，都是時頻分析的用武之地。**

### 3.1 生物醫學工程：心電圖、肌電圖與腦電圖

[▶ 04:08](https://youtu.be/aXZwhKitcCU?t=248) 生物醫學工程（Biomedical Engineering）中的生理訊號包括**心電圖（ECG）**、**肌電圖（EMG）**與**腦電圖（EEG）**等：

- 健康人的心跳節律通常相當穩定；
- 但心臟病患的心跳頻率容易出現「時快時慢」的異常波動，即**心律不整（arrhythmia）**。
- 此類心電圖屬於典型的「瞬時頻率隨時間變化」訊號，透過時頻分析即可快速、直觀地偵測心律不整現象。

### 3.2 經濟與金融資料分析（Fintech）

[▶ 04:58](https://youtu.be/aXZwhKitcCU?t=298) 經濟資料分析（Economic Data Analysis；筆跡檔 `TFW_Write5.pdf` p. 332 旁註 **Fintech**）：

- **分析對象**：包括國家宏觀經濟指標（如國內生產毛額／經濟成長率）以及金融市場的股市指數與股價走勢。
- **為何適合時頻分析**：經濟時間序列同時疊加了**短期因素**與**長期因素**，並存在景氣循環週期，但週期長度與振幅並非恆定，因此文獻上常以時頻分析解析經濟訊號的時變週期結構。
- **【口頭】國內外就業現象對比**（[▶ 05:55](https://youtu.be/aXZwhKitcCU?t=355)）：老師指出臺灣目前較少人用訊號處理技術分析經濟金融資料，電機系修習訊號處理的學生畢業後多半進入學術界或科技／半導體產業；但在國外這是極為熱門的領域，許多訊號處理專業人才被**華爾街（Wall Street）**金融機構延攬，專門分析市場趨勢、預測未來漲跌，因此經濟與金融訊號分析也是訊號處理極具發展性的分支。

### 3.3 地震學、地質學、天文學與海洋學

[▶ 06:41](https://youtu.be/aXZwhKitcCU?t=401) 老師依序介紹投影片 `TFW10.pdf` p. 332 下半部的四個地球與太空科學領域：

- **【課堂討論】**老師先考現場同學：`S` 開頭的單字 **Seismology** 是什麼意思？同學猜錯，老師笑稱大家沒修過地震學，隨後公布正確翻譯（並見筆跡檔 `TFW_Write5.pdf` p. 332 手寫中譯）：
  - **Seismology**：地震學（`⚠️ 逐字稿缺字`：[▶ 07:01](https://youtu.be/aXZwhKitcCU?t=421) 原字幕誤將「地震學」聽成「體制旋」）
  - **Geology**：地質學
  - **Astronomy**：天文學
  - **Oceanography**：海洋學

> ⚠️ 待確認：[▶ 07:27](https://youtu.be/aXZwhKitcCU?t=447)–`08:25`（約 58 秒）因收音問題，whisper 產生無意義幻覺（`I don't know what you do / I'm home` 及「請不吝點讚訂閱轉發打賞支持明鏡與點點欄目」），推測為課堂互動或地震學開頭導言，待有需要時回聽原影片補齊。

接著老師逐一說明這幾個領域的訊號為何必須用時頻分析：

1. **地震學（Seismology）**（[▶ 08:25](https://youtu.be/aXZwhKitcCU?t=505)）：
   - 地震隨時可能發生且持續時間有限，因此地震波的**振幅**會隨時間劇烈改變；
   - 即使來自**同一個震源**的地震波，經過不同地質結構或不同傳播路徑後，到達測站的**頻率**也會不同。地震波無論振幅還是頻率皆呈現明顯的時變特性。
2. **地質學（Geology）與氣象學（Meteorology，【口頭】補充）**（[▶ 09:09](https://youtu.be/aXZwhKitcCU?t=549)）：地質探測與氣象觀測訊號的瞬時頻率同樣隨時間變化。
3. **天文學（Astronomy）**（[▶ 09:26](https://youtu.be/aXZwhKitcCU?t=566)）：觀測**超新星（supernova）**或其他天體訊號時，訊號不可能從 $t = -\infty$ 持續到 $t = +\infty$，而是呈間歇性「一小段一小段」出現，非平穩特性鮮明。
4. **海洋學（Oceanography）**（[▶ 09:49](https://youtu.be/aXZwhKitcCU?t=589)）：
   - 海洋水溫、潮汐與海平面高度變化在**短期**雖具近似週期性（如以日或月為週期）；
   - 但從**長期**來看，與全球氣候變遷緊密相關，例如**聖嬰現象（El Niño）**以及更長尺度的**冰河期（ice age）**循環，其頻率隨時間並不穩定，必須透過時頻分析才能看清不同時間尺度上的演變。

> 【講義補充】`TFW10.pdf` p. 333 另展示**福爾摩沙衛星三號（FORMOSAT-3）**於 2006.5–2011 年間電力訊號的 STFT 分析圖（C. J. Fong, J. J. Ding et al., 2012；筆跡檔 `TFW_Write5.pdf` p. 333 上方另手繪早期方波與後期正弦波變化示意），本集影片未針對該頁展開細講。

### 3.4 通訊系統與頻率調變

[▶ 10:58](https://youtu.be/aXZwhKitcCU?t=658) 對應 `TFW10.pdf` p. 332 之 **Communication and Spread Spectrum Analysis**。

通訊系統中廣泛使用**頻率調變（frequency modulation, FM）**（以數位頻移鍵控 FSK 概念舉例）：用不同的載波頻率代表要傳輸的不同資料位元——例如傳送位元 `1` 時使用較高頻率，傳送位元 `0` 時使用較低頻率。

> ⚠️ 逐字稿缺字：[▶ 11:22](https://youtu.be/aXZwhKitcCU?t=682) 原字幕兩處皆寫為「傳輸 1」（「傳輸 1 的時候我們就有比較高的頻率，傳輸 1 的時候就有比較低的頻率」），依前後對比語意，後者應為「傳輸 0」。

既然載波頻率會隨著所傳送的資料序列不斷切換，通訊訊號本質上就是瞬時頻率隨時間變動的訊號，自然也是時頻分析的重要應用場域。

### 3.5 總覽：從海底到外太空的應用版圖

[▶ 11:40](https://youtu.be/aXZwhKitcCU?t=700) 對應講義 `TFW10.pdf` p. 334（《時頻分析的應用範圍》示意圖）。

老師表示，每當有人問他「時頻分析到底有什麼用？」時，他常直接展示 p. 334 這張總覽圖——應用尺度橫跨**從深海地殼（超過 $1000\text{ m}$ 深的海底 ocean crust）到外太空（超過 $700\text{ km}$ 高空的人造衛星與天文觀測）**，涵蓋：

- **深海與地底**：海洋學（oceanography）、海洋地殼（ocean crust）、地質學（geology）；
- **生物與人類生活**：動物發聲（圖中鯨魚的 vocal signal）、人類語音訊號（vocal signal）與心電圖（ECG）；
- **大氣與太空**：無線與衛星通訊（communication）、人造衛星訊號（satellite）、天文學（astronomy）。

---

## 4. 為何時頻分析尚未完全取代傅立葉轉換？

[▶ 12:25](https://youtu.be/aXZwhKitcCU?t=745)

【口頭】既然時頻分析的應用如此廣泛、幾乎所有真實訊號的頻率都會隨時間改變，為什麼現階段它還沒有完全取代傳統的傅立葉轉換（Fourier transform）？

- **核心瓶頸**：**運算量（computational complexity）與運算速度**。一維快速傅立葉轉換（FFT）極快，而二維時頻分布的計算負擔相對大得多。
- **未來展望**：隨著軟體演算法優化與硬體計算能力快速進步，一旦運算速度的門檻被克服，未來幾乎所有傳統傅立葉轉換（特別是頻譜分析相關）的應用，都有機會全面由時頻分析取代。

---

## 5. 研究文獻蒐尋工具與後續章節預告

### 5.1 附錄十三：Google 學術搜尋（`TFW10.pdf` pp. 335–338）

[▶ 13:05](https://youtu.be/aXZwhKitcCU?t=785) 時頻分析（Ch. I–X）講完之後，老師特別提醒同學參考講義後方的「附錄十三：幾個常見的資料蒐尋方法」（`TFW10.pdf` pp. 335–338），其中最重要的是第 (1) 項 **Google 學術搜尋（Google Scholar，`http://scholar.google.com.tw/`）**：

- **【口頭】老師的觀察與叮嚀**（[▶ 13:22](https://youtu.be/aXZwhKitcCU?t=802)）：根據老師的了解，許多同學在大學做專題、甚至直到進研究所之前，有一半以上還不會主動使用 Google 學術搜尋，往往習慣等教授或學長姐把 paper 找好、直接 copy PDF 檔案給自己看；但做研究必須具備自主查文獻的能力，只要網路上有電子版的書籍或論文，在 Google Scholar 輸入關鍵字、期刊名或作者幾乎都能查到，務必善加利用。

> 【講義補充】`TFW10.pdf` pp. 336–338 另整理了其餘 11 項實務資源與研究習慣：(2) IEEE Xplore、(3) Wikipedia、(4) GitHub 搜尋程式碼、(5) ChatGPT、(6) EqWorld 數學百科、(7)–(9) 臺大圖書館館藏／館際查詢／電子書、(10) SCI 期刊查詢方式、(11)–(12) 入門深入學習的閱讀順序建議（書籍 ＞ review／survey／tutorial 論文 ＞ journal papers ＞ conference papers，並依 title、abstract 與他人引用描述決定精讀或略讀），本集課堂未逐條展開。

### 5.2 課程後半轉場預告

[▶ 14:05](https://youtu.be/aXZwhKitcCU?t=845) 老師為課程前半段作結並預告後續安排：

1. 關於**時頻分析**的主要章節（Ch. I–X）至此告一段落；
2. 由於本課程名稱為《時頻分析與小波轉換》，後半學期將花時間深入介紹**小波轉換（Wavelet Transform，Ch. XII–XV）**；
3. 但在正式進入小波轉換之前，會先花**一個禮拜的時間**講授一個承先啟後的重要主題——影片於 `14:37` 結束，緊接著第 27 集（11/29-2）隨即切入 **Ch. XI 希爾伯特－黃轉換（Hilbert-Huang Transform, HHT）**（`TFW11.pdf` pp. 339–370）。

---

## 6. 一頁速查表

### 時頻分析高效取樣四步驟與重建（`TFW10.pdf` pp. 310–314）

| 階段 | 步驟與公式 | 關鍵推導／物理意義 |
|---|---|---|
| 核心準則 | $N \approx \sum_k \text{Area}_k + N_{\text{param}}$ | 取樣點數下限 $\approx$ 各成分時頻外接面積總和 $+$ 額外參數個數 |
| 取樣 Step 1 | $x_a\left(t\right) = x\left(t\right) + j x_H\left(t\right)$ | 實訊號滿足 $X\left(f\right) = X^*\!\left(-f\right)$，故 $X_a\left(f\right) = \left(1 + \operatorname{sgn}\!\left(f\right)\right) X\left(f\right)$ 消去冗餘的 $f < 0$ 半平面 |
| 取樣 Step 2 | $x_a\left(t\right) = \sum_{k=1}^K x_k\left(t\right)$ | 以時頻濾波（如 FRFT 濾波器）將 $f > 0$ 分離為 $K$ 個獨立成分 |
| 取樣 Step 3 | $y_k\left(t\right) = \exp\!\left(j 2\pi a_k t^2\right) x_k\left(t\right)$ | 以錯切（chirp multiplication）／旋轉（FRFT, LCT）拉平傾斜成分，極小化各成分頻寬 $F_k$ 與面積 |
| 取樣 Step 4 | $x_{d,k}\left[n\right] = y_k\!\left(n\Delta_{t,k}\right),\ \Delta_{t,k} < \dfrac{1}{F_k}$ | 對每個壓縮後的成分個別套用傳統取樣定理（例題一：$990 \to 812 \to < 30$ 點） |
| 精確重建 | $\mathrm{sinc}$ 內插 $\to$ 乘 $e^{-j2\pi a_k t^2}$ $\to$ 加總 $\to \operatorname{Re}\!\left\{x_a\left(t\right)\right\}$ | 依序逆轉取樣、錯切、成分分離與解析訊號轉換，無失真還原實訊號 $x\left(t\right)$ |

### 本集各領域訊號的時頻特徵對照（`TFW10.pdf` pp. 326–334）

| 應用領域 | 代表訊號 | 時頻特徵（為何需要時頻分析） |
|---|---|---|
| 語音／聲學 | 中文一至四聲 | 一聲高平、二聲上升、三聲先降後升、四聲急降，且能量大小不同 |
| 穿戴生醫（加速規） | 帕金森氏症步態 | 正常步行：低頻（$\sim 1\text{ Hz}$）大能量；步態凍結（碎步）：高頻（$\sim 3\text{–}8\text{ Hz}$）小能量 |
| 臨床生醫 | ECG / EMG / EEG | 心律不整使心跳頻率時快時慢，可用時頻圖即時偵測異常 |
| 經濟／金融（Fintech） | GDP、股價指數 | 混合短期波動與長期景氣循環，週期隨時間變動 |
| 地震／地質／氣象 | 地震波、地質與氣象資料 | 地震波突發（振幅時變），且同震源經不同路徑呈現不同頻率 |
| 天文／海洋 | 超新星、潮汐、海溫與海平面 | 天文訊號分段出現；海洋長期受聖嬰現象與冰河期影響，頻率非恆定 |
| 通訊系統 | FM／FSK 訊號 | 以不同頻率編碼不同資料位元（如高頻表 `1`、低頻表 `0`），頻率隨資料時變 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 解析訊號與希爾伯特轉換 $x_a\left(t\right) = x\left(t\right) + j x_H\left(t\right)$ | 第 27 集起 Ch. XI（`TFW11.pdf` pp. 339–341）希爾伯特－黃轉換（HHT）直接以希爾伯特轉換定義瞬時頻率，完全脫離傅立葉轉換架構 |
| 「花一個禮拜介紹完再進小波轉換」預告 | 第 27–29 集講授 Ch. XI HHT，隨後進入 Ch. XII–XV（`TFW12–15.pdf`）連續與離散小波轉換（CWT / DWT） |
| 跨領域多尺度訊號（經濟、生醫、地震、海洋） | Ch. XI HHT（非線性非平穩時間序列分析）與 Ch. XV 小波轉換應用（壓縮、去噪、生醫與影像處理） |
| 運算量瓶頸決定實務取代進度 | Ch. XIV 快速小波轉換（filter bank / $O\left(N\right)$ 複雜度）展現為何小波轉換在壓縮與實務系統中極具效率 |

---

## 附：本集一句話總結

> **只要訊號的頻譜隨時間變化，就能利用時頻分解與幾何變換大幅縮減取樣點數，並將時頻分析廣泛應用於從深海地質、生醫金融到通訊太空的各類非平穩訊號；隨著軟硬體算力突破，時頻分析正逐步邁向全面取代傳統傅立葉轉換，接下來課程將先介紹希爾伯特－黃轉換，再進入小波轉換。**

---

## ⚠️ 待確認清單

1. [▶ 07:27](https://youtu.be/aXZwhKitcCU?t=447) `07:27–08:25` 區間（約 58 秒）因收音異常，whisper 出現英文與宣傳語幻覺（`I don't know what you do / I'm home`、「請不吝點讚訂閱轉發打賞支持明鏡與點點欄目」），推測為課堂互動或地震學開頭說明，待需確認原話時回聽影片查核。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/29-1 錄影逐字稿（whisper large-v3-turbo，14:37）與講義 `TFW10.pdf`、`TFW_Write5.pdf`、`TFW1.pdf` 整理。*
