---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 27
lecture: 11/29-2（第十二週第二節）
date: 11/29
video: https://youtu.be/uD83G2xXS5g
notes: 講義 `TFW11.pdf`（XI. Hilbert Huang Transform）pp. 339, 343, 352, 355–356（筆跡檔 `TFW_Write6.pdf` pp. 339, 352, 355–356）；回顧 `TFW1.pdf` pp. 31–33
---

# 第 27 集 · 11/29-2：希爾伯特–黃轉換（HHT）導論——跳脫傅立葉架構、趨勢分析與上下封包拆解直覺 [▶ 影片](https://youtu.be/uD83G2xXS5g)

← 上一集：[26](26-tfa-applications-sampling-and-overview.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[28](28-hilbert-transform-and-imf.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 27 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（29:13，whisper large-v3-turbo）＋ 講義 `TFW11.pdf` pp. 339, 343, 352, 355–356、`TFW_Write6.pdf` pp. 339, 352, 355–356；回顧 `TFW1.pdf` pp. 31–33
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「史頻分析／視頻分析／視頻飛行／實體分析」，「傅立葉轉換」聽成「福利的轉換／伏地的轉換／副業轉換／副業團話／複裂轉發／復利的轉換／復利的存款／獨立中華」，「短時傅立葉轉換（STFT）」聽成「修代福利的嘴鋪／球胎伏地的轉換」，「韋格納分布（WDF）」聽成「維格拉分析／偉尼拉特互相」，「自相關（auto-correlation）」聽成「Otocore」，「壓縮感知（Compressive Sensing）」聽成「壓縮感是 Gamprace」，「傅立葉級數（Fourier series）」聽成「福利業性歷史／負業性」，「卷積（convolution）」聽成「卡布區」，「黃鍔院士」聽成「華華月子／懷孕是／懷念是／華岳寺／玩音師」，「希爾伯特–黃轉換（Hilbert-Huang Transform）」聽成「鐵門換存／黑洛华春风／黑洛華春風／一樣的換存放／heal的話的主控／天文完全／一額万春风」，「過零點（zero-crossing）」聽成「利落口氣／醫院口型」，「$\cos$ / cosine function」聽成「口菜單全／孔／口三」，「趨勢」聽成「去世／取識／局勢／曲子」，「多項式」聽成「多強勢／多小時／多前事」，「$\delta\left(f\right)$」聽成「$\Delta F$／dataif／dataF」，「拉普拉斯轉換（Laplace transform）」聽成「哪怕是存風／法律成功」，「上／下封包」聽成「上紅包／下紅包／三封包／沙佛包／三佛報／三國包／小公包」，「IMF」聽成「ILF／音頻」，「美國太空總署（NASA）」聽成「沒夠的太空中處／美國在工作室」。此外，板書停頓或下課靜音段（[▶ 11:09](https://youtu.be/uD83G2xXS5g?t=669)、[▶ 15:16](https://youtu.be/uD83G2xXS5g?t=916)、[▶ 16:58](https://youtu.be/uD83G2xXS5g?t=1018)、[▶ 27:46](https://youtu.be/uD83G2xXS5g?t=1666)）出現 whisper 常見靜音幻覺字幕（「法定人數不足」、「請不吝點讚 訂閱 轉發 打賞支持明鏡與點點欄目」、「字幕志願者 李宗盛」）。以下正文一律依講義與筆跡檔還原為正確術語，關鍵處另行標註。

> 本集正式進入第十一章 **希爾伯特–黃轉換（Hilbert-Huang Transform, HHT）** 的導論與核心直覺建立：老師先對比時頻分析五大家族，點出 HHT 是**唯一完全跳脫傅立葉轉換架構**的方法，並回顧如何以**過零點（zero-crossing）**求頻率；接著引出 HHT 的第二大優勢——擷取訊號的**趨勢（trend）**，透過推導 $t$ 與 $t^n$ 的傅立葉轉換 $\left(\frac{j}{2\pi}\right)^n \delta^{\left(n\right)}\left(f\right)$，說明傳統傅立葉分析為何難以分辨趨勢；隨後老師特意先跳到 Example 1，以「**上下封包求平均、逐層相減**」的直觀步驟完整拆解出高頻 $\text{IMF}_1$、低頻 $\text{IMF}_2$ 與線性趨勢 $x_0\left(t\right)$；最後以黃鍔院士的土木工程與 NASA 背景鼓勵跳脫框架思考，並在課間休息後回到本章首頁介紹 1998 年開山論文與核心文獻。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 為何 HHT 與眾不同：跳脫傅立葉轉換架構與過零點回顧](#1-為何-hht-與眾不同跳脫傅立葉轉換架構與過零點回顧)
  - [1.1 時頻分析五大家族對傅立葉轉換的依賴](#11-時頻分析五大家族對傅立葉轉換的依賴)
  - [1.2 不用傅立葉轉換如何算頻率？——過零點（Zero-Crossing）原理回顧](#12-不用傅立葉轉換如何算頻率過零點zero-crossing原理回顧)
- [2. HHT 的第二大優勢：擷取訊號的「趨勢（Trend）」](#2-hht-的第二大優勢擷取訊號的趨勢trend)
  - [2.1 什麼是趨勢？從氣溫變化到全球暖化的多尺度訊號](#21-什麼是趨勢從氣溫變化到全球暖化的多尺度訊號)
  - [2.2 講義範例訊號的三層結構（趨勢＋低頻＋高頻）](#22-講義範例訊號的三層結構趨勢低頻高頻)
- [3. 為何傅立葉轉換不適合分析趨勢？——t 與 t^n 的頻譜推導](#3-為何傅立葉轉換不適合分析趨勢t-與-tn-的頻譜推導)
  - [3.1 課堂推導：t 與 t^n 的傅立葉轉換](#31-課堂推導t-與-tn-的傅立葉轉換)
  - [3.2 物理盲點：δ(f) 與各階導數 δ^(n)(f) 在零頻難以區分](#32-物理盲點δf-與各階導數-δnf-在零頻難以區分)
- [4. HHT 核心拆解直覺：以上下封包平均逐層分離成分（Example 1）](#4-hht-核心拆解直覺以上下封包平均逐層分離成分example-1)
  - [4.1 第一層拆解：求上下封包平均並抽離高頻成分 IMF1](#41-第一層拆解求上下封包平均並抽離高頻成分-imf1)
  - [4.2 第二層拆解：對剩餘訊號重複操作，分離低頻成分 IMF2 與趨勢 x0(t)](#42-第二層拆解對剩餘訊號重複操作分離低頻成分-imf2-與趨勢-x0t)
  - [4.3 成果總結：全程零傅立葉轉換的訊號分解](#43-成果總結全程零傅立葉轉換的訊號分解)
- [5. 黃鍔院士的跨領域背景與研究方法啟發](#5-黃鍔院士的跨領域背景與研究方法啟發)
- [6. 課間休息與 Ch. XI 正式開場：開山年份與核心文獻](#6-課間休息與-ch-xi-正式開場開山年份與核心文獻)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW11.pdf` 少 $29$ 頁（課堂口頭報的舊版 **p. 326** 對應新版 `TFW11.pdf` **p. 355**）。此外，本集講解順序與講義編排不同：老師先以直觀範例（`TFW11.pdf` pp. 355–356）帶領建立 HHT 的核心物理直覺，下課休息後才回到 Ch. XI 封面與文獻頁（`TFW11.pdf` p. 339）正式展開章節。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 時頻分析五大家族回顧：為何唯獨 HHT 跳脫 FT 架構 | [▶ 00:00](https://youtu.be/uD83G2xXS5g?t=0) | `TFW1.pdf` pp. 31–32（回顧）；`TFW11.pdf` p. 343 |
| 過零點（Zero-Crossing）求頻率原理回顧 | [▶ 02:03](https://youtu.be/uD83G2xXS5g?t=123) | `TFW1.pdf` p. 33（回顧）；`TFW11.pdf` p. 352 |
| HHT 的第二大優點：訊號「趨勢（Trend）」與氣溫例子 | [▶ 04:07](https://youtu.be/uD83G2xXS5g?t=247) | `TFW11.pdf` pp. 343, 355, 361–362 |
| 為何 FT 不適合分析趨勢：$t$ 與 $t^n$ 的傅立葉轉換推導 | [▶ 10:00](https://youtu.be/uD83G2xXS5g?t=600) | `TFW_Write6.pdf` p. 355（板書紅字推導） |
| Example 1：以上下封包平均逐層拆解出 $\text{IMF}_1$、$\text{IMF}_2$ 與趨勢 $x_0\left(t\right)$ | [▶ 15:53](https://youtu.be/uD83G2xXS5g?t=953) | `TFW11.pdf` pp. 355–356；`TFW_Write6.pdf` pp. 355–356 |
| 黃鍔院士的土木工程／NASA 背景與跳脫框架的研究心法 | [▶ 23:54](https://youtu.be/uD83G2xXS5g?t=1434) | 口頭延伸（對照 `TFW11.pdf` p. 339） |
| 課間休息與 Ch. XI 標題頁、1998 年開山論文與核心文獻介紹 | [▶ 27:02](https://youtu.be/uD83G2xXS5g?t=1622) | `TFW11.pdf` p. 339 |

---

## 1. 為何 HHT 與眾不同：跳脫傅立葉轉換架構與過零點回顧

### 1.1 時頻分析五大家族對傅立葉轉換的依賴

[▶ 00:00](https://youtu.be/uD83G2xXS5g?t=0)

延續第 02 集的課程分類（`TFW1.pdf` pp. 31–32），時頻分析（time-frequency analysis, TFA）可歸納為五大類方法。然而仔細檢視其中前四類，幾乎都無法脫離**傅立葉轉換（Fourier transform, FT）**的架構：

1. **短時傅立葉轉換（Short-Time Fourier Transform, STFT）家族**：本質上是先將訊號乘上窗函數（window function），再做傅立葉轉換。
2. **韋格納分布（Wigner Distribution Function, WDF）家族**：先計算訊號的自相關函數（auto-correlation function），再對其做傅立葉轉換。
3. **時變基底展開／壓縮感知（Compressive Sensing）**[▶ 01:02](https://youtu.be/uD83G2xXS5g?t=62)：本質上是**傅立葉級數（Fourier series）的一般化**——比起傳統傅立葉級數（基底僅含頻率參數 $f_0$），它多加了兩個參數（時間中心位置 $t_0$ 與寬度 $\sigma$，見 `TFW1.pdf` p. 32 的 3-parameter atoms），骨子裡仍是傅立葉級數的延伸。
   > ⚠️ 逐字稿缺字：[▶ 01:02](https://youtu.be/uD83G2xXS5g?t=62) 原字幕誤記「多加了兩個參數，一個是那個寬度，一個是那個它的週期位置」，對照 `TFW1.pdf` p. 32 的 3-parameter atoms $\varphi_{t_0, f_0, \sigma}\left(t\right)$，應為「**中心位置**（$t_0$）與寬度（$\sigma$）」。
4. **小波轉換（Wavelet Transform）**[▶ 01:33](https://youtu.be/uD83G2xXS5g?t=93)：學期最後幾週即將介紹；但在實作計算卷積（convolution）時，依然常需要藉助傅立葉轉換的架構。
5. **希爾伯特–黃轉換（Hilbert-Huang Transform, HHT）**：由中央研究院**黃鍔（Norden E. Huang）**院士所提出，是上述五大家族中**唯一一個可以完全跳脫傅立葉轉換架構**的時頻分析方法（`TFW1.pdf` p. 31、`TFW11.pdf` p. 343）。

### 1.2 不用傅立葉轉換如何算頻率？——過零點（Zero-Crossing）原理回顧

[▶ 02:03](https://youtu.be/uD83G2xXS5g?t=123)

【課堂討論】老師詢問同學是否還記得第 02 集提過的關鍵問題：**既然完全不用傅立葉轉換，HHT 究竟是根據什麼來計算訊號的頻率？** 同學答對：**過零點（zero-crossing）**（老師點頭認可並記錄加分）。

**直觀原理**（`TFW1.pdf` p. 33、`TFW11.pdf` p. 352）：

- 以一個標準餘弦函數（cosine function）$\cos\!\left(2\pi f t\right)$ 為例，在**一個完整週期**（相位從 $0$ 走到 $2\pi$）之內，波形一定會穿越零軸 **2 次**（即具有 **2 個過零點**）。
- **必要前提**：只要我們能確保訊號的波形**圍繞著零軸上下對稱振盪**——也就是所有**局部極大值（local maxima）皆大於 $0$**，且所有**局部極小值（local minima）皆小於 $0$**——就不會出現「整個波峰波谷浮在零軸上方或沉在零軸下方而漏算週期」的情況。
- **由過零點換算頻率**：
  1. 統計一段時間區間內訊號經過零點的總次數 $N_{\text{zc}}$；
  2. 因為每 $1$ 個完整週期貢獻 $2$ 個過零點，所以該區間內的**週期個數**即為 $\dfrac{N_{\text{zc}}}{2}$；
  3. 再除以該時間區間的總長度，就得到單位時間內的週期數——也就是該處的**瞬時頻率（instantaneous frequency）**！

> 【講義補充】此直觀想法正是 `TFW11.pdf` p. 352（Step 9 Method 3）的公式：對第 $s$ 個本質模態函數（IMF）$c_s\left(t\right)$，在以 $t$ 為中心、寬度為 $2B$ 的區間 $\left[t - B,\, t + B\right]$ 內，其瞬時頻率可估計為
> $$F_s\left(t\right) = \frac{\text{the number of zero-crossings of } c_s\left(t\right) \text{ between } t - B \text{ and } t + B}{4B}$$
> （分母 $4B = 2 \times 2B$，即「除以 $2$ 得週期數，再除以區間長度 $2B$」）。HHT 完整的 9 步演算法與另外兩種求瞬時頻率的方法（Hilbert transform、STFT）將於下一集細講。

---

## 2. HHT 的第二大優勢：擷取訊號的「趨勢（Trend）」

### 2.1 什麼是趨勢？從氣溫變化到全球暖化的多尺度訊號

[▶ 04:07](https://youtu.be/uD83G2xXS5g?t=247)

老師強調，「完全跳脫傅立葉轉換」只是 HHT 的其中一個優點；HHT 還有另一個在工程與科學分析上極具價值的優點——**能夠把訊號的「趨勢（trend）」擷取出來**（`TFW11.pdf` pp. 343, 361–362）。

**什麼是趨勢？** [▶ 04:38](https://youtu.be/uD83G2xXS5g?t=278)

看一張上下劇烈振盪、但整體重心一路往右上爬升的波形圖（如 `TFW11.pdf` p. 355 上圖）：即使是一位完全沒學過訊號處理的人，也能一眼看出它包含兩種層次的變化——**短期內不斷來回振盪（週期性波動）**，但**長期而言數值隨著時間 $t$ 持續遞增**。這種緩慢、單調（或僅具極少轉折）的長期走向，就是訊號的**趨勢**。

【口頭】[▶ 05:40](https://youtu.be/uD83G2xXS5g?t=340) 老師舉了兩個極貼近生活的**氣溫變化**例子來說明自然界訊號普遍同時存在「週期成分＋趨勢」：

1. **季節尺度（7 月到隔年 1 月）**：
   - **長期趨勢**：從盛夏到隆冬，氣溫整體是**下降**的。
   - **短期振盪**：若把氣溫紀錄放大到以「天」觀察，依然呈現白天較熱、晚上較冷的規律來回振盪。
2. **氣候變遷尺度（近 50 年：西元 1968 年至今）**[▶ 06:41](https://youtu.be/uD83G2xXS5g?t=401)：
   - **長期趨勢**：受溫室效應與全球暖化影響，地球平均氣溫呈現**逐年緩慢上升**的趨勢。
   - **低頻週期成分（一年四季）**[▶ 08:28](https://youtu.be/uD83G2xXS5g?t=508)：每年循環一次；若以「天」為時間單位，其頻率約為：
     $$f_{\text{season}} = \frac{1}{365}\ \text{day}^{-1}$$
   - **高頻週期成分（日夜溫差）**[▶ 09:00](https://youtu.be/uD83G2xXS5g?t=540)：每天白天熱、晚上冷循環一次；以「天」為單位，其頻率為：
     $$f_{\text{day}} = 1\ \text{day}^{-1}$$

### 2.2 講義範例訊號的三層結構（趨勢＋低頻＋高頻）

[▶ 07:15](https://youtu.be/uD83G2xXS5g?t=435)

對應講義 `TFW11.pdf` p. 355（課堂報舊版 p. 326）與筆跡檔 `TFW_Write6.pdf` p. 355 的 Example 1：

$$
x\left(t\right) = \underbrace{0.2t}_{\text{trend（趨勢）}} + \underbrace{\cos\!\left(2\pi t\right)}_{\text{low freq.（低頻成分）}} + \underbrace{0.4\cos\!\left(10\pi t\right)}_{\text{high freq.（高頻成分）}}
$$

> ⚠️ 逐字稿缺字：[▶ 07:15](https://youtu.be/uD83G2xXS5g?t=435) 原字幕誤記「ST0.2T 加上孔 3.2T 加上孔 3.2T 加上孔 4T」，依講義 `TFW11.pdf` p. 355 與後文 [▶ 20:20](https://youtu.be/uD83G2xXS5g?t=1220)、[▶ 21:52](https://youtu.be/uD83G2xXS5g?t=1312) 核對為 $x\left(t\right) = 0.2t + \cos\!\left(2\pi t\right) + 0.4\cos\!\left(10\pi t\right)$。

將三個成分與上述氣溫模型一一對照：

| 訊號成分 | 數學項 | 頻率／型態 | 氣溫類比 |
|---|---|---|---|
| 趨勢（trend） | $0.2t$ | 一次多項式（線性成長） | 50 年全球暖化的緩慢升溫 |
| 相對低頻成分 | $\cos\!\left(2\pi t\right)$ | $f_1 = 1\text{ Hz}$（振幅 $1$） | 一年四季的冷暖循環 |
| 相對高頻成分 | $0.4\cos\!\left(10\pi t\right)$ | $f_2 = 5\text{ Hz}$（振幅 $0.4$） | 每日白天與夜晚的溫差 |

[▶ 09:30](https://youtu.be/uD83G2xXS5g?t=570) 一般而言，訊號的趨勢通常可以用**多項式（polynomial）**來近似描述：
- 若趨勢呈線性上升或下降 $\implies$ 用**一次多項式**（$a_1 t + a_0$）表示；
- 若趨勢呈拋物線狀彎曲 $\implies$ 用**二次多項式**（$a_2 t^2 + a_1 t + a_0$）表示；
- 更複雜的趨勢 $\implies$ 用一般 $n$ 次多項式 $\sum c_k t^k$ 表示。

對於 $\cos\!\left(2\pi t\right)$ 與 $0.4\cos\!\left(10\pi t\right)$ 這類週期成分，傳統傅立葉轉換非常擅長分析；**但傅立葉轉換適不適合拿來分析趨勢項 $t$ 或 $t^n$ 呢？**

---

## 3. 為何傅立葉轉換不適合分析趨勢？——$t$ 與 $t^n$ 的頻譜推導

### 3.1 課堂推導：$t$ 與 $t^n$ 的傅立葉轉換

[▶ 10:00](https://youtu.be/uD83G2xXS5g?t=600)

【課堂討論】老師拋出問題：**請問線性趨勢 $t$ 的傅立葉轉換等於多少？** 並提示同學從「常數 $1$ 的傅立葉轉換」出發去想兩者的關係。

- [▶ 10:39](https://youtu.be/uD83G2xXS5g?t=639) 第一位同學回答「$\dfrac{1}{s}$」——老師提醒同學答成**拉普拉斯轉換（Laplace transform）**了（註：常數 $1$ 的單邊 Laplace 轉換是 $\dfrac{1}{s}$，而 $t$ 的單邊 Laplace 轉換則是 $\dfrac{1}{s^2}$）。
  > ⚠️ 逐字稿缺字：[▶ 10:39](https://youtu.be/uD83G2xXS5g?t=639) 原字幕誤記「P 的法律成功是 SP821」，依語境與標準公式還原為「$t$ 的 Laplace transform 是 $\dfrac{1}{s^2}$」。

接下來逐步推導 **$t$ 的傅立葉轉換**（對應筆跡檔 `TFW_Write6.pdf` p. 355 頂端紅字板書）：

**Step 1：寫出常數 $1$ 的傅立葉轉換**（[▶ 11:09](https://youtu.be/uD83G2xXS5g?t=669)）

$$
\mathcal{F}\!\left\{1\right\} = \delta\left(f\right)
$$

**Step 2：運用傅立葉轉換的頻域微分性質（frequency differentiation property）**

> ⚠️ 逐字稿缺字：[▶ 11:09](https://youtu.be/uD83G2xXS5g?t=669)–[▶ 11:54](https://youtu.be/uD83G2xXS5g?t=714) 老師板書寫推導時，逐字稿因靜音出現幻覺字幕「法定人數不足」，隨後於 [▶ 11:54](https://youtu.be/uD83G2xXS5g?t=714) 明確講出結果「給 $\delta\left(f\right)$ 做微分，再乘上一個常數，是負的 $j 2\pi$ 分之一」（原字幕誤記為「負責的百分之一」），並與筆跡檔 `TFW_Write6.pdf` p. 355 紅字完全吻合。以下補齊中間微分步驟。

由傅立葉轉換定義：

$$
X\left(f\right) = \int_{-\infty}^{\infty} x\left(t\right) e^{-j 2\pi f t}\,dt
$$

兩邊對頻率 $f$ 微分一次：

$$
X'\left(f\right) = \frac{d}{df} \int_{-\infty}^{\infty} x\left(t\right) e^{-j 2\pi f t}\,dt = \int_{-\infty}^{\infty} \left(-j 2\pi t\right) x\left(t\right) e^{-j 2\pi f t}\,dt = -j 2\pi\,\mathcal{F}\!\left\{t\,x\left(t\right)\right\}
$$

移項除以 $-j 2\pi$（並利用 $-\dfrac{1}{j} = j$），得到「時域乘 $t$ $\iff$ 頻域微分再乘常數」的性質：

$$
\mathcal{F}\!\left\{t\,x\left(t\right)\right\} = -\frac{1}{j 2\pi} X'\left(f\right) = \frac{j}{2\pi} X'\left(f\right)
$$

**Step 3：代入 $x\left(t\right) = 1$ 與 $X\left(f\right) = \delta\left(f\right)$**（[▶ 11:54](https://youtu.be/uD83G2xXS5g?t=714)）

$$
t \xrightarrow{\text{FT}} -\frac{1}{j 2\pi}\delta'\left(f\right) = \frac{j}{2\pi}\delta'\left(f\right)
$$

**Step 4：一般化至 $n$ 次多項式趨勢 $t^n$**（[▶ 14:03](https://youtu.be/uD83G2xXS5g?t=843)）

將上述頻域微分性質重複套用 $n$ 次（對 $f$ 連續微分 $n$ 次，每次多出一個因子 $-j 2\pi$），即可得：

$$
t^n \xrightarrow{\text{FT}} \left(-\frac{1}{j 2\pi}\right)^n \delta^{\left(n\right)}\left(f\right) = \left(\frac{j}{2\pi}\right)^n \delta^{\left(n\right)}\left(f\right)
$$

也就是「一個常數乘上 $\delta\left(f\right)$ 的 $n$ 階導數 $\delta^{\left(n\right)}\left(f\right)$」。

### 3.2 物理盲點：$\delta\left(f\right)$ 與各階導數 $\delta^{\left(n\right)}\left(f\right)$ 在零頻難以區分

[▶ 13:01](https://youtu.be/uD83G2xXS5g?t=781)

算出結果之後，老師請大家思考一個致命問題：**在頻譜圖上，$\delta\left(f\right)$ 和 $\delta'\left(f\right)$（乃至於 $\delta''\left(f\right), \delta'''\left(f\right), \dots, \delta^{\left(n\right)}\left(f\right)$）容易分辨嗎？**

- $\delta\left(f\right)$（對應**常數直流項**）只在 $f = 0$ 處有極大能量，其餘頻率全為 $0$；
- $\delta'\left(f\right)$（對應**一次線性趨勢 $t$**）同樣只在 $f = 0$ 附近有極大能量，其餘頻率全為 $0$；
- $\delta^{\left(n\right)}\left(f\right)$（對應 **$n$ 次多項式趨勢 $t^n$**）[▶ 14:46](https://youtu.be/uD83G2xXS5g?t=886) 也全數擠在 $f = 0$ 附近有極大能量，其他地方全為 $0$！

因此，不論是在傳統傅立葉頻譜還是建立在傅立葉架構上的時頻圖中，只要看到「$f = 0$ 附近有特別大的能量」，我們**根本無法判斷**它究竟來自：
- 單純的常數偏移（DC，$\delta\left(f\right)$），
- 一次線性趨勢 $t$（$\delta'\left(f\right)$），
- 還是二次、三次甚至更高次的多項式趨勢 $t^n$（$\delta^{\left(n\right)}\left(f\right)$）。

**結論**[▶ 15:53](https://youtu.be/uD83G2xXS5g?t=953)：這正是傅立葉轉換架構的先天限制——它很擅長把不同頻率的週期振盪分開，卻**極不適合用來分析與辨識訊號的趨勢**。

---

## 4. HHT 核心拆解直覺：以上下封包平均逐層分離成分（Example 1）

[▶ 15:53](https://youtu.be/uD83G2xXS5g?t=953)

為了解決傳統傅立葉轉換無法分析趨勢的痛點，黃鍔院士提出了極為直觀的波形拆解思路。老師直接以講義 `TFW11.pdf` pp. 355–356（課堂報舊版 **p. 326**，`TFW_Write6.pdf` pp. 355–356）的 Example 1 實際示範整個過程：

$$
x\left(t\right) = 0.2t + \cos\!\left(2\pi t\right) + 0.4\cos\!\left(10\pi t\right), \qquad t \in \left[0, 10\right]
$$

### 4.1 第一層拆解：求上下封包平均並抽離高頻成分 $\text{IMF}_1$

[▶ 16:25](https://youtu.be/uD83G2xXS5g?t=985) 觀察 `TFW11.pdf` p. 355 的兩張圖（上圖為原訊號 $x\left(t\right)$，下圖為「After Step 6」）：

1. **找出並連接上封包與下封包**：
   - 把原訊號 $x\left(t\right)$ 的所有**局部極大值（local maxima / peaks）**平滑連接起來，形成**上封包（upper envelope）**——即 p. 355 下圖中的**綠色曲線**（講義以 $e_{\max}\left(t\right)$ 表示）。
   - 把原訊號 $x\left(t\right)$ 的所有**局部極小值（local minima / dips）**平滑連接起來，形成**下封包（lower envelope）**——即 p. 355 下圖中的**紅色曲線**（講義以 $e_{\min}\left(t\right)$ 表示）。
   - **關鍵觀察**[▶ 16:58](https://youtu.be/uD83G2xXS5g?t=1018)：畫出綠色的上封包與紅色的下封包後，原訊號上細碎的高頻鋸齒波動（即第三項 $0.4\cos\!\left(10\pi t\right)$）已經被「撫平」消失了，上下封包本身只剩下較緩慢的大波浪與上升走向。
2. **計算上下封包的平均值**[▶ 17:47](https://youtu.be/uD83G2xXS5g?t=1067)：
   - 將上封包與下封包逐點取平均（對應 `TFW_Write6.pdf` p. 355 右側紅字標註的**天藍色曲線 `sky blue`**）：
     $$
     z\left(t\right) = \frac{e_{\max}\left(t\right) + e_{\min}\left(t\right)}{2} = \frac{\text{上封包} + \text{下封包}}{2}
     $$
   - **關鍵觀察**[▶ 18:47](https://youtu.be/uD83G2xXS5g?t=1127)：這條天藍色平均值曲線 $z\left(t\right)$，剛好就非常接近原訊號中**「趨勢＋低頻成分」**之和：
     $$
     z\left(t\right) \approx 0.2t + \cos\!\left(2\pi t\right)
     $$
3. **原訊號減去平均值 $\implies$ 抽出第一個本質模態函數 $\text{IMF}_1$**[▶ 19:17](https://youtu.be/uD83G2xXS5g?t=1157)：
   - 用原訊號 $x\left(t\right)$ 扣掉這條上下封包平均值（`TFW_Write6.pdf` p. 356 紅字：`x(t) - sky blue = IMF1`）：
     $$
     \text{IMF}_1\left(t\right) \approx x\left(t\right) - z\left(t\right)
     $$
   - 觀察 `TFW11.pdf` p. 356 上圖 `IMF1`：扣完之後，留下來的幾乎就是原訊號中**相對高頻的成分**（[▶ 20:20](https://youtu.be/uD83G2xXS5g?t=1220)）：
     $$
     \text{IMF}_1\left(t\right) \approx 0.4\cos\!\left(10\pi t\right)
     $$
     它在 $t \in \left[0, 10\right]$ 內以振幅 $0.4$、頻率 $5\text{ Hz}$ 均勻地圍繞零軸上下振盪。

### 4.2 第二層拆解：對剩餘訊號重複操作，分離低頻成分 $\text{IMF}_2$ 與趨勢 $x_0\left(t\right)$

[▶ 20:20](https://youtu.be/uD83G2xXS5g?t=1220)

抽出最高頻的 $\text{IMF}_1$ 之後，如何把剩餘的「低頻成分」與「趨勢」繼續分開？

1. **觀察剩餘訊號**：把原訊號扣掉 $\text{IMF}_1$，剩下的就是方才的上下封包平均值 $z\left(t\right) \approx 0.2t + \cos\!\left(2\pi t\right)$——它具有 $1\text{ Hz}$ 的週期性振盪，同時整體隨時間線性往上爬升。
2. **對剩餘訊號再做一次上下封包與平均**[▶ 20:50](https://youtu.be/uD83G2xXS5g?t=1250)（對照 `TFW_Write6.pdf` p. 356 左側手繪示意圖）：
   - 把剩餘訊號的所有局部極大值連起來 $\implies$ 新的**上封包**幾乎是一條斜向上的直線（綠色）；
   - 把剩餘訊號的所有局部極小值連起來 $\implies$ 新的**下封包**同樣幾乎是一條斜向上的直線（紅色）；
   - 取新上、下封包的**平均值**（天藍色直線）[▶ 21:20](https://youtu.be/uD83G2xXS5g?t=1280) $\implies$ 這條平均值曲線剛好就是原訊號的**長期趨勢 $x_0\left(t\right)$**（`TFW11.pdf` p. 356 下圖）：
     $$
     x_0\left(t\right) \approx 0.2t
     $$
     （在 $t \in \left[0, 10\right]$ 上由 $0$ 線性上升至 $2$。）
3. **剩餘訊號減去趨勢 $\implies$ 抽出第二個本質模態函數 $\text{IMF}_2$**[▶ 21:52](https://youtu.be/uD83G2xXS5g?t=1312)：
   - 將剩餘訊號減去這條趨勢平均值，就得到第二個成分（`TFW11.pdf` p. 356 中圖 `IMF2`）：
     $$
     \text{IMF}_2\left(t\right) \approx \cos\!\left(2\pi t\right)
     $$
     它在 $t \in \left[0, 10\right]$ 內以振幅 $1$、頻率 $1\text{ Hz}$（共 $10$ 個完整週期）圍繞零軸上下振盪。

### 4.3 成果總結：全程零傅立葉轉換的訊號分解

[▶ 22:22](https://youtu.be/uD83G2xXS5g?t=1342)

回顧整個分解流程：
- 過去在訊號處理中，要把不同頻率成分拆開幾乎反射性地依賴傅立葉轉換；
- 但在這裡，**從頭到尾完全沒有用到任何一次傅立葉轉換**！我們所做的全部操作，就只是：
  $$\text{找局部極大／極小值} \;\longrightarrow\; \text{連出上／下封包} \;\longrightarrow\; \text{求封包平均值} \;\longrightarrow\; \text{相減並重複}$$
- 卻已經精準地把原訊號拆成三個物理意義分明的部分：
  $$
  x\left(t\right) = \underbrace{0.4\cos\!\left(10\pi t\right)}_{\text{IMF}_1\text{（高頻）}} + \underbrace{\cos\!\left(2\pi t\right)}_{\text{IMF}_2\text{（低頻）}} + \underbrace{0.2t}_{x_0\left(t\right)\text{（長期趨勢）}}
  $$
- [▶ 25:29](https://youtu.be/uD83G2xXS5g?t=1529) 而且一旦把各個振盪成分（IMF）獨立分離出來、使其各自圍繞零軸振盪後，接下來只要透過第 1.2 節回顧的**過零點（zero-crossing）**方法，就能直接算出每個成分的瞬時頻率——整套流程從分解到求頻率，真真正正**完全不依賴傅立葉轉換**！

> 【講義補充】上述「上下封包平均並反覆篩選（sifting）」的嚴謹演算法稱為**經驗模態分解（Empirical Mode Decomposition, EMD）**，其完整 8 步驟（包含每次抽離 IMF 時的內部迭代判準、B-spline 封包插值、邊界處理與雜訊處理）見 `TFW11.pdf` pp. 344–354 與附錄十四 pp. 363–370，本集先建立核心直覺，細節將於後續集數逐頁講解。

---

## 5. 黃鍔院士的跨領域背景與研究方法啟發

[▶ 23:54](https://youtu.be/uD83G2xXS5g?t=1434)

【口頭】講完 HHT 的核心直覺後，老師特別分享了一段非常發人深省的學術背景故事：

- **黃鍔院士並非電機或訊號處理出身**[▶ 24:24](https://youtu.be/uD83G2xXS5g?t=1464)：雖然 HHT 在訊號處理領域地位舉足輕重，但黃鍔院士原本主修的是**土木工程（civil engineering）**，後來在**美國太空總署（NASA）**工作。
- **為何非科班反而跳出了框架？**[▶ 24:54](https://youtu.be/uD83G2xXS5g?t=1494)
  - 傳統電機工程與訊號處理出身的學者，從大學到研究所對傅立葉轉換浸淫太深，一看到頻率分析就本能地套用傅立葉轉換，思路反而容易被既有工具制約。
  - 黃鍔院士對傅立葉轉換雖然有所了解，但並未受到電機領域既定套路的束縛；面對海洋波浪與非平穩數據時，他反倒能從最直觀的幾何觀點出發，構思出「靠上下封包平均拆解成分＋過零點求頻率」這套完全不用傅立葉轉換的方法。
- **給研究生的研究啟發**[▶ 26:00](https://youtu.be/uD83G2xXS5g?t=1560)：
  - 有時候在一個領域鑽研太久，腦袋容易被既有典範框住；反而是在剛接觸新領域、尚未受太多成見制約時，往往能迸發出突破性的新點子。
  - 做研究切忌看到全世界都在用某種主流方法就盲目照搬——那樣只是在「follow（跟風）」。對於眾人習以為常的方法，適時保持存疑與批判的角度，才有機會提出真正原創的想法（new idea）。

---

## 6. 課間休息與 Ch. XI 正式開場：開山年份與核心文獻

[▶ 27:02](https://youtu.be/uD83G2xXS5g?t=1622) 老師宣布下課休息 10 分鐘，讓同學繳交作業。

[▶ 28:16](https://youtu.be/uD83G2xXS5g?t=1696) 休息結束後重新開講，投影片切回講義 `TFW11.pdf` p. 339（Ch. XI 封面與文獻頁）：

- 再次強調 HHT 是時頻分析中唯一完全跳脫傅立葉轉換架構的方法，這與黃鍔院士原本非訊號處理科班（土木工程出身、任職於美國太空總署 NASA）的背景密切相關。
- **提出年份與經典文獻**（`TFW11.pdf` p. 339）[▶ 28:47](https://youtu.be/uD83G2xXS5g?t=1727)：
  - **西元 1998 年**提出 HHT，發表於英國皇家學會會刊：
    1. N. E. Huang, Z. Shen, S. R. Long, M. C. Wu, H. H. Shih, Q. Zheng, N. C. Yen, C. C. Tung, and H. H. Liu, *"The empirical mode decomposition and the Hilbert spectrum for nonlinear and non-stationary time series analysis,"* *Proc. R. Soc. Lond. A*, vol. 454, pp. 903–995, 1998.
  - **西元 2005 年**出版專書：
    2. N. E. Huang and S. Shen, *Hilbert-Huang Transform and Its Applications*, World Scientific, Singapore, 2005.
- 【口頭】老師提到黃鍔院士是他非常敬佩的學術前輩，鼓勵對 HHT 有興趣深入了解的同學直接閱讀上述兩篇經典文獻。（本集影片於 [▶ 29:13](https://youtu.be/uD83G2xXS5g?t=1753) 結束，下一集將接續講解 `TFW11.pdf` p. 340 起的 Hilbert Transform 定義、IMF 條件與完整 EMD 流程。）

> 【講義補充】`TFW11.pdf` p. 339 亦附有黃鍔院士生平簡介連結（課程網站 `黃鍔院士.pdf`），以及致謝 2007 年修課的趙逸群與王文阜兩位同學協助整理講義資料。

---

## 7. 一頁速查表

### HHT 兩大核心優勢與物理直覺

| 面向 | 核心內容 | 關鍵一步／物理意義 |
|---|---|---|
| 優勢一：跳脫 FT 架構 | 時頻分析五大家族中，唯獨 HHT 完全不需傅立葉轉換 | 拆出圍繞零軸振盪的 IMF 後，利用「每週期 $2$ 個過零點」直接算頻率：$F_s\left(t\right) = \dfrac{N_{\text{zc}}\!\left(\left[t-B, t+B\right]\right)}{4B}$ |
| 優勢二：擷取趨勢（Trend） | 可分離多項式型的長期趨勢與不同尺度的週期振盪 | 自然界訊號（如氣溫：50 年暖化趨勢＋四季低頻＋日夜高頻）普遍含趨勢項 |
| 傳統 FT 的趨勢盲點 | $\mathcal{F}\!\left\{1\right\} = \delta\left(f\right)$，由頻域微分性質得 $\mathcal{F}\!\left\{t\right\} = \dfrac{j}{2\pi}\delta'\left(f\right)$、$\mathcal{F}\!\left\{t^n\right\} = \left(\dfrac{j}{2\pi}\right)^n \delta^{\left(n\right)}\left(f\right)$ | $\delta\left(f\right)$、$\delta'\left(f\right)$、…、$\delta^{\left(n\right)}\left(f\right)$ 全都只集中在 $f = 0$ 附近，在頻譜上無法分辨常數、一次趨勢或高次趨勢 |

### 上下封包逐層拆解直覺（Example 1：`TFW11.pdf` pp. 355–356）

對象訊號：$x\left(t\right) = 0.2t + \cos\!\left(2\pi t\right) + 0.4\cos\!\left(10\pi t\right)$

| 步驟 | 操作 | 得到的結果 | 對應物理成分 |
|---|---|---|---|
| 第 1 層封包平均 | 連 $x\left(t\right)$ 的局部極大值（上封包 $e_{\max}$）與局部極小值（下封包 $e_{\min}$），取平均 $z_1 = \dfrac{e_{\max} + e_{\min}}{2}$ | 天藍色曲線 $z_1\left(t\right) \approx 0.2t + \cos\!\left(2\pi t\right)$ | 濾除最高頻後的「趨勢＋低頻」 |
| 抽離 $\text{IMF}_1$ | $x\left(t\right) - z_1\left(t\right)$ | $\text{IMF}_1\left(t\right) \approx 0.4\cos\!\left(10\pi t\right)$ | 高頻振盪成分（$5\text{ Hz}$） |
| 第 2 層封包平均 | 對剩餘訊號 $z_1\left(t\right)$ 再連上、下封包（近斜直線）並取平均 $z_2\left(t\right)$ | $x_0\left(t\right) \approx 0.2t$ | 長期線性趨勢（Trend） |
| 抽離 $\text{IMF}_2$ | $z_1\left(t\right) - x_0\left(t\right)$ | $\text{IMF}_2\left(t\right) \approx \cos\!\left(2\pi t\right)$ | 低頻振盪成分（$1\text{ Hz}$） |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 過零點求頻率與「局部極大值 $>0$、局部極小值 $<0$」條件 | 下一集（Ch. XI 11-A～11-C，`TFW11.pdf` pp. 340–352）：正式定義 **Hilbert Transform**、**本質模態函數（IMF）** 兩大嚴格條件與完整 9 步 **EMD／HHT 演算法** |
| 上下封包的平滑連接（綠線／紅線） | 後續 Ch. XI（`TFW11.pdf` pp. 346, 353–354 及附錄十四 pp. 363–370）：以 **Cubic B-Spline** 插值連接極值點，並處理邊界效應與雜訊問題 |
| Example 1 三層拆解與多尺度訊號應用 | 後續 Ch. XI（`TFW11.pdf` pp. 357–362）：更複雜真實訊號（Example 2 hum signal 拆出 12 層 IMF）以及 HHT 與 STFT 的適用領域比較（氣候、經濟、地質 vs. 聲學、音樂） |

---

## 附：本集一句話總結

> **希爾伯特–黃轉換（HHT）是時頻分析中唯一完全跳脫傅立葉轉換架構的方法：因為多項式趨勢 $t^n$ 的傅立葉轉換全擠在零頻 $\delta^{\left(n\right)}\left(f\right)$ 而難以分辨，HHT 改以「上下封包取平均並逐層相減」直接將訊號拆成高頻、低頻 IMF 與長期趨勢，再靠過零點即可求得各成分頻率。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/29-2 錄影逐字稿（whisper large-v3-turbo，29:13）與講義 `TFW11.pdf`、`TFW_Write6.pdf`、`TFW1.pdf` 整理。*
