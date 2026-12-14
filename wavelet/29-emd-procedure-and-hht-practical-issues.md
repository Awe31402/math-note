---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 29
lecture: 11/29-4（第十二週第四節）
date: 11/29
video: https://youtu.be/Ft6sWunb9cQ
notes: 講義 `TFW11.pdf`（XI. Hilbert Huang Transform）11-C～11-E pp. 345–362、附錄十四 pp. 363–368（筆跡檔 `TFW_Write6.pdf` pp. 345–368）
---

# 第 29 集 · 11/29-4：經驗模態分解（EMD）完整流程、B-spline 插值與 HHT 實務問題 [▶ 影片](https://youtu.be/Ft6sWunb9cQ)

← 上一集：[28](28-hilbert-transform-and-imf.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[30](30-wavelet-motivation-and-haar-construction.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 29 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（51:47，whisper large-v3-turbo）＋ 講義 `TFW11.pdf` pp. 345–368、`TFW_Write6.pdf` pp. 345–368
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「希爾伯特–黃轉換（HHT）」聽成「騎修大火焰存風／天文完整／天本換尊峰／天罗换存放／Heber幻存风／业本化尘封／第二个万准后」，「希爾伯特轉換」聽成「黑格尘／线风／第二个传播」，「經驗模態分解（Empirical Mode Decomposition, EMD）」聽成「Ibindico」，「IMF」聽成「RNH图／INF／IRF／ILF／IF／暗原图／爱与福气／5A1」，「上／下封包」聽成「三家方包／三通包／沙头包／三下红包／三下佛包／三项风暴／上风包／下风包／伤口包」，「局部極大值／極小值」聽成「local pick／Nomal Mesma／LocoMesma／Lokomechima／Loco密码／Local Baseball」，「B-spline」聽成「B-Spy／BizWise／Cupid B-Spy／Tierb／scribe」，「內插（interpolation）」聽成「Boletian／interplay／英特博類訊」，「Lagrange」聽成「南湖安靜／藍觀景／狼犯去」，「多項式」聽成「多像式／多强是／多价式／多小时」，「sinc 函數」聽成「运辟的翻讯」，「lowpass mask」聽成「Low Pass的一个MASIC」，「連續（continuous）」聽成「坎坷／列區」，「threshold」聽成「随后的」，「趨勢」聽成「居士／虚实／去世」，「過零點」聽成「核心／红旗／分离用空气」，「瞬時頻率」聽成「顺势比率／顺势理论」，「無限多個解」聽成「五千多个钱／五千多个节」，「邊界」聽成「编辑／边境／偏见／点解／天界」，「前處理」聽成「浅处理」，「雜訊（noise）」聽成「杂讯／诈讯／查询」，「濾波器（filter）」聽成「预波器／Piator／WIFT」，「打鼾」聽成「大汗」，「冰河期」聽成「平核期」，「地球暖化」聽成「地球浓化」，「黃院士」聽成「马云／反面」。板書與畫圖段落（[▶ 01:00](https://youtu.be/Ft6sWunb9cQ?t=60)、[▶ 15:19](https://youtu.be/Ft6sWunb9cQ?t=919)、[▶ 20:37](https://youtu.be/Ft6sWunb9cQ?t=1237)、[▶ 33:45](https://youtu.be/Ft6sWunb9cQ?t=2025)–[▶ 34:15](https://youtu.be/Ft6sWunb9cQ?t=2055)、[▶ 41:13](https://youtu.be/Ft6sWunb9cQ?t=2473)–[▶ 42:13](https://youtu.be/Ft6sWunb9cQ?t=2533)）出現 whisper 靜音幻覺字幕（「請不吝點讚…」、「感謝觀看」、「中文字幕 李宗盛」、「優優獨播劇場」），內容依講義與筆跡檔補回並另行標註。

> 本集是第十一章的主體：老師先預告**第四次作業就是實作 HHT**，接著逐步講解**經驗模態分解（Empirical Mode Decomposition, EMD）**的 Steps 1–8——找局部極大／極小值、用 **cubic B-spline** 連成上下封包、取平均、相減、檢查是否為 IMF、扣掉 IMF 後再重來，直到剩下的 $x_0\left(t\right)$ 是趨勢為止；中間插講附錄的五種**內插（interpolation）**方法，說明為何選 cubic B-spline（一、二次微分都連續、計算量小），並示範 MATLAB `spline` 指令；Step 9 比較求瞬時頻率的三種方法，指出 $\tan^{-1}$ 有無限多解，最後採用**過零點數 $/4B$**；再談兩個實務問題——**邊界點要不要當極值**（四種策略＋老師建議的 $d/2$ 判準）與**雜訊造成假極值**（先做前置濾波）；最後以氣溫和打鼾聲兩例說明 HHT 適合**有趨勢**的訊號。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 作業預告與 EMD 簡介](#1-作業預告與-emd-簡介)
- [2. Steps 1–3：找局部極大值並連成上封包](#2-steps-13找局部極大值並連成上封包)
- [3. 插講：五種內插方法與 B-spline（附錄十四）](#3-插講五種內插方法與-b-spline附錄十四)
  - [3.1 線性內插](#31-線性內插)
  - [3.2 Lagrange 內插與多項式內插](#32-lagrange-內插與多項式內插)
  - [3.3 Lowpass filter 內插](#33-lowpass-filter-內插)
  - [3.4 B-spline 內插](#34-b-spline-內插)
  - [3.5 MATLAB 指令 spline](#35-matlab-指令-spline)
- [4. Steps 4–7：下封包、平均、相減、檢查 IMF](#4-steps-47下封包平均相減檢查-imf)
- [5. Step 8：扣掉 IMF，直到剩下趨勢](#5-step-8扣掉-imf直到剩下趨勢)
- [6. Step 9：求每個 IMF 的瞬時頻率](#6-step-9求每個-imf-的瞬時頻率)
- [7. 實務問題一：邊界點](#7-實務問題一邊界點)
- [8. 實務問題二：雜訊](#8-實務問題二雜訊)
- [9. 例子與 HHT 的適用範圍](#9-例子與-hht-的適用範圍)
- [10. 一頁速查表](#10-一頁速查表)
- [11. 與後續集數的連結](#11-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比新版 `TFW11.pdf` 約少 $29$–$30$ 頁（課堂口頭報的 p. 326、328、331 對應新版 pp. 355、357、360；B-spline 公式頁口頭報 p. 337，新版是 p. 367）。舊版的「附錄十一」在新版是「附錄十四」。下表一律用新版頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 第四次作業＝HHT；EMD 簡介 | [▶ 00:00](https://youtu.be/Ft6sWunb9cQ?t=0) | `TFW11.pdf` p. 345 |
| Steps 1–3：極大值、上封包 | [▶ 01:58](https://youtu.be/Ft6sWunb9cQ?t=118) | `TFW11.pdf` pp. 345–346 |
| 五種內插方法、B-spline、MATLAB `spline` | [▶ 03:30](https://youtu.be/Ft6sWunb9cQ?t=210) | `TFW11.pdf` pp. 363–368 |
| Steps 4–7：下封包、平均、相減、檢查 IMF、threshold | [▶ 16:55](https://youtu.be/Ft6sWunb9cQ?t=1015) | `TFW11.pdf` pp. 347–350 |
| Step 8：扣掉 IMF、趨勢的停止條件 | [▶ 23:39](https://youtu.be/Ft6sWunb9cQ?t=1419) | `TFW11.pdf` p. 351 |
| Step 9：求瞬時頻率三方法、$\tan^{-1}$ 多解 | [▶ 28:29](https://youtu.be/Ft6sWunb9cQ?t=1709) | `TFW11.pdf` p. 352 |
| 邊界點問題與老師建議的判準 | [▶ 32:39](https://youtu.be/Ft6sWunb9cQ?t=1959) | `TFW11.pdf` pp. 353–354；`TFW_Write6.pdf` p. 354 |
| 雜訊與前置濾波 | [▶ 43:45](https://youtu.be/Ft6sWunb9cQ?t=2625) | `TFW11.pdf` p. 353 |
| 氣溫、打鼾聲例子；HHT 適用範圍 | [▶ 46:08](https://youtu.be/Ft6sWunb9cQ?t=2768) | `TFW11.pdf` pp. 355–362 |

---

## 1. 作業預告與 EMD 簡介

[▶ 00:00](https://youtu.be/Ft6sWunb9cQ?t=0) 【口頭】**第四次作業的程式題就是 HHT**，所以要把下面的流程弄清楚。

[▶ 00:30](https://youtu.be/Ft6sWunb9cQ?t=30) 上一集說過，HHT 的第一步是把一維訊號分解成很多個 IMF（像弦波、但振幅和頻率可以變的函數）。這個分解流程叫做**經驗模態分解（Empirical Mode Decomposition, EMD）**。講義 `TFW11.pdf` p. 345：Steps 1–8 是 EMD。

> ⚠️ 逐字稿缺字：[▶ 01:00](https://youtu.be/Ft6sWunb9cQ?t=60) 原字幕「那這中文是經驗法則」。"empirical" 的中文是「經驗的」，老師要說的可能是「經驗模態分解」或只是解釋 empirical 的意思；接著字幕就被幻覺蓋掉了。

---

## 2. Steps 1–3：找局部極大值並連成上封包

**Step 1（初始化）**（`TFW11.pdf` p. 345）：

$$y\left(t\right) = x\left(t\right), \qquad n = 1, \qquad k = 1$$

其中 $x\left(t\right)$ 是輸入，$n$ 數「第幾個 IMF」，$k$ 數「找同一個 IMF 時迭代了幾次」。

**Step 2（找局部極大值，local peaks）** [▶ 01:58](https://youtu.be/Ft6sWunb9cQ?t=118)：局部極大值就是**比左右兩邊的點都大**的點。

**Step 3（連接局部極大值）** [▶ 02:28](https://youtu.be/Ft6sWunb9cQ?t=148)：把極大值連起來，就是**上封包** $e_{\max}\left(t\right)$。

[▶ 02:59](https://youtu.be/Ft6sWunb9cQ?t=179) 怎麼連？最直觀的是用直線，但直線連起來會**一折一折**的，看起來很奇怪。講義 p. 346 圖上的上封包看起來卻很平滑，因為它不是用直線，而是用 **B-spline**（講義：通常使用 **cubic B-spline**）。

---

## 3. 插講：五種內插方法與 B-spline（附錄十四）

[▶ 03:30](https://youtu.be/Ft6sWunb9cQ?t=210) 不是每位同學都學過 B-spline，所以老師跳到附錄（課堂說「附錄十一」，新版是**附錄十四**，`TFW11.pdf` pp. 363–370）。

【口頭】B-spline 是做影像處理時常用的內插方法。內插方法很多，但 B-spline 到現在仍然很常用，而且**計算量相對少**。

**問題設定**（p. 363）：已知取樣點 $t_1, t_2, \ldots, t_N$ 上的值 $x\left(t_1\right), \ldots, x\left(t_N\right)$，要求其他時間點的 $x\left(t\right)$。

### 3.1 線性內插

[▶ 04:45](https://youtu.be/Ft6sWunb9cQ?t=285) 最簡單：兩點之間連直線。中間的值就是兩端值按距離加權相加。缺點：連起來會一折一折。

### 3.2 Lagrange 內插與多項式內插

[▶ 05:17](https://youtu.be/Ft6sWunb9cQ?t=317) **Lagrange 內插**（p. 364）：用多項式內插，每個取樣值乘上一個多項式再加起來：

$$x\left(t\right) = \sum_{n=1}^{N} \frac{\prod_{j=1, j\neq n}^{N}\left(t - t_j\right)}{\prod_{j=1, j\neq n}^{N}\left(t_n - t_j\right)}\, x\left(t_n\right)$$

可驗證它確實通過每個取樣點：代 $t = t_m$ 時，$n \neq m$ 的項分子含 $\left(t_m - t_m\right) = 0$；$n = m$ 的項分子分母相同，係數為 $1$。所以 $x\left(t_m\right)$ 被正確保留。

【講義補充】p. 364 列出 $N = 4$ 的展開例子。

[▶ 05:48](https://youtu.be/Ft6sWunb9cQ?t=348) **多項式內插**（p. 365）：直接假設

$$x\left(t\right) = \sum_{n=1}^{N} a_n t^{n-1}$$

[▶ 06:49](https://youtu.be/Ft6sWunb9cQ?t=409) 有 $N$ 個未知係數 $a_1, \ldots, a_N$，又有 $N$ 個條件（通過 $N$ 個點），構成 $N\times N$ 線性方程組：

$$\begin{bmatrix} 1 & t_1 & t_1^2 & \cdots & t_1^{N-1} \\ 1 & t_2 & t_2^2 & \cdots & t_2^{N-1} \\ \vdots & & & & \vdots \\ 1 & t_N & t_N^2 & \cdots & t_N^{N-1} \end{bmatrix} \begin{bmatrix} a_1 \\ a_2 \\ \vdots \\ a_N \end{bmatrix} = \begin{bmatrix} x\left(t_1\right) \\ x\left(t_2\right) \\ \vdots \\ x\left(t_N\right) \end{bmatrix}$$

把矩陣求反矩陣乘過去，就得到係數。

**多項式方法的缺點** [▶ 07:51](https://youtu.be/Ft6sWunb9cQ?t=471)：

- 計算量大。三、四個點沒問題，但 $100$ 個點就要用 $99$ 次多項式。
- [▶ 08:22](https://youtu.be/Ft6sWunb9cQ?t=502) $99$ 次多項式**變化非常劇烈**，算出來的結果反而不能反映原本訊號的特性。

### 3.3 Lowpass filter 內插

[▶ 09:22](https://youtu.be/Ft6sWunb9cQ?t=562) 傳統取樣理論：若取樣間隔**固定**，取樣後的頻譜是原頻譜每隔一個週期重複一次；用一個 lowpass mask 濾出中間那份，就還原原訊號（p. 366）。Lowpass mask 在時域就是 sinc 函數：

$$x\left(t\right) = \sum_{n=1}^{N} x\left(t_n\right)\,\mathrm{sinc}\left(\frac{t - t_n}{\Delta t}\right)$$

[▶ 10:27](https://youtu.be/Ft6sWunb9cQ?t=627) 這方法很好用，但**只適用於取樣間隔固定**（$t_{n+1} - t_n = \Delta t$）的情形。HHT 的局部極大／極小值位置**不是等間隔的**，所以很難用在 HHT。

### 3.4 B-spline 內插

[▶ 10:57](https://youtu.be/Ft6sWunb9cQ?t=657) HHT 用的是第五種：**B-spline**（簡稱 spline）。講義 p. 367 的遞迴定義看起來很複雜：

$$B_{n,0}\left(t\right) = \begin{cases} 1, & t_n < t < t_{n+1} \\ 0, & \text{otherwise} \end{cases}$$

$$B_{n,m}\left(t\right) = \frac{t - t_n}{t_{n+m} - t_n} B_{n,m-1}\left(t\right) + \frac{t_{n+m+1} - t}{t_{n+m+1} - t_{n+1}} B_{n+1,m-1}\left(t\right), \quad t_n < t < t_{n+m+1}$$

$$x\left(t\right) = \sum_{n=1}^{N} x\left(t_n\right) B_{n,m}\left(t\right)$$

但它的**物理意義很簡單**：$B_{n,m}\left(t\right)$ 是 $m$ 次多項式（`TFW_Write6.pdf` p. 367 紅字）。也就是**每兩個相鄰點之間用一段 $m$ 次多項式**連起來：

| order $m$ | 名稱 | 點與點之間 | 連續性 |
|---|---|---|---|
| $1$ | linear B-spline | 一次多項式（＝線性內插） | $x\left(t\right)$ 連續，$x'\left(t\right)$ 不連續 |
| $2$ | quadratic B-spline | 二次多項式 | $x, x'$ 連續，$x''$ 不連續 |
| $3$ | **cubic B-spline**（最常用） | 三次多項式 | $x, x', x''$ 都連續 |

[▶ 11:59](https://youtu.be/Ft6sWunb9cQ?t=719) 老師解釋：

- 用直線連時，$x\left(t\right)$ 連續，但轉折處有明顯的角，代表**一次微分不連續**。
- [▶ 12:35](https://youtu.be/Ft6sWunb9cQ?t=755) 用二次多項式，一次微分連續，二次微分不連續。
- [▶ 13:06](https://youtu.be/Ft6sWunb9cQ?t=786) 用三次（cubic），一次、二次微分都連續；要到**三次微分**才不連續。

[▶ 13:41](https://youtu.be/Ft6sWunb9cQ?t=821) 所以 HHT 用 cubic B-spline 連出來的封包看起來很平滑——三次微分的不連續，肉眼不太容易感受到。這就是 B-spline 內插的好處。

### 3.5 MATLAB 指令 spline

[▶ 14:44](https://youtu.be/Ft6sWunb9cQ?t=884) 在 MATLAB 裡直接用 `spline` 指令即可（講義 p. 368；它用的就是 cubic B-spline）：

```matlab
x  = 0:1:10;        % 原本的取樣點位置
y  = sin(x);        % 取樣點上的值
xx = 0:0.1:10.2;    % 內插後想要的新取樣點
yy = spline(x, y, xx);
plot(x, y, 'o', xx, yy)
```

參數意義：

- `x`：原本已知點的**位置**（HHT 裡就是局部極大值所在的時間）；
- `y`：已知點的**值**；
- `xx`：要算出值的新位置（例如從 0、0.1、0.2…一路到最後）；
- 輸出 `yy`：新位置上的內插值。

（[▶ 15:19](https://youtu.be/Ft6sWunb9cQ?t=919) 逐字稿這段是亂碼，參數說明依講義與 [▶ 15:54](https://youtu.be/Ft6sWunb9cQ?t=954) 的口述整理。）

【講義補充】pp. 369–370 另有 Python 版本（`scipy.interpolate.splrep` 搭配 `BSpline`，`k=3`），課堂沒講。

【口頭】[▶ 16:24](https://youtu.be/Ft6sWunb9cQ?t=984) 老師說「用 spline 算封包」這件事他原本也不知道，是黃鍔院士來演講時他親自問了，院士才告訴他。

---

## 4. Steps 4–7：下封包、平均、相減、檢查 IMF

**Steps 4–5（下封包）** [▶ 16:55](https://youtu.be/Ft6sWunb9cQ?t=1015)（p. 347）：同樣道理，找出局部極小值（local dips），再用 spline 連起來，得到**下封包** $e_{\min}\left(t\right)$。

所以 **Steps 2–5 就是在找上下封包**。

**Step 6-1（平均）** [▶ 17:25](https://youtu.be/Ft6sWunb9cQ?t=1045)（p. 348）：上下封包取平均（講義圖上的粉紅線）：

$$z\left(t\right) = \frac{e_{\min}\left(t\right) + e_{\max}\left(t\right)}{2}$$

**Step 6-2（相減，residue）** [▶ 17:55](https://youtu.be/Ft6sWunb9cQ?t=1075)（p. 349）：

$$h_k\left(t\right) = y\left(t\right) - z\left(t\right)$$

[▶ 18:26](https://youtu.be/Ft6sWunb9cQ?t=1106) 對照第 27 集的 Example 1：找出上下封包平均（天空藍那條線），把輸入減掉它，就得到第一個 IMF。

**Step 7（檢查是否為 IMF）** [▶ 18:56](https://youtu.be/Ft6sWunb9cQ?t=1136)（p. 350）：減完的 $h_k\left(t\right)$ **不一定**已經是 IMF，要檢查上一集的兩個條件：

1. 局部極大值是否都 $> 0$，局部極小值是否都 $< 0$；
2. 對 $h_k\left(t\right)$ **重新**求上封包 $u_1\left(t\right)$ 和下封包 $u_0\left(t\right)$，檢查

   $$\left|\frac{u_1\left(t\right) + u_0\left(t\right)}{2}\right| < \text{threshold} \quad \text{for all } t$$

[▶ 21:37](https://youtu.be/Ft6sWunb9cQ?t=1297) 注意：$u_1\left(t\right)$、$u_0\left(t\right)$ 是**根據 $h_k\left(t\right)$ 重新算**的封包，跟前面根據 $y\left(t\right)$ 算的 $e_{\max}$、$e_{\min}$ **不一樣**。（[▶ 20:37](https://youtu.be/Ft6sWunb9cQ?t=1237) 板書段被幻覺字幕蓋掉。）

**threshold 要自己設** [▶ 22:37](https://youtu.be/Ft6sWunb9cQ?t=1357)：threshold 設得不一樣，同一個訊號是不是 IMF 的結論也會不一樣。老師舉例：若某訊號的封包平均大約落在某個值，threshold 設 $0.5$ 或 $0.4$ 它就算 IMF；設成 $0.1$ 可能就還不算。

**判斷結果** [▶ 23:39](https://youtu.be/Ft6sWunb9cQ?t=1419)：

- **是 IMF**（或 $k \geq K$）：記下來 $c_n\left(t\right) = h_k\left(t\right)$，它就是 $x\left(t\right)$ 的**第 $n$ 個 IMF**，進入 Step 8。
- **不是 IMF**：令 $y\left(t\right) = h_k\left(t\right)$，$k = k + 1$，回到 Steps 2–6 重做。

【講義補充】p. 350：為了避免無止盡的迴圈，可以設定 $k$ 的上限 $K$。

---

## 5. Step 8：扣掉 IMF，直到剩下趨勢

[▶ 24:40](https://youtu.be/Ft6sWunb9cQ?t=1480) 找到第 $n$ 個 IMF 後（p. 351），把目前找到的所有 IMF 從原訊號扣掉：

$$x_0\left(t\right) = x\left(t\right) - \sum_{s=1}^{n} c_s\left(t\right)$$

然後檢查 $x_0\left(t\right)$ 是不是**趨勢**：

- **不是**：令 $n = n + 1$、$y\left(t\right) = x_0\left(t\right)$，回到 Steps 2–7 找下一個 IMF。
- **是**：EMD 完成。

[▶ 26:12](https://youtu.be/Ft6sWunb9cQ?t=1572) **什麼是趨勢？怎麼判斷？** 老師認為趨勢通常是**常數、一次或二次多項式**：

| 趨勢形式 | 局部極值數 |
|---|---|
| 常數 | $0$ |
| 一次多項式（直線） | $0$（單調） |
| 二次多項式（拋物線） | $1$ |

[▶ 26:45](https://youtu.be/Ft6sWunb9cQ?t=1605) 所以停止條件是：**$x_0\left(t\right)$ 最多只有一個局部極值**（換言之它是二次以下的多項式）。

> 【講義補充】講義兩處寫法略有不同：p. 351 本文寫 "no more than one extreme point"（與課堂口述一致）；同頁的流程圖則寫 "$x_0\left(t\right)$ has only 0~3 extremes?"。兩邊並列，實作時可依訊號調整。

[▶ 27:54](https://youtu.be/Ft6sWunb9cQ?t=1674) 整個流程是**兩層迴圈**（p. 351 流程圖）：

```
Step 1: y = x, n = 1
   ┌─> Steps 2–6: 求 h_k = y − (e_max + e_min)/2
   │   Step 7: h_k 是 IMF？ ── 否 ──> y = h_k, k = k+1 ─┐（內層迴圈）
   │        │ 是                                       │
   │        └─> c_n = h_k                    <─────────┘
   │   Step 8: x_0 = x − Σ c_s 只剩 0~1 個極值？
   └── 否：n = n+1, y = x_0（外層迴圈）
            是：x_0 是趨勢 → Step 9
```

最後得到

$$x\left(t\right) = x_0\left(t\right) + \sum_{s=1}^{n} c_s\left(t\right)$$

即**趨勢＋$n$ 個 IMF**。第四次作業就是以這個流程，把講義的例子正確分解成這幾個成分。

---

## 6. Step 9：求每個 IMF 的瞬時頻率

[▶ 28:29](https://youtu.be/Ft6sWunb9cQ?t=1709) 分解完後，對每個 IMF $c_s\left(t\right)$ 求瞬時頻率（p. 352）。三種方法：

**Method 1：希爾伯特轉換。** 這是黃院士最原始的構想——HHT 本來就是為了改進希爾伯特轉換。但後來發現它有缺點 [▶ 29:30](https://youtu.be/Ft6sWunb9cQ?t=1770)：

1. 麻煩，還是要用到傅立葉轉換；
2. 要算 $\theta = \tan^{-1}\frac{x_H}{x}$，而 **$\tan^{-1}$ 有無限多個解**。例如 $\tan\theta = 1$，$\theta$ 可以是 $45^\circ$，也可以是 $225^\circ$……

**Method 2：STFT。** [▶ 30:31](https://youtu.be/Ft6sWunb9cQ?t=1831) 對每個成分做 STFT 也可以，但也需要一些計算量。

**Method 3：數過零點。** 後來發現可以直接用過零點的數目求瞬時頻率：

[▶ 31:02](https://youtu.be/Ft6sWunb9cQ?t=1862) 推導：

1. 兩個過零點＝一個週期，所以「過零點數 $\div 2$」＝週期數；
2. [▶ 31:34](https://youtu.be/Ft6sWunb9cQ?t=1894) 想知道時間 $t$ 附近的瞬時頻率，就開一個從 $t - B$ 到 $t + B$ 的窗，長度是 $2B$；
3. 週期數 $\div$ 時間長度＝頻率，所以總共除以 $2 \times 2B = 4B$：

$$F_s\left(t\right) = \frac{\text{the number of zero-crossings of } c_s\left(t\right) \text{ between } t-B \text{ and } t+B}{4B}$$

---

## 7. 實務問題一：邊界點

[▶ 32:39](https://youtu.be/Ft6sWunb9cQ?t=1959) HHT 計算中會遇到一些小問題，文獻陸續有討論（p. 353）。第一個是**邊界**：

[▶ 34:45](https://youtu.be/Ft6sWunb9cQ?t=2085) 局部極大值是「比左右兩邊都大」的點。但邊界點只有一邊可以比，另一邊超出範圍了。那最左、最右的點到底算不算極值？有時候會模稜兩可（p. 354 兩張圖）。

[▶ 35:16](https://youtu.be/Ft6sWunb9cQ?t=2116) 目前**沒有統一的方法**。講義列出四種：

**(1) 只用非邊界的極值點** [▶ 35:46](https://youtu.be/Ft6sWunb9cQ?t=2146)：乾脆不管邊界。

- 問題：會少掉一些資訊。[▶ 36:23](https://youtu.be/Ft6sWunb9cQ?t=2183) 最後一個極值點到邊界可能還有一段距離，這段完全沒資料。
- 而 B-spline 是**三次多項式**，[▶ 36:54](https://youtu.be/Ft6sWunb9cQ?t=2214) 自變數稍微大一點，值就變很大。超出最後一個極值點往外延伸時，封包可能突然暴衝，誤差很大。

**(2) 把最左、最右的點當成極值** [▶ 37:26](https://youtu.be/Ft6sWunb9cQ?t=2246)：可解決邊界誤差。

- 問題：[▶ 37:57](https://youtu.be/Ft6sWunb9cQ?t=2277) 若邊界點離某個極值很近，例如邊界點就在一個極小值旁邊剛爬上來一點點，卻被硬當成極大值，它的值和其他極大值差很多，封包在邊界就會被拉偏，產生很大的誤差。

**(3) 預測邊界外極值的位置和大小** [▶ 38:28](https://youtu.be/Ft6sWunb9cQ?t=2308)：例如極值之間的間隔都是 $2$，就合理推測邊界外下一個極值也在距離 $2$ 的位置。

- 問題：[▶ 39:33](https://youtu.be/Ft6sWunb9cQ?t=2373) 預測可能出錯，世界上沒有完全準的預測。

**(4) 用邊界點和最近極值點的距離來判斷** [▶ 40:03](https://youtu.be/Ft6sWunb9cQ?t=2403)：老師建議實際寫程式時用這個簡單方法——雖不完美，但夠用。

判準（`TFW_Write6.pdf` p. 354 紅字；[▶ 42:43](https://youtu.be/Ft6sWunb9cQ?t=2563)）：令 $d$ 為**極值之間的平均距離**，

$$\text{邊界點到最近極值的距離} \begin{cases} \leq \dfrac{d}{2} & \Rightarrow \text{不當極值（捨棄）} \\[2mm] > \dfrac{d}{2} & \Rightarrow \text{當成極值} \end{cases}$$

[▶ 43:14](https://youtu.be/Ft6sWunb9cQ?t=2594) 這個 $0.5$ 不一定是最好的，可以當作參數自己調整。

（[▶ 40:41](https://youtu.be/Ft6sWunb9cQ?t=2441)–[▶ 42:13](https://youtu.be/Ft6sWunb9cQ?t=2533) 板書段被幻覺字幕蓋掉，判準依筆跡檔補回。）

---

## 8. 實務問題二：雜訊

[▶ 43:45](https://youtu.be/Ft6sWunb9cQ?t=2625) 有時候也需要**前處理**。作業的例子應該不會遇到，但處理真實訊號時常有雜訊。

[▶ 44:20](https://youtu.be/Ft6sWunb9cQ?t=2660) 訊號整體看起來有週期性，但某處剛好有一點雜訊。HHT 找局部極大／極小值大部分不需運算，但**對雜訊很敏感**——一點點雜訊就會產生**假的局部極大／極小值**。

[▶ 45:03](https://youtu.be/Ft6sWunb9cQ?t=2703) 解法（p. 353）：先用**前置濾波器（pre-filter）**把細微的雜訊濾掉，避免假極值造成誤判。

---

## 9. 例子與 HHT 的適用範圍

**Example 1：氣溫的解讀** [▶ 46:08](https://youtu.be/Ft6sWunb9cQ?t=2768)（p. 355–356）：程式寫對，就能把訊號分成低頻成分、高頻成分和趨勢。若這是氣候訊號：

- 高頻成分 ↔ 每天白天、晚上的溫度變化；
- 低頻成分 ↔ 以一年為週期的春夏秋冬變化；
- 趨勢 ↔ 地球暖化。

【口頭】[▶ 46:39](https://youtu.be/Ft6sWunb9cQ?t=2799) 也有學者提出相反的看法：幾百年、幾個世紀後地球可能面臨下一次冰河期，溫度反而會下降。總之，除了短期、中期的週期外，還有一個趨勢。

**Example 2：打鼾聲（hum signal）** [▶ 47:12](https://youtu.be/Ft6sWunb9cQ?t=2832)（p. 357，課堂說 p. 328）：不是每個訊號都適合 HHT。這是睡覺時錄下的**打鼾聲**。

- [▶ 47:42](https://youtu.be/Ft6sWunb9cQ?t=2862) HHT 的結果（pp. 358–360，課堂說 p. 331）分出非常多成分（講義圖列出 IMF1–IMF11 及 $x_0\left(t\right)$）。
- 【課堂討論】老師問：有沒有同學能說出每個成分的物理意義？（沒有同學回答。）[▶ 48:12](https://youtu.be/Ft6sWunb9cQ?t=2892) 只看到一堆一大一小的訊號，不像 Example 1 那樣清楚對應高頻、低頻。
- [▶ 48:43](https://youtu.be/Ft6sWunb9cQ?t=2923) 這個訊號也**沒有什麼趨勢**：生理訊號一陣一陣的，大體上在零附近上下振盪。最後的 $x_0\left(t\right)$ 看起來像條曲線，但看縱軸刻度，其實**非常接近常數**。

**結論** [▶ 49:45](https://youtu.be/Ft6sWunb9cQ?t=2985)（p. 361 Comparison、p. 362 Conclusion）：

HHT 的主要優點：

1. 避免複雜的數學理論分析；
2. 可以找到函數的**趨勢**；
3. 和其他時頻分析一樣，能分析頻率隨時間改變的訊號。

[▶ 50:17](https://youtu.be/Ft6sWunb9cQ?t=3017) 適合分析**有趨勢**的訊號：

- **氣候訊號**；
- **經濟訊號**：大部分國家有一年、五年的景氣循環，但大體上（除少數國家）都有成長的趨勢；
- **地質訊號**：海平面、地殼（板塊）的移動。

講義 p. 361 還列了 Acoustics、Music signal（比較適合其他時頻分析）。p. 362 的結論：

> 當訊號含有「趨勢」，或是由少數幾個 sinusoid functions 組合而成、而且這些 sinusoid functions 的振幅相差懸殊時，可以用 HHT 來分析。

[▶ 50:48](https://youtu.be/Ft6sWunb9cQ?t=3048) 所以用 HHT 前，先看看分析的對象有沒有趨勢成分。有趨勢就用 HHT，能同時分析趨勢與短期週期。

【口頭】[▶ 51:21](https://youtu.be/Ft6sWunb9cQ?t=3081) 下週有四位同學做口頭報告（有加分）。

---

## 10. 一頁速查表

### EMD 演算法（Steps 1–8）

| Step | 做什麼 | 公式 |
|---|---|---|
| 1 | 初始化 | $y = x$，$n = 1$，$k = 1$ |
| 2–3 | 找局部極大值，用 cubic B-spline 連成上封包 | $e_{\max}\left(t\right)$ |
| 4–5 | 找局部極小值，連成下封包 | $e_{\min}\left(t\right)$ |
| 6-1 | 平均 | $z = \frac{e_{\min} + e_{\max}}{2}$ |
| 6-2 | 相減 | $h_k = y - z$ |
| 7 | 檢查 IMF：極大 $>0$、極小 $<0$；$\left\lvert\frac{u_1+u_0}{2}\right\rvert < \text{threshold}$（$u_1, u_0$ 由 $h_k$ 重算） | 是：$c_n = h_k$；否：$y = h_k$，$k{+}{+}$，回 Step 2 |
| 8 | 扣掉 IMF，檢查趨勢 | $x_0 = x - \sum_{s=1}^{n} c_s$；極值 $\leq 1$ 即停，否則 $y = x_0$，$n{+}{+}$ |

結果：$x\left(t\right) = x_0\left(t\right) + \sum_{s=1}^{n} c_s\left(t\right)$（趨勢＋IMF）。

### Step 9：瞬時頻率

| 方法 | 缺點／公式 |
|---|---|
| 希爾伯特轉換 | 要用傅立葉轉換；$\tan^{-1}$ 有無限多解（$45^\circ$ 與 $225^\circ$） |
| STFT | 有計算量 |
| 過零點 | $F_s\left(t\right) = \frac{\#\text{zero-crossings in }\left[t-B,\,t+B\right]}{4B}$（$\div 2$ 得週期數，$\div 2B$ 得頻率） |

### 內插方法

| 方法 | 重點 |
|---|---|
| 線性 | 一折一折，$x'$ 不連續 |
| Lagrange | $\sum_n x\left(t_n\right)\prod_{j\neq n}\frac{t-t_j}{t_n-t_j}$ |
| 多項式 | 解 $N\times N$ 矩陣；點多時次數高、劇烈振盪、計算量大 |
| Lowpass（sinc） | 只適用等間隔取樣 |
| B-spline | 點與點間用 $m$ 次多項式；cubic（$m=3$）使 $x, x', x''$ 連續；MATLAB `spline(x, y, xx)` |

### 實務問題

| 問題 | 解法 |
|---|---|
| 邊界點算不算極值 | (1) 不用邊界 (2) 邊界當極值 (3) 預測邊界外極值 (4) 距最近極值 $\leq d/2$ 不算、$> d/2$ 算（$d$＝極值平均間距） |
| 雜訊產生假極值 | 先用 pre-filter |

### 適用範圍

有趨勢的訊號（氣候、經濟、地質），或少數幾個振幅相差懸殊的弦波組合。

---

## 11. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| HHT 完成，第十一章結束 | 下一集起進入第十二章小波轉換（`TFW12.pdf`） |
| 第四次作業：實作 EMD | 作業不在筆記範圍 |
| B-spline 內插 | 第 30–32 集（播放清單最後三集）沒有再用到；講義 `TFW1.pdf` p. 39 列有 B-spline DWT，屬錄影未涵蓋的 DWT 章節 |

---

## 附：本集一句話總結

> **EMD 用 cubic B-spline 連出上下封包、減去其平均，反覆篩出滿足兩條件的 IMF，直到剩下最多一個極值的趨勢 $x_0\left(t\right)$；再以「過零點數 $/4B$」求各 IMF 的瞬時頻率。實作上要處理邊界點與雜訊假極值，而 HHT 最適合分析氣候、經濟、地質這類含有趨勢的訊號。**

---

## ⚠️ 待確認清單

1. [▶ 01:00](https://youtu.be/Ft6sWunb9cQ?t=60) 老師說 EMD「中文是經驗法則」，確切說法待回聽（之後被幻覺字幕蓋掉）。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/29-4 錄影逐字稿（whisper large-v3-turbo，51:47）與講義 `TFW11.pdf`、`TFW_Write6.pdf` 整理。*
