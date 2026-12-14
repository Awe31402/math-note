---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 4
lecture: 9/27-1（第三週第一節）
date: 9/27
video: https://youtu.be/u8CfXp2xKf8
notes: 講義 `TFW2.pdf`（II. Short-Time Fourier Transform）pp. 64–69（筆跡檔 `TFW_Write1.pdf` pp. 64–69）
---

# 第 4 集 · 9/27-1：STFT 窗函數條件、矩形窗 STFT 性質與測不準原理 [▶ 影片](https://youtu.be/u8CfXp2xKf8)

← 上一集：[03](03-wavelet-overview-and-stft-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[05](05-stft-examples-and-spectrogram.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 4 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（39:31，whisper large-v3-turbo）＋ 講義 `TFW2.pdf` pp. 64–69、`TFW_Write1.pdf` pp. 64–69
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「短時距傅立葉轉換（STFT）」常聽成「修改複裂存貨／休泰福利亞存後／修太伏列存貨／修代複裂準後／胸盤腹裂純縫／Showtime Fulier-Trophone」，「矩形窗（rectangular window）」聽成「冷革下番局／冷天壓環境／任天標window／Letregal / Ratica / Lightninger / Lentina / レティガアウィンドウ」，「高斯窗（Gaussian window）」聽成「高溼溫度／高式window」，「超拉普拉斯函數（hyper-Laplacian function）」聽成「Hyper-Lawashin Function」，「傅立葉轉換」聽成「複裂／負面／副業轉換」，「時頻分析」聽成「實頻／視頻／時評／死靈／實力分析」，「卷積（convolution）」聽成「看錄跡」，「inverse」聽成「Emerse / Immersed / 飲料時 / Emerge」，「modulation」聽成「multuration / marination / マーケルエンシュ / Mandulation」，「Parseval's theorem」聽成「%的定義」，「Dirac delta function」聽成「Late Data / Delete Data / delayed data 盤群／翻譯」，「$\mathrm{sinc}$ function」聽成「Sync / 性格／幸福／星合 番群／班學」，「zero crossing」聽成「Linocaching / 離頭口型 / Lelocal型 / 1.0 cos / DELOCAL型 / e-local型 / Lidl口型」，「local maxima」聽成「lokomessima / LocoMesma」，「time / frequency resolution」聽成「High Resolution / 胎的累積乳群 / 開軸循環 / 軌跡循環 / 數學」，「測不準原理（uncertainty principle）」聽成「uncertainty paincertainty」，「常數」聽成「閘述／產速／闡數／禪述」，「$\tau$」與「$B$」常誤聽為「淘／T」與「幣／皮／P／比」，「學號多少」聽成「需要多少」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集延續上一週的短時距傅立葉轉換（STFT）導論，先複習窗函數（mask / window function）須滿足的三大條件與四種常見窗函數，接著正式引入運算量最少的**矩形窗 STFT（rec-STFT）**正反轉換公式與七大性質。後半堂課重點剖析**位移性質**與**調變性質**在時頻平面上的幾何平移效果（並辨析容易混淆的正負號），最後透過兩個極端特例——脈衝函數 $\delta\left(t\right)$ 與常數函數 $1$——具體展現窗寬 $B$ 對時間與頻率解析度的反向消長，自然引出**測不準原理（uncertainty principle）**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. STFT 窗函數的三大條件與常見選擇](#1-stft-窗函數的三大條件與常見選擇)
- [2. 矩形窗短時距傅立葉轉換（Rec-STFT）](#2-矩形窗短時距傅立葉轉換rec-stft)
  - [2.1 矩形窗與正轉換公式推導](#21-矩形窗與正轉換公式推導)
  - [2.2 反轉換公式與還原條件](#22-反轉換公式與還原條件)
  - [2.3 為何 Rec-STFT 運算量最少？](#23-為何-rec-stft-運算量最少)
- [3. Rec-STFT 七大性質總覽（與傅立葉轉換對照）](#3-rec-stft-七大性質總覽與傅立葉轉換對照)
- [4. 位移性質與調變性質：時頻平面上的平移](#4-位移性質與調變性質時頻平面上的平移)
  - [4.1 位移性質（橫軸平移）與正負號陷阱](#41-位移性質橫軸平移與正負號陷阱)
  - [4.2 調變性質（縱軸平移）](#42-調變性質縱軸平移)
  - [4.3 課堂練習：將時頻分布中心平移至 (3, 4)](#43-課堂練習將時頻分布中心平移至-3-4)
- [5. 特殊輸入一：脈衝函數 x(t) = δ(t)](#5-特殊輸入一脈衝函數-xt--δt)
- [6. 特殊輸入二：常數函數 x(t) = 1 與 sinc 函數分析](#6-特殊輸入二常數函數-xt--1-與-sinc-函數分析)
  - [6.1 Rec-STFT 推導與振幅分布](#61-rec-stft-推導與振幅分布)
  - [6.2 sinc 函數的性質與零交越點](#62-sinc-函數的性質與零交越點)
  - [6.3 條紋狀時頻分布與理想結果比較](#63-條紋狀時頻分布與理想結果比較)
- [7. 窗寬 B 的解析度取捨與測不準原理](#7-窗寬-b-的解析度取捨與測不準原理)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW2.pdf` 少 10 頁（課堂在 [▶ 07:44](https://youtu.be/u8CfXp2xKf8?t=464) 口頭報的 pp. 56–59 對應新版 `TFW2.pdf` pp. 66–69；前兩頁舊版 pp. 54–55 對應新版 pp. 64–65）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| STFT 窗函數三大條件與常見窗函數回顧 | [▶ 00:00](https://youtu.be/u8CfXp2xKf8?t=0) | `TFW2.pdf` p. 64；`TFW_Write1.pdf` p. 64 |
| 矩形窗 STFT（Rec-STFT）正反轉換與運算優勢 | [▶ 02:38](https://youtu.be/u8CfXp2xKf8?t=158) | `TFW2.pdf` p. 65；`TFW_Write1.pdf` p. 65 |
| Rec-STFT 七大性質總覽（與 FT 對照） | [▶ 07:44](https://youtu.be/u8CfXp2xKf8?t=464) | `TFW2.pdf` pp. 66–69（舊版 pp. 56–59） |
| 位移性質、調變性質與時頻平移練習 | [▶ 09:54](https://youtu.be/u8CfXp2xKf8?t=594) | `TFW2.pdf` p. 67；`TFW_Write1.pdf` p. 67 |
| 特殊輸入一：脈衝函數 $x\left(t\right) = \delta\left(t\right)$ | [▶ 20:25](https://youtu.be/u8CfXp2xKf8?t=1225) | `TFW2.pdf` p. 68；`TFW_Write1.pdf` p. 68 |
| 特殊輸入二：常數函數 $x\left(t\right) = 1$ 與 $\mathrm{sinc}$ 函數 | [▶ 26:25](https://youtu.be/u8CfXp2xKf8?t=1585) | `TFW2.pdf` p. 68；`TFW_Write1.pdf` p. 68 |
| 窗寬 $B$ 對時間／頻率解析度的取捨與測不準原理 | [▶ 35:50](https://youtu.be/u8CfXp2xKf8?t=2150) | `TFW2.pdf` p. 68；`TFW_Write1.pdf` p. 68 |

---

## 1. STFT 窗函數的三大條件與常見選擇

[▶ 00:00](https://youtu.be/u8CfXp2xKf8?t=0)

承接上一集（9/20-3）對**短時距傅立葉轉換（Short-Time Fourier Transform, STFT）**的定義（`TFW2.pdf` pp. 62–64）：

$$
X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

其中的**窗函數／遮罩函數（window / mask function）** $w\left(t\right)$ 基本上只要滿足以下三個條件，就可以先與訊號相乘再做傅立葉轉換（`TFW2.pdf` p. 64）：

1. **偶對稱（even symmetry）**：$w\left(t\right) = w\left(-t\right)$（通常要求滿足）。
2. **最大值在中心、向外遞減**：$\max\left(w\left(t\right)\right) = w\left(0\right)$，且若 $\left|t_2\right| > \left|t_1\right|$ 則 $w\left(t_1\right) \ge w\left(t_2\right)$。
3. **遠離原點趨近於零**：當 $\left|t\right|$ 很大時，$w\left(t\right) \approx 0$。

### 常見的四種窗函數檢驗

[▶ 00:25](https://youtu.be/u8CfXp2xKf8?t=25)

1. **矩形函數（rectangular function）**：以 $t = 0$ 為中心左右對稱（偶函數），最大值位於中間，$\left|t\right|$ 超過窗寬範圍後直接降為 $0$。
2. **高斯窗（Gaussian window）**（[▶ 00:45](https://youtu.be/u8CfXp2xKf8?t=45)）：
   - 呼應上週討論：依據機率論的**中央極限定理（Central Limit Theorem）**，矩形窗自己跟自己做卷積（convolution）無限多次後，就會收斂為高斯窗。
   - 形態與機率論中常態分布（normal distribution）的機率密度函數相同（例如 $w\left(t\right) = \exp\!\left(-\pi \sigma t^2\right)$ 或 $e^{-a t^2}$）：偶對稱、最大值在 $t = 0$，且隨 $\left|t\right|$ 增大而單調遞減趨近於 $0$。
3. **三角函數（triangular function）**（[▶ 01:30](https://youtu.be/u8CfXp2xKf8?t=90)，`TFW2.pdf` p. 64）：
   $$
   w\left(t\right) = \Lambda\left(t\right), \qquad \max\left[\Lambda\left(t\right)\right] = 1,\quad \text{支撐區間 } t \in \left[-1, 1\right]
   $$
   同樣為偶對稱、中心值最大、向兩側線性遞減為 $0$。
4. **超拉普拉斯函數（hyper-Laplacian function）**（[▶ 01:45](https://youtu.be/u8CfXp2xKf8?t=105)，`TFW2.pdf` p. 64、`TFW_Write1.pdf` p. 64）：
   $$
   w\left(t\right) = \exp\!\left(-a \left|t\right|^b\right), \qquad a > 0,\; b > 0
   $$
   這是高斯函數的一般化形式——當 $b = 2$ 時即退化回高斯函數（`TFW_Write1.pdf` p. 64 紅字註記）。由於指數中帶有絕對值 $\left|t\right|$，因此必然偶對稱、中心 $t = 0$ 最大、往兩旁遞減趨近於 $0$。

[▶ 02:15](https://youtu.be/u8CfXp2xKf8?t=135) 面對這麼多種窗函數，實務上該如何選擇？**端看應用需求**。如果首要目標是**運算量最少**，就應採用**矩形窗（rectangular window）**。

---

## 2. 矩形窗短時距傅立葉轉換（Rec-STFT）

[▶ 02:38](https://youtu.be/u8CfXp2xKf8?t=158)

對應講義 `TFW2.pdf` p. 65 與筆跡檔 `TFW_Write1.pdf` p. 65。

### 2.1 矩形窗與正轉換公式推導

[▶ 03:22](https://youtu.be/u8CfXp2xKf8?t=202) 定義以原點 $t = 0$ 為中心、半寬為 $B$（總寬度為 $2B$）的對稱矩形窗（亦常記為 $\Pi\!\left(\dfrac{t}{2B}\right)$）：

$$
w\left(t\right) = \mathrm{rect}\!\left(\frac{t}{2B}\right) = \begin{cases}
1, & -B \le t \le B, \\
0, & \text{otherwise}.
\end{cases}
$$

> ⚠️ 逐字稿缺字：[▶ 03:22](https://youtu.be/u8CfXp2xKf8?t=202) 原字幕「從負 B 到正 B 之間它的值為 E，這裡應該寫成零，那其他的地方只就寫成零」，實際為「從 $-B$ 到 $+B$ 之間它的值為 $1$，其他地方值為 $0$」（老師在板書時修正了圖上標記）。

[▶ 03:58](https://youtu.be/u8CfXp2xKf8?t=238) 將此矩形窗代入一般 STFT 定義 $X\left(t, f\right) = \int_{-\infty}^{\infty} w\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau$。先以積分變數 $\tau$ 的角度檢視遮罩項 $w\left(t - \tau\right)$（`TFW_Write1.pdf` p. 65）：

$$
w\left(t - \tau\right) = \mathrm{rect}\!\left(\frac{t - \tau}{2B}\right) = \mathrm{rect}\!\left(\frac{\tau - t}{2B}\right)
$$

（第二步利用 $\mathrm{rect}$ 為偶函數）。此函數的非零區間滿足：

$$
\left|\tau - t\right| \le B \iff t - B \le \tau \le t + B
$$

也就是說，在 $\tau$ 軸上，$w\left(t - \tau\right)$ 是一個**以 $\tau = t$ 為中心、寬度 $2B$（從 $t - B$ 到 $t + B$）高度為 $1$、區間外皆為 $0$** 的矩形。

因此積分上下限直接縮限為 $\left[t - B, t + B\right]$，得到**矩形窗短時距傅立葉轉換（rectangular mask STFT, rec-STFT）**：

$$
X\left(t, f\right) = \int_{t - B}^{t + B} x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

**直覺意義**（[▶ 05:09](https://youtu.be/u8CfXp2xKf8?t=309)）：直接把原始訊號 $x\left(\tau\right)$ 截取 $\left[t - B, t + B\right]$ 這一小段，對它做一般的傅立葉轉換。

### 2.2 反轉換公式與還原條件

[▶ 05:25](https://youtu.be/u8CfXp2xKf8?t=325) 回顧一般 STFT 的反轉換（`TFW2.pdf` p. 63）：正如反傅立葉轉換只需把核函數的指數負號改為正號，一般 STFT 的反轉換就是先對任意固定時間切片 $X\left(t_1, f\right)$ 做反傅立葉轉換，再乘上窗函數的倒數 $w^{-1}\left(t_1 - t\right)$：

$$
x\left(t\right) = w^{-1}\left(t_1 - t\right) \int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t}\, df, \qquad \text{where } w\left(t_1 - t\right) \ne 0.
$$

[▶ 06:11](https://youtu.be/u8CfXp2xKf8?t=371) 套用到矩形窗時必須特別留意分母為零的問題：
- 若 $\left|t_1 - t\right| > B$，則 $w\left(t_1 - t\right) = 0$，取倒數會發散為無窮大，無法還原。
- 因此必須要求 $w\left(t_1 - t\right) \ne 0$，亦即（`TFW_Write1.pdf` p. 65）：
  $$
  \left|t_1 - t\right| < B \iff -B < t_1 - t < B \iff t - B < t_1 < t + B.
  $$
- 在此範圍內 $w\left(t_1 - t\right) = 1$，其倒數也等於 $1$，於是得到 **Inverse Rec-STFT**：

$$
x\left(t\right) = \int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t}\, df, \qquad \text{where } t - B < t_1 < t + B.
$$

### 2.3 為何 Rec-STFT 運算量最少？

[▶ 07:05](https://youtu.be/u8CfXp2xKf8?t=425)

- 使用一般窗函數（如高斯窗、三角窗）做 STFT 時，每次移動窗心 $t$，都必須將訊號逐點乘上窗函數權重 $w\left(t - \tau\right)$，帶來額外的乘法運算。
- 但矩形窗的值非 $1$ 即 $0$：乘上 $0$ 的部分直接丟棄不必算，乘上 $1$ 就是訊號本身完全不需要做任何乘法。
- 【口頭】因此，若以計算複雜度作為考量，在**所有時頻分析方法之中（小波轉換 wavelet transform 除外）**，Rec-STFT 是結構最簡單、運算量最少的一種形式（`TFW2.pdf` p. 65："The simplest form of the STFT"）。

---

## 3. Rec-STFT 七大性質總覽（與傅立葉轉換對照）

[▶ 07:44](https://youtu.be/u8CfXp2xKf8?t=464)

講義 `TFW2.pdf` pp. 66–69（課堂口頭報舊版 pp. 56–59）共列出 Rec-STFT 的七大性質。老師說明課堂不逐一證明，而是帶大家先從高處鳥瞰：**因為 STFT 與傳統傅立葉轉換（FT）的唯一差別只是多乘了一個窗函數，所以 FT 擁有的數學性質，Rec-STFT 幾乎全都保留了下來**（只在積分範圍或常數因子上做小幅修正），同時又能比 FT 更精準地分析瞬時頻率。

下表完整整理 `TFW2.pdf` pp. 66–69 的七大性質，並標示課堂處理方式：

| 編號 | 性質名稱 | Rec-STFT 公式 | 與 FT 對照／課堂進度 |
|---|---|---|---|
| (1) | 積分／還原性質（Integration / recovery，`TFW2.pdf` p. 66）【講義補充】 | (a) $\displaystyle \int_{-\infty}^{\infty} X\left(t, f\right) e^{j 2\pi f v}\, df = \begin{cases} x\left(v\right), & v - B < t < v + B, \\ 0, & \text{otherwise}. \end{cases}$ <br> (b) 令 $v = 0$：$\displaystyle \int_{-\infty}^{\infty} X\left(t, f\right) df = \begin{cases} x\left(0\right), & -B < t < B, \\ 0, & \text{otherwise}. \end{cases}$ | (a) 即為前述反轉換；(b) 為 $v = 0$ 特例（課堂未展開推導） |
| (2) | 位移性質（Shifting，`TFW2.pdf` p. 67） | $\displaystyle \int_{t-B}^{t+B} x\left(\tau - \tau_0\right) e^{-j 2\pi f \tau}\, d\tau = X\left(t - \tau_0, f\right) e^{-j 2\pi f \tau_0}$ | **本集第 4.1 節細講**（橫軸平移） |
| (3) | 調變性質（Modulation，`TFW2.pdf` p. 67） | $\displaystyle \int_{t-B}^{t+B} \left[x\left(\tau\right) e^{j 2\pi f_0 \tau}\right] e^{-j 2\pi f \tau}\, d\tau = X\left(t, f - f_0\right)$ | **本集第 4.2 節細講**（縱軸平移） |
| (4) | 特殊輸入（Special inputs，`TFW2.pdf` p. 68） | $x\left(t\right) = \delta\left(t\right) \implies X\left(t, f\right) = 1$（$\left|t\right| < B$），其餘為 $0$；<br> $x\left(t\right) = 1 \implies X\left(t, f\right) = 2B\,\mathrm{sinc}\left(2Bf\right) e^{-j 2\pi f t}$ | **本集第 5、6 節細講**（引出解析度取捨與測不準原理） |
| (5) | 線性性質（Linearity，`TFW2.pdf` p. 69） | 若 $h\left(t\right) = \alpha x\left(t\right) + \beta y\left(t\right)$，則 $H\left(t, f\right) = \alpha X\left(t, f\right) + \beta Y\left(t, f\right)$ | 與 FT 完全相同（課堂點名帶過） |
| (6) | 能量和性質（Energy sum / Parseval's theorem，`TFW2.pdf` p. 69） | 固定 $t$：$\displaystyle \int_{-\infty}^{\infty} \left|X\left(t, f\right)\right|^2 df = \int_{t-B}^{t+B} \left|x\left(\tau\right)\right|^2 d\tau$ <br> 二重積分：$\displaystyle \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} \left|X\left(t, f\right)\right|^2 df\, dt = 2B \int_{-\infty}^{\infty} \left|x\left(\tau\right)\right|^2 d\tau$ | 對照 FT：$\int_{-\infty}^{\infty}\left|x\left(t\right)\right|^2 dt = \int_{-\infty}^{\infty}\left|X\left(f\right)\right|^2 df$（課堂點名帶過） |
| (7) | 廣義 Parseval 定理（Generalized Parseval's theorem，`TFW2.pdf` p. 69） | 固定 $t$：$\displaystyle \int_{-\infty}^{\infty} X\left(t, f\right) Y^*\left(t, f\right) df = \int_{t-B}^{t+B} x\left(\tau\right) y^*\left(\tau\right) d\tau$ <br> 二重積分：$\displaystyle \int_{-\infty}^{\infty} \int_{-\infty}^{\infty} X\left(t, f\right) Y^*\left(t, f\right) df\, dt = 2B \int_{-\infty}^{\infty} x\left(\tau\right) y^*\left(\tau\right) d\tau$ | 能量和性質的內積推廣版（課堂點名帶過） |

> 註（幫助自學理解性質 (6) 的係數 $2B$）：對固定 $t$，將 Rec-STFT 視為「截斷訊號 $x\left(\tau\right)\mathrm{rect}\!\left(\dfrac{\tau - t}{2B}\right)$ 的傅立葉轉換」，直接套用傳統 Parseval 定理即得第一式 $\int_{-\infty}^{\infty}\left|X\left(t, f\right)\right|^2 df = \int_{t-B}^{t+B}\left|x\left(\tau\right)\right|^2 d\tau$；再對 $t$ 從 $-\infty$ 積到 $+\infty$ 並交換積分順序，每個 $\tau$ 都被窗長 $2B$ 的 $t \in \left(\tau - B, \tau + B\right)$ 涵蓋，因此總能量放大為 $2B$ 倍。

> 【講義補充】`TFW2.pdf` p. 70 另列思考題，驗證一般窗函數 $w\left(t\right)$ 的 STFT 同樣滿足位移與調變性質，本集課堂未展開。

---

## 4. 位移性質與調變性質：時頻平面上的平移

[▶ 09:54](https://youtu.be/u8CfXp2xKf8?t=594)

對應講義 `TFW2.pdf` p. 67 與筆跡檔 `TFW_Write1.pdf` p. 67。

在傳統傅立葉轉換中，「時域位移」對應「頻域調變（乘相位）」，而「時域調變」對應「頻域位移」。但在**時頻分析**裡，由於時間與頻率同時構成二維平面的兩個座標軸，這兩個性質呈現出更統一的幾何面貌：

> 不論在時域對訊號做**位移（shifting）**還是做**調變（modulation）**，在二維時頻圖 $\left|X\left(t, f\right)\right|$ 上**一律都是幾何平移**——差別只在於沿著**橫軸（$t$ 軸）**移動，或是沿著**縱軸（$f$ 軸）**移動。

### 4.1 位移性質（橫軸平移）與正負號陷阱

[▶ 10:58](https://youtu.be/u8CfXp2xKf8?t=658)

設訊號 $x\left(t\right)$ 的 Rec-STFT 為 $X\left(t, f\right)$。考慮將輸入訊號做時間位移後的新訊號 $y\left(\tau\right) = x\left(\tau - \tau_0\right)$（新版講義 `TFW2.pdf` p. 67 的記法），代入 Rec-STFT 並令變數變換 $u = \tau - \tau_0$（故 $\tau = u + \tau_0$、$d\tau = du$，積分上下限由 $t \pm B$ 變為 $\left(t - \tau_0\right) \pm B$）：

$$
\begin{aligned}
Y\left(t, f\right) &= \int_{t - B}^{t + B} x\left(\tau - \tau_0\right) e^{-j 2\pi f \tau}\, d\tau \\
&= \int_{\left(t - \tau_0\right) - B}^{\left(t - \tau_0\right) + B} x\left(u\right) e^{-j 2\pi f \left(u + \tau_0\right)}\, du \\
&= e^{-j 2\pi f \tau_0} \int_{\left(t - \tau_0\right) - B}^{\left(t - \tau_0\right) + B} x\left(u\right) e^{-j 2\pi f u}\, du \\
&= X\left(t - \tau_0, f\right) e^{-j 2\pi f \tau_0}.
\end{aligned}
$$

時頻圖繪製的是振幅大小，由於純相位因子的絕對值 $\left|e^{-j 2\pi f \tau_0}\right| = 1$（`TFW_Write1.pdf` p. 67 紅字）：

$$
\left|Y\left(t, f\right)\right| = \left|X\left(t - \tau_0, f\right) e^{-j 2\pi f \tau_0}\right| = \left|X\left(t - \tau_0, f\right)\right|.
$$

#### 錄影版本與講義記法差異＆正負號直覺

[▶ 12:36](https://youtu.be/u8CfXp2xKf8?t=756)

> ⚠️ 待確認：[▶ 10:58](https://youtu.be/u8CfXp2xKf8?t=658) `10:58–12:36` 老師在黑板板書且未說話，whisper 產生靜音幻覺（「法定人數不足／感谢观看／中文字幕提供」），無法直接聽取該段板書原式；依緊接著 `12:36–14:46` 的口頭講解反推，當時舊版投影片／黑板使用的是加號形式 $x\left(\tau + \tau_0\right)$，與現行新版講義 `TFW2.pdf` p. 67 的減號形式 $x\left(\tau - \tau_0\right)$ 符號相反。

兩種記法完全等價，僅差 $\tau_0 \leftrightarrow -\tau_0$：

- **新版講義記法（`TFW2.pdf` p. 67）**：輸入 $x\left(\tau - \tau_0\right) \implies X\left(t - \tau_0, f\right) e^{-j 2\pi f \tau_0}$（當 $\tau_0 > 0$ 時，沿**正 $t$ 軸**右移 $+\tau_0$）。
- **錄影課堂舊版記法（[▶ 12:36](https://youtu.be/u8CfXp2xKf8?t=756)）**：輸入 $x\left(\tau + \tau_0\right) \implies X\left(t + \tau_0, f\right) e^{+j 2\pi f \tau_0}$（當 $\tau_0 > 0$ 時，沿**負 $t$ 軸**左移 $-\tau_0$）。

【口頭】[▶ 13:10](https://youtu.be/u8CfXp2xKf8?t=790) 老師特別提醒同學日後閱讀數學論文時不要被正負號誤導，最可靠的判斷法是**找「相當於原本 $t = 0$ 的位置」**：
- 對 $x\left(t + \tau_0\right)$ 而言，必須代入 $t = -\tau_0$ 才會得到原本 $x\left(0\right)$ 的值，因此整個時頻圖會往**負 $t$ 方向**移動至 $t = -\tau_0$。
- 反之，若要讓時頻圖沿**正 $t$ 軸方向**移動 $+\tau_0$（$\tau_0 > 0$），則括號裡必須寫成減號 $x\left(t - \tau_0\right)$（因為 $t = +\tau_0$ 代入後才等於原本的 $0$）。

### 4.2 調變性質（縱軸平移）

[▶ 14:55](https://youtu.be/u8CfXp2xKf8?t=895)

對輸入訊號乘上複指數調變項，令 $y\left(\tau\right) = x\left(\tau\right) e^{j 2\pi f_0 \tau}$，代入 Rec-STFT 公式：

$$
\begin{aligned}
Y\left(t, f\right) &= \int_{t - B}^{t + B} \left[x\left(\tau\right) e^{j 2\pi f_0 \tau}\right] e^{-j 2\pi f \tau}\, d\tau \\
&= \int_{t - B}^{t + B} x\left(\tau\right) e^{-j 2\pi \left(f - f_0\right) \tau}\, d\tau \\
&= X\left(t, f - f_0\right).
\end{aligned}
$$

[▶ 15:17](https://youtu.be/u8CfXp2xKf8?t=917) 同樣要注意正負號直覺：
- 結果寫成 $X\left(t, f - f_0\right)$ 中的「$-f_0$」，**不是**往負頻率方向移動，而是往**正的縱軸（$f$ 軸）方向向上平移 $+f_0$**！
- 理由完全相同：將 $f = f_0$ 代入 $f - f_0$ 才會得到原本 $f = 0$ 的位置；從物理來看，乘上頻率為 $f_0$ 的載波 $e^{j 2\pi f_0 \tau}$，等於把訊號中每一個頻率成分都加上 $f_0$。
- 此外，與位移性質相比，調變性質不會額外產生相位因子，直接等於 $X\left(t, f - f_0\right)$。

### 4.3 課堂練習：將時頻分布中心平移至 (3, 4)

[▶ 17:08](https://youtu.be/u8CfXp2xKf8?t=1028)

【課堂討論】**題目**：假設訊號 $x\left(t\right)$ 原本的時頻分布中心位於原點 $\left(t, f\right) = \left(0, 0\right)$。現在希望把它平移到中心座標 $\left(t, f\right) = \left(3, 4\right)$（即 $t = 3$、$f = 4$），應該對 $x\left(t\right)$ 做什麼操作？

> ⚠️ 待確認：[▶ 18:09](https://youtu.be/u8CfXp2xKf8?t=1089) 第一位舉手同學離麥克風較遠，原答案未收音。依老師回饋「很接近……要注意這裡加的話其實是往負的方向移動，所以這邊應該是 $x\left(t - 3\right)$」可推知同學應是把時間位移的正負號寫反（如 $x\left(t + 3\right)$），但原句無法確認；隨後第二位同學答出正確答案，老師給兩位同學皆記下學號加分。

**完整解法**（[▶ 18:20](https://youtu.be/u8CfXp2xKf8?t=1100)）：

1. **橫軸平移 $+3$（時間向右移 $3$ 單位）**：將 $t$ 替換為 $t - 3$，得到 $x\left(t - 3\right)$（此時 $t = 3$ 相當於原本的 $t = 0$）。
2. **縱軸平移 $+4$（頻率向上移 $4$ 單位）**：將 $f_0 = 4$ 代入調變項 $e^{j 2\pi f_0 t}$，乘上 $e^{j 2\pi \cdot 4 \cdot t} = e^{j 8\pi t}$，使訊號所有頻率加上 $4$。
3. **合併結果**：
   $$
   y\left(t\right) = x\left(t - 3\right) e^{j 8\pi t}
   $$
   代入 Rec-STFT 驗證（結合性質 (2) 與 (3)）：
   $$
   Y\left(t, f\right) = \int_{t - B}^{t + B} x\left(\tau - 3\right) e^{-j 2\pi \left(f - 4\right) \tau}\, d\tau = X\left(t - 3, f - 4\right) e^{-j 2\pi \left(f - 4\right) \cdot 3}
   $$
   取絕對值後 $\left|Y\left(t, f\right)\right| = \left|X\left(t - 3, f - 4\right)\right|$，中心點確實精準移至 $\left(3, 4\right)$。

> 【講義補充】筆跡檔 `TFW_Write1.pdf` p. 67 採用了座標對調的類似例題：將中心從原點移至 $\left(t, f\right) = \left(4, 3\right)$，對應訊號為 $e^{j 6\pi \tau} x\left(\tau - 4\right)$（$\tau_0 = 4, f_0 = 3$）。

---

## 5. 特殊輸入一：脈衝函數 x(t) = δ(t)

[▶ 20:25](https://youtu.be/u8CfXp2xKf8?t=1225)

對應講義 `TFW2.pdf` p. 68 與筆跡檔 `TFW_Write1.pdf` p. 68。接下來透過兩個極端輸入訊號，檢驗 Rec-STFT 的真實表現與窗寬 $B$ 的角色。

### 數學推導

考慮工程數學學過的**狄拉克脈衝函數（Dirac delta function）** $x\left(t\right) = \delta\left(t\right)$（在 $t = 0$ 處為無窮大、其餘處皆為 $0$，積分為 $1$）。代入 Rec-STFT 公式（`TFW_Write1.pdf` p. 68 紅字）：

$$
X\left(t, f\right) = \int_{t - B}^{t + B} \delta\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

結果完全取決於脈衝所在位置 $\tau = 0$ 是否落在積分區間 $\left(t - B, t + B\right)$ 內：

$$
t - B < 0 < t + B \iff -B < t < B
$$

- **當 $-B < t < B$ 時**：積分區間涵蓋 $\tau = 0$，由 $\delta$ 函數的篩選性質（sifting property）：
  $$
  X\left(t, f\right) = \int_{-\infty}^{\infty} \delta\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau = \left.e^{-j 2\pi f \tau}\right|_{\tau = 0} = 1.
  $$
- **當 $\left|t\right| > B$ 時**：積分區間內 $\delta\left(\tau\right) \equiv 0$，故 $X\left(t, f\right) = 0$。

彙整得：

$$
X\left(t, f\right) = \begin{cases}
1, & -B < t < B, \\
0, & \text{otherwise}.
\end{cases}
$$

### 時頻圖與理想分布的比較

[▶ 22:20](https://youtu.be/u8CfXp2xKf8?t=1340)

- **Rec-STFT 的結果**：在時頻平面上形成一條以 $t = 0$ 為中心、水平寬度為 $2B$（$-B < t < B$）、縱向從 $f = -\infty$ 延伸至 $+\infty$ 的**均勻垂直帶狀區域**（數值恆為 $1$，帶外皆為 $0$）。
  - 某種程度反映了 $\delta\left(t\right)$ 的物理本質：時域集中在 $t = 0$ 附近；頻域上已知 $\mathcal{F}\left\{\delta\left(t\right)\right\} = 1$，代表從 $-\infty$ 到 $+\infty$ 所有頻率都有等量能量。
- **最理想的時頻分布**（[▶ 24:25](https://youtu.be/u8CfXp2xKf8?t=1465)）：因為 $\delta\left(t\right)$ 僅在 **$t = 0$ 這一個瞬間**存在、其他任何 $t \ne 0$ 能量都為 $0$，所以最理想的時頻分布應該是**完全貼在縱軸 $t = 0$ 上的一條細垂直線**（寬度為 $0$，延伸覆蓋全部 $f$ 軸）。
- **窗寬 $B$ 的影響**（[▶ 25:31](https://youtu.be/u8CfXp2xKf8?t=1531)）：
  - **$B$ 越小（窗越窄）** $\implies$ 垂直帶 $\left(-B, B\right)$ 越往 $t = 0$ 收縮 $\implies$ **越接近理想結果**；
  - **$B$ 越大（窗越寬）** $\implies$ 能量在時間軸上被擴散抹寬 $\implies$ 離理想結果越遠。

從這個特例看來，似乎「窗寬 $B$ 越小越好」——但下一個特例立刻證明事情沒那麼單純！

---

## 6. 特殊輸入二：常數函數 x(t) = 1 與 sinc 函數分析

[▶ 26:25](https://youtu.be/u8CfXp2xKf8?t=1585)

對應講義 `TFW2.pdf` p. 68 與筆跡檔 `TFW_Write1.pdf` p. 68。

### 6.1 Rec-STFT 推導與振幅分布

考慮在所有時刻皆為常數的訊號 $x\left(t\right) = 1$，代入 Rec-STFT 公式直接積分（當 $f \ne 0$）：

$$
\begin{aligned}
X\left(t, f\right) &= \int_{t - B}^{t + B} 1 \cdot e^{-j 2\pi f \tau}\, d\tau \\
&= \left.\frac{e^{-j 2\pi f \tau}}{-j 2\pi f}\right|_{\tau = t - B}^{\tau = t + B} \\
&= \frac{e^{-j 2\pi f \left(t - B\right)} - e^{-j 2\pi f \left(t + B\right)}}{j 2\pi f} \\
&= e^{-j 2\pi f t} \cdot \frac{e^{j 2\pi B f} - e^{-j 2\pi B f}}{2j} \cdot \frac{1}{\pi f} \\
&= e^{-j 2\pi f t} \cdot \frac{\sin\!\left(2\pi B f\right)}{\pi f} \\
&= 2B \cdot \frac{\sin\!\left(\pi \cdot 2Bf\right)}{\pi \cdot 2Bf}\, e^{-j 2\pi f t} \\
&= 2B\,\mathrm{sinc}\!\left(2Bf\right) e^{-j 2\pi f t}.
\end{aligned}
$$

（當 $f = 0$ 時，直接積分得 $\int_{t-B}^{t+B} 1\, d\tau = 2B$，與 $\mathrm{sinc}\left(0\right) = 1$ 一致。）

[▶ 27:03](https://youtu.be/u8CfXp2xKf8?t=1623) 時頻分析通常只看振幅大小，取絕對值後相位因子 $e^{-j 2\pi f t}$ 消失：

$$
\left|X\left(t, f\right)\right| = 2B \left|\mathrm{sinc}\!\left(2Bf\right)\right|.
$$

觀察其結構：**完全不隨時間 $t$ 改變，只隨頻率 $f$ 改變**——這正好符合常數訊號 $x\left(t\right) = 1$ 在任何時間點都長得一樣的特性。

### 6.2 sinc 函數的性質與零交越點

[▶ 27:55](https://youtu.be/u8CfXp2xKf8?t=1675)

【課堂討論】老師提問 $\mathrm{sinc}\left(t\right)$ 的定義公式，同學答出（加分）：

$$
\mathrm{sinc}\left(t\right) = \frac{\sin\!\left(\pi t\right)}{\pi t}
$$

關鍵性質整理（[▶ 28:48](https://youtu.be/u8CfXp2xKf8?t=1728)，`TFW_Write1.pdf` p. 68 紅字）：

1. **原點處取得最大值 $1$**：由羅必達法則（L'Hôpital's rule）：
   $$
   \mathrm{sinc}\left(0\right) = \lim_{t \to 0} \frac{\sin\!\left(\pi t\right)}{\pi t} = \lim_{t \to 0} \frac{\pi \cos\!\left(\pi t\right)}{\pi} = 1.
   $$
2. **衰減振盪**：$\sin\left(\pi t\right)$ 在 $\pm 1$ 之間來回振盪，除以分母 $\pi t$ 後，當 $\left|t\right|$ 越大，振盪振幅越衰減。
3. **零交越點（zero crossings）**：當 $t = n$ 為任意**非零整數**（$n = \pm 1, \pm 2, \pm 3, \dots$）時，分子 $\sin\left(n\pi\right) = 0$ 而分母非零，故：
   $$
   \mathrm{sinc}\left(n\right) = 0, \qquad n \in \mathbb{Z} \setminus \left\{0\right\}.
   $$

### 6.3 條紋狀時頻分布與理想結果比較

[▶ 30:59](https://youtu.be/u8CfXp2xKf8?t=1859)

將 $\mathrm{sinc}$ 函數的零交越條件套用到 $\left|X\left(t, f\right)\right| = 2B\left|\mathrm{sinc}\left(2Bf\right)\right|$，令 $2Bf = n$（$n \in \mathbb{Z} \setminus \left\{0\right\}$），得到沿頻率軸的一系列**水平零值線（zero crossings）**：

$$
f = \frac{n}{2B} = \pm \frac{1}{2B},\; \pm \frac{2}{2B},\; \pm \frac{3}{2B},\; \dots
$$

[▶ 32:03](https://youtu.be/u8CfXp2xKf8?t=1923) 由此描繪出常數訊號 $x\left(t\right) = 1$ 的 Rec-STFT 振幅時頻圖：
- 在正中央 $f = 0$ 處取得最大值 $2B$（主瓣涵蓋 $-\dfrac{1}{2B} < f < \dfrac{1}{2B}$）；
- 在 $f = \pm \dfrac{1}{2B}$ 處出現第一道零交越線（振幅降為 $0$）；
- 越過第一個零交越點後，原 $\mathrm{sinc}$ 變號為負，取絕對值後約在 $f \approx \pm \dfrac{1.5}{2B}$ 處出現次高峯（**局部極大值 local maximum**）；
- 接著在 $f = \pm \dfrac{2}{2B}$ 再度出現零交越線，約在 $f \approx \pm \dfrac{2.5}{2B}$ 又出現局部極大值……如此「最大峰值 $\to$ zero crossing $\to$ local maximum $\to$ zero crossing $\to$ local maximum」沿著正負 $f$ 軸反覆衰減延展。

[▶ 34:10](https://youtu.be/u8CfXp2xKf8?t=2050) **與理想時頻分布比較**：
- 常數 $x\left(t\right) = 1$ 只含有**直流成分（$f = 0$）**，在所有 $f \ne 0$ 處皆無頻率成分。
- 因此**最理想的時頻分布**應該是**完全貼在橫軸 $f = 0$ 上的一條細水平線**（對所有時間 $t$ 有值，對所有 $f \ne 0$ 皆為 $0$）。
  > ⚠️ 逐字稿缺字：[▶ 34:46](https://youtu.be/u8CfXp2xKf8?t=2086) 原字幕「它就只有在 T 等於 0 的地方有東西」，應為「$f = 0$ 的地方有東西」（前文 [▶ 34:10](https://youtu.be/u8CfXp2xKf8?t=2050) 與筆跡檔 `TFW_Write1.pdf` p. 68 右下圖皆明確畫出水平線 $f = 0$）。
- **窗寬 $B$ 的影響**（[▶ 35:18](https://youtu.be/u8CfXp2xKf8?t=2118)）：
  - **$B$ 越大（窗越寬）** $\implies$ 第一零交越點 $\pm \dfrac{1}{2B}$ 越向 $f = 0$ 靠攏（主瓣越窄）$\implies$ **越接近理想分布**；
  - **$B$ 越小（窗越窄）** $\implies$ $\pm \dfrac{1}{2B}$ 向外大幅張開 $\implies$ 離理想分布越遠。

這個結論與前一節 $\delta\left(t\right)$ 的結論**正好完全相反**！

---

## 7. 窗寬 B 的解析度取捨與測不準原理

[▶ 35:50](https://youtu.be/u8CfXp2xKf8?t=2150)

將上述兩個極端特例併在一起檢視（`TFW_Write1.pdf` p. 68 底部整理）：

| 窗寬參數 $B$ | 對 $\delta\left(t\right)$ 的時間展寬（$-B$ 到 $+B$） | 對 $x\left(t\right)=1$ 的頻率主瓣寬度（$-\dfrac{1}{2B}$ 到 $+\dfrac{1}{2B}$） | 時間解析度（$t$-axis resolution） | 頻率解析度（$f$-axis resolution） |
|---|---|---|---|---|
| **$B$ 較小（$B \downarrow$，窄窗）** | $2B$ 較窄（集中在 $t = 0$ 附近） | $\dfrac{1}{B}$ 較寬（主瓣向外擴張） | **提升（$\uparrow$）** | **下降（$\downarrow$）** |
| **$B$ 較大（$B \uparrow$，寬窗）** | $2B$ 較寬（遠離 $t = 0$ 被抹開） | $\dfrac{1}{B}$ 較窄（零交越點逼近 $f = 0$） | **下降（$\downarrow$）** | **提升（$\uparrow$）** |

[▶ 37:35](https://youtu.be/u8CfXp2xKf8?t=2255) 因此，窗寬 $B$ 的選擇必然存在一個**權衡取捨（trade-off）**：
- 窗太小 $\implies$ 頻率解析度不好；
- 窗太大 $\implies$ 時間解析度不好。
（從本集兩個特例的量級直接相乘也可看出：時間展寬 $2B$ 與頻率主瓣寬度 $\dfrac{1}{B}$ 的乘積 $\left(2B\right) \cdot \left(\dfrac{1}{B}\right) = 2$ 是與 $B$ 無關的常數，無法同時縮小。）

[▶ 38:15](https://youtu.be/u8CfXp2xKf8?t=2295) 【課堂討論】老師問道：像這樣「一個數學方法無法同時在時域與頻域都獲得很好的解析度」，這在物理與訊號處理中有一個非常著名的定理，叫作什麼？

同學答出：**測不準原理（Uncertainty Principle）**！（老師記下學號加分。）

> **核心觀念（測不準原理在時頻分析中的意義）**：我們**沒有辦法同時**對一個訊號在時域（time domain）的性質與頻域（frequency domain）的性質都量測得非常精準。

（[▶ 39:13](https://youtu.be/u8CfXp2xKf8?t=2353) 老師宣布下課休息十分鐘，下一節將用實際時變訊號在不同 $B$ 值下的時頻圖進一步觀察此現象。）

---

## 8. 一頁速查表

### STFT 窗函數與 Rec-STFT 核心公式

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 窗函數三大條件（`TFW2.pdf` p. 64） | (a) 偶對稱 $w\left(t\right) = w\left(-t\right)$；(b) 中心最大且隨 $\left|t\right|$ 遞減；(c) $\left|t\right|$ 大時 $w\left(t\right) \approx 0$ | 矩形窗、三角窗 $\Lambda\left(t\right)$、高斯窗、超拉普拉斯 $\exp\left(-a\left|t\right|^b\right)$（$b=2$ 即高斯）皆滿足 |
| 正 Rec-STFT（`TFW2.pdf` p. 65） | $X\left(t, f\right) = \displaystyle\int_{t-B}^{t+B} x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau$ | 由 $w\left(t-\tau\right) = \mathrm{rect}\!\left(\dfrac{\tau - t}{2B}\right)$ 截出 $\left[t-B, t+B\right]$；值非 $1$ 即 $0$ 免乘法，運算量最少（小波除外） |
| 反 Rec-STFT（`TFW2.pdf` p. 65） | $x\left(t\right) = \displaystyle\int_{-\infty}^{\infty} X\left(t_1, f\right) e^{j 2\pi f t}\, df$，條件 $t - B < t_1 < t + B$ | 由一般反 STFT 須滿足 $w\left(t_1 - t\right) \ne 0 \iff \left|t_1 - t\right| < B$，避免除以零 |

### Rec-STFT 重點性質速查（`TFW2.pdf` pp. 66–69）

| 性質 | 數學式 | 關鍵一步／幾何意義 |
|---|---|---|
| 位移性質（Shifting） | $x\left(\tau - \tau_0\right) \longmapsto X\left(t - \tau_0, f\right) e^{-j 2\pi f \tau_0}$ | 變數變換 $u = \tau - \tau_0$；取振幅後純相位消去，$\left|X\left(t - \tau_0, f\right)\right|$ 沿**橫軸（$t$ 軸）右移 $+\tau_0$**（若是 $+\tau_0$ 則左移） |
| 調變性質（Modulation） | $x\left(\tau\right) e^{j 2\pi f_0 \tau} \longmapsto X\left(t, f - f_0\right)$ | 合併指數 $e^{-j 2\pi \left(f - f_0\right)\tau}$；無額外相位，沿**縱軸（$f$ 軸）上移 $+f_0$** |
| 同時移至 $\left(\tau_0, f_0\right)$ | $x\left(t - \tau_0\right) e^{j 2\pi f_0 t} \longmapsto \left|X\left(t - \tau_0, f - f_0\right)\right|$ | 例：移至 $\left(3, 4\right)$ 取 $x\left(t - 3\right) e^{j 8\pi t}$ |
| 線性與 Parseval 定理 | $\displaystyle\int_{-\infty}^{\infty}\left|X\left(t, f\right)\right|^2 df = \int_{t-B}^{t+B}\left|x\left(\tau\right)\right|^2 d\tau$；二重積分為 $2B\displaystyle\int_{-\infty}^{\infty}\left|x\left(\tau\right)\right|^2 d\tau$ | 保留 FT 大部分性質；對 $t$ 積分時每個 $\tau$ 被窗寬 $2B$ 涵蓋故乘 $2B$ |

### 兩大特殊輸入與測不準原理（`TFW2.pdf` p. 68）

| 輸入 $x\left(t\right)$ | Rec-STFT 結果 | 理想時頻分布 | 較接近理想所需的 $B$ |
|---|---|---|---|
| $\delta\left(t\right)$ | $X\left(t, f\right) = 1$（$-B < t < B$），其餘為 $0$ | 垂直細線 $t = 0$ | **$B \downarrow$**（提升時間解析度，犧牲頻率解析度） |
| $1$ | $X\left(t, f\right) = 2B\,\mathrm{sinc}\left(2Bf\right) e^{-j 2\pi f t}$；零點 $f = \dfrac{n}{2B}$ | 水平細線 $f = 0$ | **$B \uparrow$**（提升頻率解析度，犧牲時間解析度） |

> **測不準原理取捨口訣**：$B \downarrow \implies t$ 解析度 $\uparrow$、$f$ 解析度 $\downarrow$；$B \uparrow \implies t$ 解析度 $\downarrow$、$f$ 解析度 $\uparrow$。

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 窗寬 $B$ 對時間與頻率解析度的取捨 | 第 5 集（`TFW2.pdf` pp. 71–72）直接以三段餘弦訊號比較 $B = 0.5, 1, 2$ 的時頻圖，直觀驗證解析度消長與時間軸殘留現象 |
| 矩形窗運算量最少但有 $\mathrm{sinc}$ 旁瓣振盪 | 第 5 集起（`TFW2.pdf` pp. 73–77）討論 Rec-STFT 優缺點與其他窗函數（三角窗、Hanning、Hamming、高斯窗、非對稱窗） |
| 測不準原理與高斯窗的優勢 | Ch. III Gabor Transform（`TFW3.pdf`）正式證明**測不準原理（Uncertainty Principle）**的精確數學下界，並證明**高斯窗**正是達到下界等號的最佳窗函數 |
| 位移與調變對應時頻平面平移 | Ch. VIII Motions on the Time-Frequency Distribution（`TFW8.pdf`）將平移擴展至縮放、旋轉、錯切等完整時頻幾何變換 |

---

## 附：本集一句話總結

> **矩形窗 STFT 憑藉「非 $1$ 即 $0$」免乘法的特性成為運算量最少的時頻分析，並完整繼承傅立葉轉換的各項性質（時域位移與調變皆化為時頻平面平移）；但從 $\delta\left(t\right)$ 與常數 $1$ 兩個特例可知，窗寬 $B$ 必然在時間解析度與頻率解析度之間拉鋸，這正是測不準原理的直接展現。**

---

## ⚠️ 待確認清單

1. [▶ 10:58](https://youtu.be/u8CfXp2xKf8?t=658) `10:58–12:36` 老師在黑板寫位移性質時未說話，whisper 輸出靜音幻覺（「法定人數不足／感谢观看／中文字幕提供」）。依 `12:36–14:46` 的口頭講解可知當時黑板使用舊版加號記法 $x\left(\tau + \tau_0\right)$（新版講義 `TFW2.pdf` p. 67 已改為減號記法 $x\left(\tau - \tau_0\right)$），若需確認該段板書是否另含完整變數變換推導步驟，須回看原影片畫面。
2. [▶ 18:09](https://youtu.be/u8CfXp2xKf8?t=1089) 課堂平移練習（移至 $\left(3, 4\right)$）時，第一位同學離麥克風過遠未收音；依老師回應推知同學把時間位移符號寫反（如 $x\left(t + 3\right)$），確切原句待必要時回聽原影片確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」9/27-1 錄影逐字稿（whisper large-v3-turbo，39:31）與講義 `TFW2.pdf`、`TFW_Write1.pdf` 整理。*
