---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 16
lecture: 10/18-4（第六週第四節）
date: 10/18
video: https://youtu.be/QdlyKbl4rv4
notes: 講義 `TFW6.pdf`（VI. Other Time-Frequency Distributions）pp. 177–185（筆跡檔 `TFW_Write3.pdf` pp. 177–185）；複習 `TFW5.pdf` pp. 143, 147、`TFW3.pdf` p. 88
---

# 第 16 集 · 10/18-4：Cohen's Class 分布與模糊函數（Ambiguity Function） [▶ 影片](https://youtu.be/QdlyKbl4rv4)

← 上一集：[15](15-windowed-wdf-and-cross-term-analysis.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[17](17-cohens-class-kernels-and-windowed-wdf.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 16 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（25:51，whisper large-v3-turbo）＋ 講義 `TFW6.pdf` pp. 177–185、`TFW_Write3.pdf` pp. 177–185（並對照 `TFW5.pdf` pp. 143, 147、`TFW3.pdf` p. 88）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析／時頻分布」常聽成「視頻分析／視頻分級／指令分析／時評分布」，「Wigner distribution（維格納分布）」聽成「威格納／韋格納／維格拉分部／微軟增幅／微格納分布」，「STFT（short-time Fourier transform）」聽成「秋泰伏利又成功／休泰伏列轉峰／休泰副葉存貌」，「Cohen's class distribution」聽成「COPEN法師的領域優勢／Covet class／同性化石的離群出群／cohade class／Corpay Plus Intribution／Cohate Plus的地區不詢／Corphek-Pass Ditch Lution」，「ambiguity function」聽成「Empigual Divide／Abiguity翻訊／NQT翻譯／FQ／Ammigure Divunction／MQ的地方／ability function／epidue divash／Eguality翻訊／Apiguality Function」，「auto-correlation function」聽成「Otoconnection發行／Auto-Collection發行／auto-correction」，「auto-term」聽成「奧多騰／奥托腾／AUTOTON／Auto-Turn」，「cross-term」聽成「投資／Course-Term／Coshton／扣斯腾／TOS-TEN／posedent／Colston／TOSTON／投石燈／Costent／酷斯特／Post-Term」，「Fourier transform」聽成「複列／複裂／副業／浮力／弗力轉換」，「inverse」聽成「Ymerge／Emerge」，「modulation」聽成「magulation／majulation／Midulation」，「phase」聽成「廢詞／Face」，「$\tau$」聽成「逃走／軌軸／濤軸／TOW」，「$\eta$」聽成「伊塔／一台／地塔／Gita」，「low-pass (mask / passband / stopband)」聽成「LowPath／Low-Pas／FacePay／Placebank／Startbank／xban／沈山洞巴斯貼斯克／Low-Pass Basic」，「conjugation」聽成「Candagation／condication」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集正式進入第六章「其他時頻分布（Other Time-Frequency Distributions）」。先確立評估一個優良時頻分析方法的**四大目標**（高清晰度、避免 cross-term、低運算量、良好數學性質），接著深入剖析 **Cohen's Class 分布**背後的關鍵橋樑——**模糊函數（Ambiguity Function, AF）**：透過單成分與雙成分高斯訊號的完整推導，證明在 AF 平面上 **auto-term 永遠集中在原點附近、cross-term 永遠遠離原點**，最終自然導出 Cohen's Class 分布的核心作法——先轉到 AF 平面乘上一個**二維低通遮罩 $\Phi\left(\tau, \eta\right)$** 濾除 cross-term，再轉換回時頻平面。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 時頻分析方法的四大設計目標](#1-時頻分析方法的四大設計目標)
- [2. 模糊函數（Ambiguity Function）的定義與定位](#2-模糊函數ambiguity-function的定義與定位)
  - [2.1 從訊號自相關函數出發：WDF 與 AF 的對稱關係](#21-從訊號自相關函數出發wdf-與-af-的對稱關係)
  - [2.2 AF 與 WDF 之間的轉換路徑](#22-af-與-wdf-之間的轉換路徑)
  - [2.3 為何 AF 嚴格來說不是時頻分布，卻極其重要？](#23-為何-af-嚴格來說不是時頻分布卻極其重要)
- [3. 單一成分高斯訊號的 AF：永遠集中在原點](#3-單一成分高斯訊號的-af永遠集中在原點)
  - [3.1 訊號模型與時頻平面上的中心位置](#31-訊號模型與時頻平面上的中心位置)
  - [3.2 傅立葉對偶直覺：位移變調變，振幅位置不變](#32-傅立葉對偶直覺位移變調變振幅位置不變)
  - [3.3 完整數學推導與絕對值分析](#33-完整數學推導與絕對值分析)
- [4. 雙成分高斯訊號的 AF：Auto-Term 靠原點、Cross-Term 遠離原點](#4-雙成分高斯訊號的-afauto-term-靠原點cross-term-遠離原點)
  - [4.1 雙成分訊號在 WDF 中的表現（回顧）](#41-雙成分訊號在-wdf-中的表現回顧)
  - [4.2 AF 展開：兩項 Auto-Term 與兩項 Cross-Term](#42-af-展開兩項-auto-term-與兩項-cross-term)
  - [4.3 Cross-Term 的位置分析與餘弦訊號實例](#43-cross-term-的位置分析與餘弦訊號實例)
  - [4.4 WDF 與 AF 的幾何對照與核心結論](#44-wdf-與-af-的幾何對照與核心結論)
- [5. Cohen's Class 分布：以 AF 低通濾波去除 Cross-Term](#5-cohens-class-分布以-af-低通濾波去除-cross-term)
  - [5.1 課堂推想：在 AF 平面加上低通遮罩](#51-課堂推想在-af-平面加上低通遮罩)
  - [5.2 Cohen's Class 分布的正式定義與計算流程](#52-cohens-class-分布的正式定義與計算流程)
  - [5.3 核心精神與特例還原](#53-核心精神與特例還原)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼與現行新版講義有固定偏移——第五章少 20 頁（課堂報的 p. 123、p. 127 對應新版 `TFW5.pdf` p. 143、p. 147）；因第五章末新增了 2 頁附錄八，第六章少 22 頁（課堂報的 p. 156、p. 158、p. 159 對應新版 `TFW6.pdf` p. 178、p. 180、p. 181）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 時頻分析四大設計目標與 STFT / WDF 權衡 | [▶ 00:00](https://youtu.be/QdlyKbl4rv4?t=0) | `TFW6.pdf` p. 177 |
| 模糊函數（AF）定義、與 WDF 之轉換關係與定位 | [▶ 01:03](https://youtu.be/QdlyKbl4rv4?t=63) | `TFW5.pdf` p. 143、`TFW6.pdf` p. 178 |
| 單成分高斯訊號的 AF：直覺解釋與完整推導 | [▶ 04:45](https://youtu.be/QdlyKbl4rv4?t=285) | `TFW6.pdf` pp. 178–179、`TFW_Write3.pdf` pp. 178–179、`TFW3.pdf` p. 88 |
| 雙成分高斯訊號的 AF：Auto-Term 與 Cross-Term 空間分離 | [▶ 12:54](https://youtu.be/QdlyKbl4rv4?t=774) | `TFW6.pdf` pp. 180–183、`TFW_Write3.pdf` pp. 180–182、`TFW5.pdf` p. 147 |
| Cohen's Class 分布定義與低通遮罩濾除 Cross-Term | [▶ 21:09](https://youtu.be/QdlyKbl4rv4?t=1269) | `TFW6.pdf` pp. 184–185、`TFW_Write3.pdf` pp. 182, 184 |

---

## 1. 時頻分析方法的四大設計目標

[▶ 00:00](https://youtu.be/QdlyKbl4rv4?t=0)

【口頭】近半個世紀以來，學界針對時頻分析（time-frequency analysis）陸續提出了許多新方法（對應先前介紹的「時頻分析大家族」總表，`TFW1.pdf` p. 31）。進入第六章（`TFW6.pdf` p. 177），我們先歸納設計並評斷一個優良時頻分析方法的**四項指標（Requirements for time-frequency analysis）**：

1. **高清晰度（higher clarity）**
2. **避免交叉項干擾（avoid cross-term）**
3. **較少的運算時間（less computation time）**
4. **良好的數學性質（good mathematical properties）**

### 既有方法的取捨（Tradeoff）

前兩項目標之間存在本質上的**權衡（tradeoff）**：

- **韋格納分布函數（Wigner distribution function, WDF）**：能達到目標 (1) 高清晰度，但因非線性而無法滿足目標 (2)（會產生嚴重的 cross-term）。
- **短時傅立葉轉換（Short-Time Fourier Transform, STFT）**：能達到目標 (2)（線性、無 cross-term），但受限於窗函數寬度而無法滿足目標 (1)（清晰度較差）。

當我們設法同時兼顧目標 (1) 與 (2) 之後，還希望能把計算量控制在合理範圍內（目標 3），並且保留越多優良的數學性質越好（目標 4）。

> 【講義補充】`TFW6.pdf` p. 177 列出本章主要參考文獻：S. Qian and D. Chen, *Joint Time-Frequency Analysis: Methods and Applications*, Chap. 6, Prentice Hall, 1996。

---

## 2. 模糊函數（Ambiguity Function）的定義與定位

[▶ 01:03](https://youtu.be/QdlyKbl4rv4?t=63)

接下來介紹的第一個重要方法，是西元 1966 年提出的 **Cohen's Class 分布（Cohen's class distribution）**。在正式寫出 Cohen's Class 的定義之前，我們必須先徹底掌握與它關係極為密切的**模糊函數（Ambiguity Function, AF）**。

【課堂討論】[▶ 01:34](https://youtu.be/QdlyKbl4rv4?t=94) 老師先問同學英文單字 *ambiguity* 的中文意思，同學回答「**模糊不清的意思**」，老師肯定並記下同學學號加分。

### 2.1 從訊號自相關函數出發：WDF 與 AF 的對稱關係

[▶ 02:05](https://youtu.be/QdlyKbl4rv4?t=125) 回顧第五章的關聯圖（`TFW5.pdf` p. 143，課堂報舊版 p. 123）：給定訊號 $x\left(t\right)$，先構造**訊號自相關函數（signal auto-correlation function）**：

$$
C_x\left(t, \tau\right) = x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)
$$

$C_x\left(t, \tau\right)$ 含有兩個變數 $t$ 與 $\tau$：

- **沿著 $\tau$ 軸做傅立葉轉換（$\mathrm{FT}_{\tau \to f}$）** $\implies$ 得到 **WDF**：
  $$
  W_x\left(t, f\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\, d\tau
  $$
- **沿著 $t$ 軸做傅立葉轉換（$\mathrm{FT}_{t \to \eta}$）** $\implies$ 得到 **Ambiguity Function（AF）**（`TFW6.pdf` p. 178）：
  $$
  A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt
  $$

> ⚠️ 逐字稿缺字：[▶ 02:36](https://youtu.be/QdlyKbl4rv4?t=156) 原字幕將 $t$ 與 $\tau$ 都聽成「Tao」（「除了這個 Tao 以外，是不是還有 Tao？……並不是 Tao，而是 Tao」），依講義 `TFW5.pdf` p. 143 與 `TFW6.pdf` p. 178 還原為「除了 $\tau$ 以外還有 $t$；若傅立葉轉換對象不是 $\tau$ 而是 $t$，得到的就是 AF」。

因此，AF 與 WDF 剛好是對 $C_x\left(t, \tau\right)$ 的**另一個軸**做傅立葉轉換的結果。

### 2.2 AF 與 WDF 之間的轉換路徑

[▶ 03:06](https://youtu.be/QdlyKbl4rv4?t=186) 【口頭】符號 $\eta$ 外觀很像英文字母 $n$，念作 *eta*。由 `TFW5.pdf` p. 143 的關聯圖可知，從 $A_x\left(\tau, \eta\right)$ 回到 $W_x\left(t, f\right)$ 只需兩步：

1. **先沿 $\eta$ 軸做反傅立葉轉換（$\mathrm{IFT}_{\eta \to t}$）**：還原出 $C_x\left(t, \tau\right)$；
2. **再沿 $\tau$ 軸做正向傅立葉轉換（$\mathrm{FT}_{\tau \to f}$）**：即得 $W_x\left(t, f\right)$。

寫成路徑圖與積分式即為：

$$
x\left(t\right) \longrightarrow C_x\left(t, \tau\right)
\begin{cases}
\xrightarrow{\ \mathrm{FT}_{\tau \to f}\ } W_x\left(t, f\right) \\
\xrightarrow{\ \mathrm{FT}_{t \to \eta}\ } A_x\left(\tau, \eta\right) \xrightarrow{\ \mathrm{IFT}_{\eta \to t}\text{，再 }\mathrm{FT}_{\tau \to f}\ } W_x\left(t, f\right)
\end{cases}
$$

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} A_x\left(\tau, \eta\right) \exp\!\left(j 2\pi \left(\eta t - \tau f\right)\right)\, d\eta\, d\tau
$$

### 2.3 為何 AF 嚴格來說不是時頻分布，卻極其重要？

[▶ 03:38](https://youtu.be/QdlyKbl4rv4?t=218) 【口頭】**AF 算不算一種時頻分析？**

- **嚴格來講不算**：所謂時頻分布，兩個座標軸必須分別代表「時間 $t$」與「頻率 $f$」；但 AF 的兩個軸是 $\left(\tau, \eta\right)$，兩者都不是絕對時間或絕對頻率。
- **為何訊號處理上極其重要**：AF 不僅與 Cohen's Class 分布密切相關，更擁有一個關鍵特性——**能夠將自相關函數展開後的 auto-term 與 cross-term 在空間上徹底分離**。

---

## 3. 單一成分高斯訊號的 AF：永遠集中在原點

[▶ 04:45](https://youtu.be/QdlyKbl4rv4?t=285)

對應講義 `TFW6.pdf` pp. 178–179（課堂報舊版 p. 156）與筆跡檔 `TFW_Write3.pdf` pp. 178–179。

### 3.1 訊號模型與時頻平面上的中心位置

考慮一個經過**時間位移（time-shifting）**、**頻率調變（modulation / frequency-shifting）**與**縮放（scaling）**的高斯函數（Gaussian function）：

$$
x\left(t\right) = \exp\!\left[-\alpha \pi \left(t - t_0\right)^2 + j 2\pi f_0 t\right], \qquad \alpha > 0
$$

各參數的物理意義（[▶ 06:00](https://youtu.be/QdlyKbl4rv4?t=360)）：
- 原始標準高斯函數為 $e^{-\pi t^2}$，無論在時域還是頻域，其能量最大值都落在 $0$（中心時間 $t = 0$、中心頻率 $f = 0$）；
- $t_0$：時間位移量，將中心時間移至 $t = t_0$；
- $f_0$：頻率調變量，將中心頻率移至 $f = f_0$；
- $\alpha$：時間縮放因子（調整高斯波形寬窄）。

> ⚠️ 逐字稿缺字：[▶ 06:30](https://youtu.be/QdlyKbl4rv4?t=390) 原字幕誤記「中心頻率也是在 $f$ 等於 1 的地方」，應為 $f = 0$（標準高斯函數 $e^{-\pi t^2}$ 的傅立葉轉換是 $e^{-\pi f^2}$，峰值在 $f = 0$）。

### 3.2 傅立葉對偶直覺：位移變調變，振幅位置不變

[▶ 07:36](https://youtu.be/QdlyKbl4rv4?t=456) 【口頭】在實際動手積分前，我們就能用傅立葉轉換的基本性質預測結果：

1. 依 STFT 與 WDF 的時移與頻移性質，由於 $x\left(t\right)$ 的中心在 $\left(t_0, f_0\right)$，其 WDF 結果 $W_x\left(t, f\right)$ 的能量會集中成一個**以 $\left(t_0, f_0\right)$ 為中心的橢圓區域**。
2. 另一方面，$A_x\left(\tau, \eta\right)$ 與 $W_x\left(t, f\right)$ 之間沿著兩個座標軸都呈現**傅立葉（與反傅立葉）轉換的對偶關係**。
3. 回想《信號與系統》的位移—調變對偶性：**在一個域做位移（shifting），在對偶域只會變成調變（modulation，乘上純相位因子）**，並不會改變振幅的分布位置！
4. 因此，無論 $W_x\left(t, f\right)$ 被移到哪個 $\left(t_0, f_0\right)$，其對應的 $\left|A_x\left(\tau, \eta\right)\right|$ 的中心位置**一律維持在原點 $\left(0, 0\right)$**。

### 3.3 完整數學推導與絕對值分析

[▶ 09:12](https://youtu.be/QdlyKbl4rv4?t=552) 下面直接將 $x\left(t\right) = \exp\!\left[-\alpha \pi \left(t - t_0\right)^2 + j 2\pi f_0 t\right]$ 代入 AF 定義進行逐步計算（`TFW6.pdf` p. 178、`TFW_Write3.pdf` p. 178）：

**Step 1：代入 $x\!\left(t + \dfrac{\tau}{2}\right)$ 與 $x^*\!\left(t - \dfrac{\tau}{2}\right)$**

$$
A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} e^{-\alpha\pi\left(t + \frac{\tau}{2} - t_0\right)^2 + j 2\pi f_0 \left(t + \frac{\tau}{2}\right)} \cdot e^{-\alpha\pi\left(t - \frac{\tau}{2} - t_0\right)^2 - j 2\pi f_0 \left(t - \frac{\tau}{2}\right)} \cdot e^{-j 2\pi t \eta}\, dt
$$

**Step 2：合併指數項**

利用代數恆等式 $\left(a + b\right)^2 + \left(a - b\right)^2 = 2a^2 + 2b^2$（令 $a = t - t_0$、$b = \dfrac{\tau}{2}$），以及虛部指數相減 $j 2\pi f_0\!\left[\left(t + \frac{\tau}{2}\right) - \left(t - \frac{\tau}{2}\right)\right] = j 2\pi f_0 \tau$，得：

$$
A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} e^{-\alpha\pi\left[2\left(t - t_0\right)^2 + \frac{\tau^2}{2}\right] + j 2\pi f_0 \tau} \cdot e^{-j 2\pi t \eta}\, dt
$$

**Step 3：變數變換 $u = t - t_0$（故 $t = u + t_0$，$dt = du$）**

（講義以原符號 $t$ 重寫啞變數，此處以 $u$ 區分更清晰）：

$$
A_x\left(\tau, \eta\right) = \int_{-\infty}^{\infty} e^{-\alpha\pi\left(2 u^2 + \frac{\tau^2}{2}\right) + j 2\pi f_0 \tau} \cdot e^{-j 2\pi u \eta}\, e^{-j 2\pi t_0 \eta}\, du
$$

將與積分變數 $u$ 無關的項提出積分外：

$$
A_x\left(\tau, \eta\right) = \exp\!\left(-\pi \frac{\alpha \tau^2}{2}\right) \exp\!\left[j 2\pi\left(f_0 \tau - t_0 \eta\right)\right] \int_{-\infty}^{\infty} e^{-2\alpha\pi u^2 - j 2\pi \eta u}\, du
$$

**Step 4：套用高斯積分公式（`TFW3.pdf` p. 88，見筆跡檔 `TFW_Write3.pdf` p. 178 標註 `page 88`）**

由標準高斯積分公式 $\displaystyle\int_{-\infty}^{\infty} e^{-\left(a u^2 + b u\right)}\, du = \sqrt{\frac{\pi}{a}}\, e^{\frac{b^2}{4a}}$，代入 $a = 2\alpha\pi$、$b = j 2\pi\eta$：

$$
\int_{-\infty}^{\infty} e^{-2\alpha\pi u^2 - j 2\pi \eta u}\, du = \sqrt{\frac{\pi}{2\alpha\pi}} \exp\!\left(\frac{\left(j 2\pi \eta\right)^2}{4\left(2\alpha\pi\right)}\right) = \sqrt{\frac{1}{2\alpha}} \exp\!\left(-\pi \frac{\eta^2}{2\alpha}\right)
$$

**Step 5：合併得到最終結果**

$$
A_x\left(\tau, \eta\right) = \sqrt{\frac{1}{2\alpha}} \exp\!\left[-\pi\!\left(\frac{\alpha \tau^2}{2} + \frac{\eta^2}{2\alpha}\right)\right] \exp\!\left[j 2\pi\left(f_0 \tau - t_0 \eta\right)\right]
$$

**取絕對值分析**（[▶ 10:23](https://youtu.be/QdlyKbl4rv4?t=623)，`TFW_Write3.pdf` pp. 178–179）：

由於純相位因子 $\left|\exp\!\left[j 2\pi\left(f_0 \tau - t_0 \eta\right)\right]\right| = 1$，取絕對值後 $t_0$ 與 $f_0$ 的影響完全消失：

$$
\left|A_x\left(\tau, \eta\right)\right| = \sqrt{\frac{1}{2\alpha}} \exp\!\left[-\pi\!\left(\frac{\alpha \tau^2}{2} + \frac{\eta^2}{2\alpha}\right)\right]
$$

（筆跡檔 `TFW_Write3.pdf` p. 178 寫為 $\sqrt{2\alpha}\left|A_x\left(\tau, \eta\right)\right| = e^{-\pi\left(\frac{\alpha \tau^2}{2} + \frac{\eta^2}{2\alpha}\right)}$。）

由此驗證了前面由傅立葉對偶推出的結論：
- $t_0$ 與 $f_0$ **只影響 AF 的相位（phase）**，不影響振幅；
- 無論 $t_0$ 與 $f_0$ 為何，$\left|A_x\left(\tau, \eta\right)\right|$ 的最大值永遠落在**原點 $\left(\tau, \eta\right) = \left(0, 0\right)$**（`TFW6.pdf` p. 179）；
- [▶ 12:23](https://youtu.be/QdlyKbl4rv4?t=743) 這也再次說明**為何 AF 不是時頻分布**：單看 $\left|A_x\left(\tau, \eta\right)\right|$ 永遠只會在原點看到一團能量，根本無法讀出訊號實際出現在哪個時間 $t_0$ 或哪個頻率 $f_0$。

---

## 4. 雙成分高斯訊號的 AF：Auto-Term 靠原點、Cross-Term 遠離原點

[▶ 12:54](https://youtu.be/QdlyKbl4rv4?t=774)

對應講義 `TFW6.pdf` pp. 180–183（課堂報舊版 pp. 158–159）與筆跡檔 `TFW_Write3.pdf` pp. 180–182。

現在將訊號推廣為**兩個高斯成分的相加**：

$$
x\left(t\right) = \underbrace{\exp\!\left[-\alpha_1 \pi \left(t - t_1\right)^2 + j 2\pi f_1 t\right]}_{x_1\left(t\right)} + \underbrace{\exp\!\left[-\alpha_2 \pi \left(t - t_2\right)^2 + j 2\pi f_2 t\right]}_{x_2\left(t\right)}
$$

其中 $x_1\left(t\right)$ 的時頻中心在 $\left(t_1, f_1\right)$，$x_2\left(t\right)$ 的時頻中心在 $\left(t_2, f_2\right)$。

### 4.1 雙成分訊號在 WDF 中的表現（回顧）

[▶ 13:24](https://youtu.be/QdlyKbl4rv4?t=804) 若直接對 $x\left(t\right) = x_1\left(t\right) + x_2\left(t\right)$ 計算 WDF：

- **Auto-terms**：分別出現在兩個成分各自的中心 $\left(t_1, f_1\right)$ 與 $\left(t_2, f_2\right)$；
- **Cross-terms**：必定出現在兩個 auto-term 的**正中間位置**，也就是平均時間與平均頻率處：
  $$
  \left(t_\mu, f_\mu\right) = \left(\frac{t_1 + t_2}{2},\ \frac{f_1 + f_2}{2}\right)
  $$

### 4.2 AF 展開：兩項 Auto-Term 與兩項 Cross-Term

[▶ 14:28](https://youtu.be/QdlyKbl4rv4?t=868) 將 $x\left(t\right) = x_1\left(t\right) + x_2\left(t\right)$ 代入 AF 定義，自相關乘積 $x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)$ 會展開成四項（`TFW6.pdf` p. 180）：

$$
\begin{aligned}
A_x\left(\tau, \eta\right) &= \underbrace{\int_{-\infty}^{\infty} x_1\!\left(t + \frac{\tau}{2}\right) x_1^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt}_{A_{x_1}\left(\tau, \eta\right)\text{（auto-term）}} + \underbrace{\int_{-\infty}^{\infty} x_2\!\left(t + \frac{\tau}{2}\right) x_2^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt}_{A_{x_2}\left(\tau, \eta\right)\text{（auto-term）}} \\
&\quad + \underbrace{\int_{-\infty}^{\infty} x_1\!\left(t + \frac{\tau}{2}\right) x_2^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt}_{A_{x_1 x_2}\left(\tau, \eta\right)\text{（cross-term）}} + \underbrace{\int_{-\infty}^{\infty} x_2\!\left(t + \frac{\tau}{2}\right) x_1^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt}_{A_{x_2 x_1}\left(\tau, \eta\right)\text{（cross-term）}}
\end{aligned}
$$

簡記為：

$$
A_x\left(\tau, \eta\right) = A_{x_1}\left(\tau, \eta\right) + A_{x_2}\left(\tau, \eta\right) + A_{x_1 x_2}\left(\tau, \eta\right) + A_{x_2 x_1}\left(\tau, \eta\right)
$$

> ⚠️ 逐字稿缺字：[▶ 16:02](https://youtu.be/QdlyKbl4rv4?t=962) 原字幕在說明後兩項時誤記「那後面這兩個就是 AUTO-TEN」，依前一句（[▶ 15:31](https://youtu.be/QdlyKbl4rv4?t=931)）與講義 `TFW6.pdf` p. 180 應為 **cross-term**（$A_{x_1 x_2}$ 與 $A_{x_2 x_1}$）。

其中前兩項 **auto-term** 直接套用第 3 節單成分公式：

$$
A_{x_1}\left(\tau, \eta\right) = \sqrt{\frac{1}{2\alpha_1}} \exp\!\left[-\pi\!\left(\frac{\alpha_1 \tau^2}{2} + \frac{\eta^2}{2\alpha_1}\right)\right] \exp\!\left[j 2\pi\left(f_1 \tau - t_1 \eta\right)\right]
$$

$$
A_{x_2}\left(\tau, \eta\right) = \sqrt{\frac{1}{2\alpha_2}} \exp\!\left[-\pi\!\left(\frac{\alpha_2 \tau^2}{2} + \frac{\eta^2}{2\alpha_2}\right)\right] \exp\!\left[j 2\pi\left(f_2 \tau - t_2 \eta\right)\right]
$$

兩者的振幅峰值**都重疊在原點 $\left(\tau, \eta\right) = \left(0, 0\right)$**！

### 4.3 Cross-Term 的位置分析與餘弦訊號實例

[▶ 16:02](https://youtu.be/QdlyKbl4rv4?t=962) 接著看後兩項 cross-term（`TFW6.pdf` p. 181，課堂報舊版 p. 159）。先定義兩成分的**平均值**與**差值**：

$$
t_\mu = \frac{t_1 + t_2}{2}, \qquad f_\mu = \frac{f_1 + f_2}{2}, \qquad \alpha_\mu = \frac{\alpha_1 + \alpha_2}{2}
$$

$$
t_d = t_1 - t_2, \qquad f_d = f_1 - f_2, \qquad \alpha_d = \alpha_1 - \alpha_2
$$

#### 第一個 Cross-Term $A_{x_1 x_2}\left(\tau, \eta\right)$（以 $\alpha_1 = \alpha_2 = \alpha_\mu$ 為例）

直接計算 $A_{x_1 x_2}\left(\tau, \eta\right)$ 的積分（令 $u = t - t_\mu$，注意到 $t + \frac{\tau}{2} - t_1 = u + \frac{\tau - t_d}{2}$ 與 $t - \frac{\tau}{2} - t_2 = u - \frac{\tau - t_d}{2}$，展開步驟與第 3.3 節完全同型），可得：

$$
A_{x_1 x_2}\left(\tau, \eta\right) = \sqrt{\frac{1}{2\alpha_\mu}} \exp\!\left[-\pi\!\left(\alpha_\mu \frac{\left(\tau - t_d\right)^2}{2} + \frac{\left(\eta - f_d\right)^2}{2\alpha_\mu}\right)\right] \times \exp\!\left[j 2\pi\left(f_\mu \tau - t_\mu \eta + f_d t_\mu\right)\right]
$$

[▶ 16:32](https://youtu.be/QdlyKbl4rv4?t=992) 雖然式子看起來複雜，但只要取絕對值 $\left|A_{x_1 x_2}\left(\tau, \eta\right)\right|$，就能一眼看出它的峰值位置：

$$
\left|A_{x_1 x_2}\left(\tau, \eta\right)\right| = \sqrt{\frac{1}{2\alpha_\mu}} \exp\!\left[-\pi\!\left(\alpha_\mu \frac{\left(\tau - t_d\right)^2}{2} + \frac{\left(\eta - f_d\right)^2}{2\alpha_\mu}\right)\right]
$$

由於指數前方有一個**負號**，括號內的非負平方和越接近 $0$、振幅就越大；只要 $\tau \neq t_d$ 或 $\eta \neq f_d$，指數便為負值而快速衰減。因此：

- $A_{x_1 x_2}\left(\tau, \eta\right)$ 的最大值精準出現在 **$\left(\tau, \eta\right) = \left(t_d, f_d\right) = \left(t_1 - t_2,\ f_1 - f_2\right)$**。

#### 實例驗證：$\cos\!\left(2\pi t\right)$（`TFW5.pdf` p. 147，`TFW_Write3.pdf` p. 182）

[▶ 18:35](https://youtu.be/QdlyKbl4rv4?t=1115) 以先前第五章的經典雙成分範例為例：

$$
x\left(t\right) = \cos\!\left(2\pi t\right) = \frac{1}{2}\left(e^{j 2\pi t} + e^{-j 2\pi t}\right)
$$

這兩個複指數成分沒有時間中心差異（$t_d = 0$），頻率分別為 $f_1 = +1$ 與 $f_2 = -1$，故頻率差為：

$$
f_d = f_1 - f_2 = 1 - \left(-1\right) = 2
$$

因此在 AF 平面上，第一個 cross-term 就落在 $\left(t_d, f_d\right) = \left(0, 2\right)$ 處（另一個則落在對稱點 $\left(0, -2\right)$）。

> ⚠️ 逐字稿缺字：[▶ 18:35](https://youtu.be/QdlyKbl4rv4?t=1115) 字幕記作「128 頁」，但依筆跡檔 `TFW_Write3.pdf` p. 182 手寫標註 `for page 147: (t_d, f_d) = (0, 2)`（以及 [▶ 24:51](https://youtu.be/QdlyKbl4rv4?t=1491) 老師口述舊版 p. 127），此例對應現行講義 `TFW5.pdf` p. 147。

#### 第二個 Cross-Term $A_{x_2 x_1}\left(\tau, \eta\right)$ 的對稱關係

[▶ 19:35](https://youtu.be/QdlyKbl4rv4?t=1175) 另一項 cross-term $A_{x_2 x_1}\left(\tau, \eta\right)$ 與 $A_{x_1 x_2}\left(\tau, \eta\right)$ 滿足嚴格的共軛反對稱關係（對任意訊號 $x_1, x_2$ 皆成立）：

$$
A_{x_2 x_1}\left(\tau, \eta\right) = \int_{-\infty}^{\infty} x_2\!\left(t + \frac{\tau}{2}\right) x_1^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi t \eta}\, dt = \left[\int_{-\infty}^{\infty} x_1\!\left(t - \frac{\tau}{2}\right) x_2^*\!\left(t + \frac{\tau}{2}\right) e^{j 2\pi t \eta}\, dt\right]^* = A_{x_1 x_2}^*\left(-\tau, -\eta\right)
$$

因此 $\left|A_{x_2 x_1}\left(\tau, \eta\right)\right| = \left|A_{x_1 x_2}\left(-\tau, -\eta\right)\right|$，其最大值剛好落在原點的對稱另一側：

- $A_{x_2 x_1}\left(\tau, \eta\right)$ 的最大值出現在 **$\left(\tau, \eta\right) = \left(-t_d, -f_d\right)$**。

> 【講義補充】`TFW6.pdf` p. 181 亦列出 $\alpha_1 \neq \alpha_2$ 時 $A_{x_1 x_2}\left(\tau, \eta\right)$ 的一般化封閉式（結論同為 cross-term 偏離原點，且仍滿足 $A_{x_2 x_1}\left(\tau, \eta\right) = A_{x_1 x_2}^*\left(-\tau, -\eta\right)$），本集課堂未展開推導。

### 4.4 WDF 與 AF 的幾何對照與核心結論

[▶ 20:37](https://youtu.be/QdlyKbl4rv4?t=1237) 拋開繁複的數學運算，將雙成分訊號的 $\left|\mathrm{WDF}\right|$ 與 $\left|\mathrm{AF}\right|$ 並列對照（`TFW6.pdf` pp. 182–183），可以看到極具啟發性的幾何現象：

| 分布平面 | Auto-Term 位置 | Cross-Term 位置 | 分離難易度 |
|---|---|---|---|
| **$\left|W_x\left(t, f\right)\right|$（時頻平面）** | $\left(t_1, f_1\right)$ 與 $\left(t_2, f_2\right)$（隨訊號變動） | 中點 $\left(t_\mu, f_\mu\right)$（夾在兩者之間） | 難以事先設計固定濾波器分離 |
| **$\left|A_x\left(\tau, \eta\right)\right|$（AF 平面）** | **永遠集中在原點 $\left(0, 0\right)$ 附近**（與 $t_1, f_1, t_2, f_2$ 無關） | **$\left(t_d, f_d\right)$ 與 $\left(-t_d, -f_d\right)$**（由兩成分的時頻差決定，遠離原點） | **極易分離**（原點 vs. 外圍） |

總結為講義 `TFW6.pdf` p. 183 的兩句黃金準則：

> **對於模糊函數（Ambiguity Function）而言：**
> 1. **Auto-term 永遠靠近原點**（The auto term is always near to the origin）；
> 2. **Cross-term 永遠遠離原點**（The cross-term is always far from the origin）。

---

## 5. Cohen's Class 分布：以 AF 低通濾波去除 Cross-Term

[▶ 21:09](https://youtu.be/QdlyKbl4rv4?t=1269)

對應講義 `TFW6.pdf` pp. 184–185 與筆跡檔 `TFW_Write3.pdf` pp. 182, 184。

### 5.1 課堂推想：在 AF 平面加上低通遮罩

【課堂討論】[▶ 21:09](https://youtu.be/QdlyKbl4rv4?t=1269) 老師提問：既然在 AF 平面上 auto-term 永遠在原點附近、cross-term 都在外圍，聰明的同學能不能猜猜看，該用什麼方法把 cross-term 去除掉？

同學回答：「**Low-pass（低通濾波），而且這個 low-pass 的 passband（通帶）在原點附近。**」

老師讚許回答非常精準並記下學號加分：只要在 AF 平面乘上一個**通帶（passband）在原點附近、阻帶（stopband）在遠離原點處**的二維低通遮罩 $\Phi\left(\tau, \eta\right)$（對應 `TFW_Write3.pdf` p. 182 紅框標示的 $\Phi\left(\tau, \eta\right)$），就能把位於原點的 auto-term 保留下來，同時將外圍的 cross-term 一舉濾除！

### 5.2 Cohen's Class 分布的正式定義與計算流程

[▶ 22:16](https://youtu.be/QdlyKbl4rv4?t=1336) 1966 年由 Leon Cohen 提出的 **Cohen's Class 分布（Cohen's class distribution）**，正是把上述想法化為正式數學定義（`TFW6.pdf` pp. 184–185）：

$$
C_x\left(t, f\right) = \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} A_x\left(\tau, \eta\right) \Phi\left(\tau, \eta\right) \exp\!\left(j 2\pi \left(\eta t - \tau f\right)\right)\, d\eta\, d\tau
$$

其中：
- $A_x\left(\tau, \eta\right) = \displaystyle\int_{-\infty}^{\infty} x\!\left(u + \frac{\tau}{2}\right) x^*\!\left(u - \frac{\tau}{2}\right) e^{-j 2\pi u \eta}\, du$ 是訊號的模糊函數（AF）；
- $\Phi\left(\tau, \eta\right)$ 是選定的**二維低通核心／遮罩函數（low-pass mask / kernel）**，滿足：
  $$
  \begin{cases}
  \Phi\left(\tau, \eta\right) \approx 1, & \text{當 }\left|\tau\right|, \left|\eta\right|\text{ 很小（原點附近，passband）} \\
  \Phi\left(\tau, \eta\right) \approx 0, & \text{當 }\left|\tau\right|, \left|\eta\right|\text{ 很大（遠離原點，stopband）}
  \end{cases}
  $$

#### 三步驟計算流程（對照 `TFW5.pdf` p. 143，舊版 p. 123）

[▶ 22:48](https://youtu.be/QdlyKbl4rv4?t=1368) 整個 Cohen's Class 的演算法流程非常直觀：

1. **計算 AF**：由 $C_x\left(t, \tau\right)$ 沿 $t$ 軸做傅立葉轉換 $\mathrm{FT}_{t \to \eta}$，得到 $A_x\left(\tau, \eta\right)$；
2. **乘上低通遮罩**：計算 $A_x\left(\tau, \eta\right) \cdot \Phi\left(\tau, \eta\right)$，濾除外圍的 cross-term、保留原點附近的 auto-term；
3. **轉回時頻平面**：依第 2.2 節的 AF $\to$ WDF 轉換公式，先沿 $\eta$ 軸做反傅立葉轉換 $\mathrm{IFT}_{\eta \to t}$，再沿 $\tau$ 軸做正向傅立葉轉換 $\mathrm{FT}_{\tau \to f}$，即得 $C_x\left(t, f\right)$。

### 5.3 核心精神與特例還原

[▶ 23:51](https://youtu.be/QdlyKbl4rv4?t=1431)

- **WDF 是 Cohen's Class 的特例**：若取 $\Phi\left(\tau, \eta\right) = 1$（全通，不做任何濾波），公式立刻退化為標準的 WDF $W_x\left(t, f\right)$。（註：`TFW6.pdf` p. 184 印刷寫作 $\Phi\left(\eta, \tau\right) = 1 \to \text{WDF}$，為參數次序筆誤，與同頁定義一致應為 $\Phi\left(\tau, \eta\right) = 1$。）
- **為何稱為「聰明地繞路算 WDF」**：傳統 WDF 是一口氣從 $C_x\left(t, \tau\right)$ 沿 $\tau$ 軸做 FT 得出結果，因此 cross-term 全部保留；Cohen's Class 則是刻意先繞道到 AF 平面，趁著「auto-term 靠原點、cross-term 遠離原點」的良機乘上低通遮罩 $\Phi\left(\tau, \eta\right)$，再轉回時頻平面。
- [▶ 24:51](https://youtu.be/QdlyKbl4rv4?t=1491) 對於像 `TFW5.pdf` p. 147（舊版 p. 127）那樣的雙成分訊號，原本直接做 WDF 會出現明顯的 cross-term，改用 Cohen's Class 分布後即可有效避免 cross-term 問題。

> 【講義補充】`TFW6.pdf` p. 184 亦列出消去變數 $\eta$ 後的等價時域捲積形式 $C_x\left(t, f\right) = \iint x\!\left(u + \frac{\tau}{2}\right) x^*\!\left(u - \frac{\tau}{2}\right)\phi\left(t - u, \tau\right) du\, e^{-j 2\pi f \tau} d\tau$（其中 $\phi\left(t, \tau\right) = \int \Phi\left(\tau, \eta\right) e^{j 2\pi \eta t} d\eta$），且筆跡檔 `TFW_Write3.pdf` p. 184 註記「Cohen's class distribution 無法解決 $\exp\!\left(j t^n\right)$（$n \ge 3$）的 cross-term 問題」；p. 185 另列出 L. Cohen 1966 論文與 1995 專書文獻。這些細節本集課堂尚未展開。

（[▶ 25:21](https://youtu.be/QdlyKbl4rv4?t=1521) 老師總結完 Cohen's Class 的基本原理後，宣布下週五從 **VI-A-3**（各種常見的 Cohen's Class 核函數與其他時頻分布）繼續授課，本集結束。）

> ⚠️ 逐字稿缺字：[▶ 25:21](https://youtu.be/QdlyKbl4rv4?t=1521) 原字幕將章節編號「VI-A-3（六-A-三）」聽成「28A秒三」，依講義 `TFW6.pdf` p. 186 應為「VI-A-3（Several Types of Cohen's Class Distribution）」。

---

## 6. 一頁速查表

### 核心定義與轉換關係

| 概念 | 公式 | 關鍵一步／物理意義 |
|---|---|---|
| 訊號自相關函數（`TFW5.pdf` p. 143） | $C_x\left(t, \tau\right) = x\!\left(t + \dfrac{\tau}{2}\right) x^*\!\left(t - \dfrac{\tau}{2}\right)$ | 同時含 $t, \tau$ 兩變數，是 WDF 與 AF 的共同出發點 |
| 模糊函數 AF（`TFW6.pdf` p. 178） | $A_x\left(\tau, \eta\right) = \displaystyle\int_{-\infty}^{\infty} C_x\left(t, \tau\right) e^{-j 2\pi t \eta}\, dt$ | 沿 $t$ 軸做 FT（與 WDF 沿 $\tau$ 軸做 FT 剛好對稱）；兩軸皆非 $\left(t, f\right)$，嚴格而言非時頻分布 |
| AF $\to$ WDF 轉換（`TFW5.pdf` p. 143） | $W_x\left(t, f\right) = \displaystyle\iint A_x\left(\tau, \eta\right) e^{j 2\pi \left(\eta t - \tau f\right)}\, d\eta\, d\tau$ | 先 $\mathrm{IFT}_{\eta \to t}$ 還原 $C_x\left(t, \tau\right)$，再 $\mathrm{FT}_{\tau \to f}$ 得 $W_x\left(t, f\right)$ |
| Cohen's Class 分布（`TFW6.pdf` pp. 184–185） | $C_x\left(t, f\right) = \displaystyle\iint A_x\left(\tau, \eta\right)\Phi\left(\tau, \eta\right) e^{j 2\pi \left(\eta t - \tau f\right)}\, d\eta\, d\tau$ | 在 AF 平面乘上低通遮罩 $\Phi\left(\tau, \eta\right)$ 濾除 cross-term 後再轉回 $\left(t, f\right)$；$\Phi = 1$ 時退化為 WDF |

### 高斯訊號 AF 推導關鍵結果

| 訊號模型 | AF 關鍵結果 | 峰值位置與幾何意義 |
|---|---|---|
| 單成分：$x\left(t\right) = e^{-\alpha\pi\left(t-t_0\right)^2 + j 2\pi f_0 t}$ | $A_x\left(\tau, \eta\right) = \sqrt{\dfrac{1}{2\alpha}} e^{-\pi\left(\frac{\alpha\tau^2}{2} + \frac{\eta^2}{2\alpha}\right)} e^{j 2\pi\left(f_0\tau - t_0\eta\right)}$ | $t_0, f_0$ 僅進入相位；$\left|A_x\right|$ 永遠以 **$\left(0, 0\right)$** 為中心（位移 $\leftrightarrow$ 調變） |
| 雙成分（$\alpha_1 = \alpha_2 = \alpha_\mu$）：$x = x_1 + x_2$ | $A_x = A_{x_1} + A_{x_2} + A_{x_1 x_2} + A_{x_2 x_1}$，其中 $A_{x_2 x_1}\left(\tau, \eta\right) = A_{x_1 x_2}^*\left(-\tau, -\eta\right)$ | Auto-terms 皆在 **$\left(0, 0\right)$**；Cross-terms 在 **$\pm\left(t_d, f_d\right) = \pm\left(t_1 - t_2, f_1 - f_2\right)$**，遠離原點 |

### 時頻分析四大指標（`TFW6.pdf` p. 177）

1. **高清晰度（higher clarity）** $\longleftrightarrow$（tradeoff）$\longleftrightarrow$ 2. **避免 cross-term（avoid cross-term）**
3. **較少運算時間（less computation time）**；4. **良好數學性質（good mathematical properties）**。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Cohen's Class 核函數 $\Phi\left(\tau, \eta\right)$ 的低通設計 | 第 17 集（`TFW6.pdf` pp. 186–192）：具體核函數（Choi-Williams、Cone-Shape、Page、Born-Jordan 等）、優缺點權衡與快速實作簡化法 |
| 透過遮罩抑制 cross-term 與高階相位限制 | 第 17 集起（`TFW6.pdf` pp. 193–196）：修正型 WDF（Windowed WDF、Pseudo L-Wigner、Polynomial Wigner Distribution） |
| 時頻分析四大指標（清晰度／cross-term／運算量／數學性質） | 貫穿 Ch. VI–VII（`TFW6–7.pdf`）評估 Gabor-Wigner、S Transform 等各類進階時頻分布 |

---

## 附：本集一句話總結

> **模糊函數（AF）把時頻平面上的位移化為純相位調變，使所有成分的 auto-term 一律聚集在原點、而 cross-term 依成分時頻差落於原點外圍；Cohen's Class 分布正是趁此空間分離特性，在 AF 平面乘上低通遮罩 $\Phi\left(\tau, \eta\right)$ 濾除 cross-term 後，再經反／正向傅立葉轉換回到高清晰度的時頻平面。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/18-4 錄影逐字稿（whisper large-v3-turbo，25:51）與講義 `TFW6.pdf`、`TFW_Write3.pdf`、`TFW5.pdf`、`TFW3.pdf` 整理。*
