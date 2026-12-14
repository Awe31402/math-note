---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 28
lecture: 11/29-3（第十二週第三節）
date: 11/29
video: https://youtu.be/Lhcuy-ukZG8
notes: 講義 `TFW11.pdf`（XI. Hilbert Huang Transform）11-A、11-B pp. 340–344（筆跡檔 `TFW_Write6.pdf` pp. 340–344）
---

# 第 28 集 · 11/29-3：希爾伯特轉換求瞬時頻率的極限與本質模態函數（IMF） [▶ 影片](https://youtu.be/Lhcuy-ukZG8)

← 上一集：[27](27-hilbert-huang-transform.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[29](29-emd-procedure-and-hht-practical-issues.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 28 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（45:24，whisper large-v3-turbo）＋ 講義 `TFW11.pdf` pp. 340–344、`TFW_Write6.pdf` pp. 340–344
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「希爾伯特轉換（Hilbert transform）」聽成「Herman寸锋／HUBA存货／Heber转风／Hibon成功／天本春风／其乐存放／希尔巴尘封」，「希爾伯特–黃轉換（HHT）」聽成「Hever1寸凤／第二个八旋风」，「傅立葉轉換」聽成「複裂轉換／伏地的转化／群排孤立的成分」，「反傅立葉轉換」聽成「螢幕式複裂轉換」，「解析訊號（analytic signal）」聽成「LVD格子格／L-LitibSync」，「單邊帶（single sideband）」聽成「Single Band／SIGLOSAIDBAN」，「頻譜」聽成「屁股／平均」，「頻寬」聽成「平均／題目」，「邊緣偵測（edge detection）」聽成「Edge Detection／病原政策」，「奇對稱」聽成「击对称／up对称」，「瞬時頻率（instantaneous frequency）」聽成「顺时比喻／孙子比率／顺势频率／损失平均」，「$\arctan$」聽成「Archipage」，「$\theta$」聽成「信塔／心态」，「$\cos$ / $\sin$ function」聽成「Cosan-Fansion／San-Fansion／口塞翻寻／赛班旭」，「韋格納分布」聽成「维格拉根部／伟格拉分布」，「短時傅立葉轉換」聽成「修太弗里的尘封」，「複數」聽成「付出／复苏」，「黃鍔院士」聽成「王院士／华英词／马云时／華月四」，「本質模態函數（Intrinsic Mode Function, IMF）」聽成「取习可控的翻寻／IF／IAF／RNF／I-NF／爱恶恶／安慰」，「振幅」聽成「政府」，「常數」聽成「阐述／禪述」，「局部極大值／極小值（local maxima / minima）」聽成「LocoMesma／Loco Vita／local mismatch」，「極值（extremes）」聽成「义区／一群／乙群」，「過零點（zero-crossing）」聽成「一六口型／尼龙口气／利隆口型／第二国际」，「上／下封包」聽成「三峰猫／三项火包／三福报／下宝报／撒风帽」，「Chirp」聽成「Chimp／求个凡群」，「三角波」聽成「三小波」，「方波」聽成「翻波」，「心電圖」聽成「行业读」。另外板書段落（[▶ 02:54](https://youtu.be/Lhcuy-ukZG8?t=174)、[▶ 13:46](https://youtu.be/Lhcuy-ukZG8?t=826)、[▶ 19:28](https://youtu.be/Lhcuy-ukZG8?t=1168)–[▶ 21:28](https://youtu.be/Lhcuy-ukZG8?t=1288)、[▶ 35:05](https://youtu.be/Lhcuy-ukZG8?t=2105)、[▶ 40:41](https://youtu.be/Lhcuy-ukZG8?t=2441)–[▶ 41:41](https://youtu.be/Lhcuy-ukZG8?t=2501)）出現 whisper 靜音幻覺字幕（「請不吝點讚 訂閱 轉發 打賞支持明鏡與點點欄目」、「字幕志願者 李宗盛」、「優優獨播劇場」、「感謝觀看」），這些段落的板書推導依筆跡檔補回並另行標註。

> 本集接續第十一章，先把 HHT 的「前身」——**希爾伯特轉換（Hilbert transform）**——講清楚：從頻域乘上 $-j\,\mathrm{sgn}\left(f\right)$ 的定義出發，推導它的三大應用（**解析訊號／單邊帶**、**邊緣偵測**、**計算瞬時頻率**），並以 $\cos$、$\sin$ 兩例驗證 $\frac{1}{2\pi}\frac{d\theta}{dt}$ 確實得到正確頻率；接著指出它的四個限制，尤其以 $\cos\left(2\pi f_1 t\right) + \cos\left(2\pi f_2 t\right)$ 推導出只會得到平均頻率 $\frac{f_1+f_2}{2}$ 的缺陷，由此引出 HHT「**先拆成多個單一成分＋趨勢，再逐一求瞬時頻率**」的基本精神；最後正式定義 **本質模態函數（Intrinsic Mode Function, IMF）**——振幅與頻率都可隨時間變化的「廣義弦波」，並用 chirp、三角波、方波、心電圖等例子練習判斷是否為 IMF。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 希爾伯特轉換的定義與第一個應用：解析訊號與單邊帶](#1-希爾伯特轉換的定義與第一個應用解析訊號與單邊帶)
  - [1.1 定義](#11-定義)
  - [1.2 解析訊號：正頻率加倍、負頻率歸零](#12-解析訊號正頻率加倍負頻率歸零)
  - [1.3 單邊帶在取樣與通訊上的意義](#13-單邊帶在取樣與通訊上的意義)
- [2. 第二個應用：邊緣偵測](#2-第二個應用邊緣偵測)
- [3. 第三個應用：用希爾伯特轉換計算瞬時頻率](#3-第三個應用用希爾伯特轉換計算瞬時頻率)
  - [3.1 方法](#31-方法)
  - [3.2 例一：cos 的希爾伯特轉換是 sin](#32-例一cos-的希爾伯特轉換是-sin)
  - [3.3 例二：sin 的希爾伯特轉換是 −cos](#33-例二sin-的希爾伯特轉換是-cos)
- [4. 希爾伯特轉換求瞬時頻率的限制](#4-希爾伯特轉換求瞬時頻率的限制)
  - [4.1 複數訊號與非弦波訊號](#41-複數訊號與非弦波訊號)
  - [4.2 多成分訊號：只算得出平均頻率](#42-多成分訊號只算得出平均頻率)
- [5. HHT 的基本精神：先分解、再求瞬時頻率](#5-hht-的基本精神先分解再求瞬時頻率)
- [6. 本質模態函數（IMF）](#6-本質模態函數imf)
  - [6.1 IMF 是弦波的一般化](#61-imf-是弦波的一般化)
  - [6.2 條件一：極值數與過零點數相等或差一](#62-條件一極值數與過零點數相等或差一)
  - [6.3 條件二：上下封包的平均接近零](#63-條件二上下封包的平均接近零)
- [7. 練習：哪些訊號是 IMF？](#7-練習哪些訊號是-imf)
  - [7.1 第一組：chirp、三角波、極值跨過零軸的訊號](#71-第一組chirp三角波極值跨過零軸的訊號)
  - [7.2 第二組：方波、極小值大於零的訊號、心電圖](#72-第二組方波極小值大於零的訊號心電圖)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：與第 27 集相同，錄影年份的舊版講義頁碼比現行新版 `TFW11.pdf` 少 $29$ 頁（課堂口頭報的舊版 **p. 315** 對應新版 `TFW11.pdf` **p. 344**）。下表一律以新版頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 希爾伯特轉換的定義；解析訊號與單邊帶 | [▶ 00:00](https://youtu.be/Lhcuy-ukZG8?t=0) | `TFW11.pdf` pp. 340–341 |
| 邊緣偵測（奇對稱濾波器） | [▶ 06:31](https://youtu.be/Lhcuy-ukZG8?t=391) | `TFW11.pdf` p. 341 |
| 用希爾伯特轉換求瞬時頻率；$\cos$、$\sin$ 兩例 | [▶ 07:35](https://youtu.be/Lhcuy-ukZG8?t=455) | `TFW11.pdf` p. 341；`TFW_Write6.pdf` p. 341 |
| 限制：複數、非弦波、多成分（只得平均頻率） | [▶ 15:24](https://youtu.be/Lhcuy-ukZG8?t=924) | `TFW11.pdf` p. 342；`TFW_Write6.pdf` p. 342 |
| HHT 的基本精神：先分解、再求瞬時頻率 | [▶ 23:31](https://youtu.be/Lhcuy-ukZG8?t=1411) | `TFW11.pdf` p. 343 |
| IMF 的定義與兩個條件 | [▶ 26:08](https://youtu.be/Lhcuy-ukZG8?t=1568) | `TFW11.pdf` p. 344；`TFW_Write6.pdf` p. 344 |
| 練習判斷 IMF（chirp、三角波、方波、心電圖） | [▶ 36:44](https://youtu.be/Lhcuy-ukZG8?t=2204) | 板書（`TFW_Write6.pdf` p. 344 只有 chirp 一例） |

---

## 1. 希爾伯特轉換的定義與第一個應用：解析訊號與單邊帶

### 1.1 定義

【講義補充】本集錄影從解析訊號的推導中間開始，定義本身沒錄到。講義 `TFW11.pdf` p. 340 的定義如下：

$$x_H\left(t\right) = \frac{1}{\pi}\int_{-\infty}^{\infty} \frac{x\left(\tau\right)}{t-\tau}\, d\tau$$

或等價地在頻域寫成

$$x_H\left(t\right) = \mathrm{IFT}\left\{ \mathrm{FT}\left[x\left(t\right)\right] H\left(f\right) \right\}, \qquad H\left(f\right) = \begin{cases} -j, & f > 0 \\ j, & f < 0 \end{cases} = -j\,\mathrm{sgn}\left(f\right)$$

也就是說，希爾伯特轉換是一個**濾波器**：振幅不變，正頻率相位移 $-90^\circ$，負頻率相位移 $+90^\circ$。

[▶ 00:30](https://youtu.be/Lhcuy-ukZG8?t=30) 老師說明：HHT 的理論基礎就是從希爾伯特轉換衍生出來的，所以要先把希爾伯特轉換講清楚。

### 1.2 解析訊號：正頻率加倍、負頻率歸零

[▶ 00:00](https://youtu.be/Lhcuy-ukZG8?t=0) 希爾伯特轉換最常見的用途是產生**解析訊號（analytic signal）**（`TFW11.pdf` p. 341）：

$$x_a\left(t\right) = x\left(t\right) + j\,x_H\left(t\right)$$

即原訊號放在**實部**，它的希爾伯特轉換放在**虛部**。

**實作步驟**（老師口述）：

1. 對 $x\left(t\right)$ 做傅立葉轉換，得 $X\left(f\right)$；
2. 頻率 $f > 0$ 的部分乘以 $2$，頻率 $f < 0$ 的部分乘以 $0$；
3. 再做反傅立葉轉換，就得到 $x_a\left(t\right)$。

**推導**（[▶ 03:24](https://youtu.be/Lhcuy-ukZG8?t=204)，前段板書被 whisper 幻覺字幕蓋掉，依講義補完）：

對 $x_a\left(t\right)$ 取傅立葉轉換，利用線性：

$$X_a\left(f\right) = X\left(f\right) + j\,X_H\left(f\right) = X\left(f\right) + j\,H\left(f\right) X\left(f\right) = \left[1 + j\,H\left(f\right)\right] X\left(f\right)$$

分兩段代入 $H\left(f\right)$：

- $f > 0$：$1 + j\cdot\left(-j\right) = 1 + 1 = 2$；
- $f < 0$：$1 + j\cdot j = 1 - 1 = 0$。

所以

$$X_a\left(f\right) = \begin{cases} 2X\left(f\right), & f > 0 \\ 0, & f < 0 \end{cases}$$

[▶ 04:24](https://youtu.be/Lhcuy-ukZG8?t=264) 結論：解析訊號的頻譜，在正頻率是原本的兩倍，在負頻率是零。

【課堂討論】[▶ 01:02](https://youtu.be/Lhcuy-ukZG8?t=62) 老師問：解析訊號的頻譜和原本的頻譜有什麼差異？同學答：**單邊帶（single sideband, SSB）**。老師認可（並登記加分）。

### 1.3 單邊帶在取樣與通訊上的意義

[▶ 04:56](https://youtu.be/Lhcuy-ukZG8?t=296) 單邊帶訊號在通訊上很重要：

- **取樣**：上週（第 26 集回顧）講過用時頻分析減少取樣點數。這裡也一樣——把負頻率砍掉後，訊號的頻寬變成一半，需要的取樣點數也可以跟著減少。
- **傳輸**：頻寬砍掉一半後要怎麼還原？[▶ 05:28](https://youtu.be/Lhcuy-ukZG8?t=328) 若 $x\left(t\right)$ 是**實數訊號**，它的頻譜共軛對稱：

  $$X\left(-f\right) = X^*\left(f\right)$$

  所以只要知道正頻率，負頻率就能算出來。因此傳輸時只要傳其中一半的頻譜即可。

【口頭】[▶ 06:31](https://youtu.be/Lhcuy-ukZG8?t=391) 解析訊號／單邊帶在《信號與系統》和通訊原理的課本都會出現。

---

## 2. 第二個應用：邊緣偵測

[▶ 06:31](https://youtu.be/Lhcuy-ukZG8?t=391) 希爾伯特轉換也可以做**邊緣偵測（edge detection）**（`TFW11.pdf` p. 341），這個應用比較少人知道。老師說他在另一門課裡講過。

> ⚠️ 待確認：逐字稿說「在我的另外一個課，數據信號主義當中」，推測是老師開的數位訊號處理或影像處理相關課程，確切課名聽不清。

**原因**：希爾伯特轉換的脈衝響應是**奇對稱（odd symmetric）**的（`TFW_Write6.pdf` p. 341 紅字）：

$$h\left(t\right) = -h\left(-t\right)$$

【講義補充】由 $x_H = \frac{1}{\pi}\int \frac{x\left(\tau\right)}{t-\tau}d\tau$ 可看出 $x_H = x * h$，其中 $h\left(t\right) = \frac{1}{\pi t}$，的確滿足 $h\left(-t\right) = -h\left(t\right)$。

[▶ 07:04](https://youtu.be/Lhcuy-ukZG8?t=424) 【口頭】幾乎**所有奇對稱的濾波器**（一邊是正、一邊是負）都可以拿來當邊緣偵測的濾波器，希爾伯特轉換只是其中之一。

> 以下**不是逐字稿內容**，是依「奇對稱濾波器」推論的直覺：奇對稱濾波器在左右兩邊以相反符號加權，對平坦區域的輸出會互相抵消接近 $0$；遇到數值突然跳變的邊緣時，左右兩邊不再抵消，輸出就變大——所以能標出邊緣。

---

## 3. 第三個應用：用希爾伯特轉換計算瞬時頻率

### 3.1 方法

[▶ 07:35](https://youtu.be/Lhcuy-ukZG8?t=455) 老師強調：解析訊號和邊緣偵測其實是**後來**才發展出來的應用。希爾伯特轉換在 **20 世紀初**就被提出，它**最早的用途是計算訊號的瞬時頻率（instantaneous frequency）**。

[▶ 08:05](https://youtu.be/Lhcuy-ukZG8?t=485) 方法（`TFW11.pdf` p. 341）：

1. 先算出 $x\left(t\right)$ 的希爾伯特轉換 $x_H\left(t\right)$；
2. 取反正切，得到相位

   $$\theta = \tan^{-1}\frac{x_H\left(t\right)}{x\left(t\right)}$$

3. 對 $\theta$ 微分，再除以 $2\pi$：

   $$\text{instantaneous frequency} = \frac{1}{2\pi}\frac{d\theta}{dt}$$

> 直覺：$x$ 與 $x_H$ 剛好是解析訊號 $x_a = x + jx_H$ 的實部和虛部，所以 $\theta$ 就是解析訊號的**相位角**。相位對時間的變化率除以 $2\pi$，就是「每秒轉幾圈」，也就是頻率。

### 3.2 例一：cos 的希爾伯特轉換是 sin

[▶ 09:07](https://youtu.be/Lhcuy-ukZG8?t=547) 先求 $\cos\left(2\pi ft\right)$ 的希爾伯特轉換（`TFW_Write6.pdf` p. 341 紅字）。

**Step 1：寫成指數形式。**

$$\cos\left(2\pi ft\right) = \frac{1}{2}e^{j2\pi ft} + \frac{1}{2}e^{-j2\pi ft}$$

頻譜在 $+f$ 和 $-f$ 各有一根高度 $\frac{1}{2}$ 的脈衝。

**Step 2：乘上 $H\left(f\right)$。** 正頻率乘 $-j$，負頻率乘 $j$：

$$x_H\left(t\right) = -\frac{j}{2}e^{j2\pi ft} + \frac{j}{2}e^{-j2\pi ft}$$

**Step 3：認出這是 $\sin$。** 因為

$$\sin\left(2\pi ft\right) = \frac{e^{j2\pi ft} - e^{-j2\pi ft}}{2j} = -\frac{j}{2}e^{j2\pi ft} + \frac{j}{2}e^{-j2\pi ft}$$

（利用 $\frac{1}{j} = -j$），兩者完全相同，所以

$$\cos\left(2\pi ft\right) \xrightarrow{\text{Hilbert}} \sin\left(2\pi ft\right)$$

**Step 4：求瞬時頻率。** [▶ 11:17](https://youtu.be/Lhcuy-ukZG8?t=677)

$$\theta = \tan^{-1}\frac{\sin\left(2\pi ft\right)}{\cos\left(2\pi ft\right)} = \tan^{-1}\left(\tan\left(2\pi ft\right)\right) = 2\pi ft$$

$$\frac{1}{2\pi}\frac{d\theta}{dt} = \frac{1}{2\pi}\cdot 2\pi f = f$$

剛好就是正確的頻率 $f$。

> 【講義補充】`TFW_Write6.pdf` p. 341 紅字註明，$\tan^{-1}\left(\tan\left(2\pi ft\right)\right)$ 嚴格來說是 $2\pi ft + n\pi$（$n$ 為整數），因為 $\tan$ 的週期是 $\pi$。常數 $n\pi$ 微分後消失，不影響頻率。這也就是 4.1 節第 (4) 點「$\theta$ 有多重解」的來源。

### 3.3 例二：sin 的希爾伯特轉換是 −cos

[▶ 10:10](https://youtu.be/Lhcuy-ukZG8?t=610) 同理，

$$\sin\left(2\pi ft\right) = -\frac{j}{2}e^{j2\pi ft} + \frac{j}{2}e^{-j2\pi ft}$$

乘上 $H\left(f\right)$：

- 正頻率：$\left(-j\right)\cdot\left(-\frac{j}{2}\right) = \frac{j^2}{2} = -\frac{1}{2}$；
- 負頻率：$\left(j\right)\cdot\left(\frac{j}{2}\right) = \frac{j^2}{2} = -\frac{1}{2}$。

兩邊都變成 $-\frac{1}{2}$，所以

$$\sin\left(2\pi ft\right) \xrightarrow{\text{Hilbert}} -\frac{1}{2}e^{j2\pi ft} - \frac{1}{2}e^{-j2\pi ft} = -\cos\left(2\pi ft\right)$$

[▶ 12:23](https://youtu.be/Lhcuy-ukZG8?t=743) 求相位（`TFW_Write6.pdf` p. 341 紅字）：

$$\theta = \tan^{-1}\frac{-\cos\left(2\pi ft\right)}{\sin\left(2\pi ft\right)} = \tan^{-1}\left(-\cot\left(2\pi ft\right)\right)$$

利用三角恆等式 $-\cot\alpha = \tan\left(\alpha + \frac{\pi}{2}\right)$：

$$\theta = \tan^{-1}\left(\tan\left(2\pi ft + \frac{\pi}{2}\right)\right) = 2\pi ft + \frac{\pi}{2}$$

[▶ 14:16](https://youtu.be/Lhcuy-ukZG8?t=856) 老師用圖解釋：$-\cot$ 的圖形剛好是 $\tan$ 的圖形**平移了 $90^\circ$（$\frac{\pi}{2}$）**。

$$\frac{1}{2\pi}\frac{d\theta}{dt} = \frac{1}{2\pi}\cdot 2\pi f = f$$

[▶ 14:47](https://youtu.be/Lhcuy-ukZG8?t=887) 常數 $\frac{\pi}{2}$ 微分是 $0$，結果仍然是正確的 $f$。兩個例子都很完美。

---

## 4. 希爾伯特轉換求瞬時頻率的限制

[▶ 15:24](https://youtu.be/Lhcuy-ukZG8?t=924) 既然希爾伯特轉換對上面兩例都很完美，為什麼前面還需要 STFT 或 WDF 來算瞬時頻率？因為它有限制。講義（`TFW11.pdf` p. 342）的結論：

> 這個方法**只適合單一成分的 $\cos$、$\sin$ 函數**。

不適合：(1) 複數函數；(2) 不像弦波的函數；(3) 多成分訊號。另外 (4) $\theta$ 有多重解。

### 4.1 複數訊號與非弦波訊號

**(1) 複數訊號** [▶ 15:54](https://youtu.be/Lhcuy-ukZG8?t=954)：若 $x\left(t\right)$ 是複數，則 $\frac{x_H\left(t\right)}{x\left(t\right)}$ 也是複數，取 $\tan^{-1}$ 後 $\theta$ 是複數，算出來的瞬時頻率也是複數。瞬時頻率應該是實數，複數的瞬時頻率**沒有物理意義**。

**(2) 非弦波訊號** [▶ 16:57](https://youtu.be/Lhcuy-ukZG8?t=1017)：上面的例子都是 $\sin$、$\cos$。它們之所以準，是因為做完希爾伯特轉換**剛好變成彼此**。如果是其他函數（例如老師口頭舉的各種形狀的函數），用這個方法算出的瞬時頻率就不一定準。

**(4) $\theta$ 的多重解**：【講義補充】`TFW11.pdf` p. 342 列出，課堂沒有展開。即 3.2 節提到的 $\tan^{-1}$ 只能決定到 $n\pi$ 的倍數。

### 4.2 多成分訊號：只算得出平均頻率

[▶ 17:28](https://youtu.be/Lhcuy-ukZG8?t=1048) 前面都只有**單一成分（single component）**。如果訊號有兩個成分：

$$x\left(t\right) = \cos\left(2\pi f_1 t\right) + \cos\left(2\pi f_2 t\right)$$

正確答案應該是**兩個**瞬時頻率 $f_1$ 和 $f_2$。用 STFT 或 WDF，都能把 $f_1$、$f_2$ 分辨出來。用希爾伯特轉換呢？

**Step 1：希爾伯特轉換。** 由線性和 3.2 節的結果：

$$x_H\left(t\right) = \sin\left(2\pi f_1 t\right) + \sin\left(2\pi f_2 t\right)$$

**Step 2：和差化積。** 板書這段被 whisper 幻覺字幕蓋掉（[▶ 19:28](https://youtu.be/Lhcuy-ukZG8?t=1168)–[▶ 21:28](https://youtu.be/Lhcuy-ukZG8?t=1288)），依 `TFW_Write6.pdf` p. 342 紅字補回。令

$$\alpha = \pi\left(f_1 + f_2\right)t, \qquad \beta = \pi\left(f_1 - f_2\right)t$$

則 $\alpha + \beta = 2\pi f_1 t$，$\alpha - \beta = 2\pi f_2 t$。利用

$$\sin\left(\alpha+\beta\right) + \sin\left(\alpha-\beta\right) = 2\sin\alpha\cos\beta$$

$$\cos\left(\alpha+\beta\right) + \cos\left(\alpha-\beta\right) = 2\cos\alpha\cos\beta$$

**Step 3：求 $\theta$。**

$$\theta = \tan^{-1}\frac{\sin\left(2\pi f_1 t\right) + \sin\left(2\pi f_2 t\right)}{\cos\left(2\pi f_1 t\right) + \cos\left(2\pi f_2 t\right)} = \tan^{-1}\frac{2\sin\left(\pi\left(f_1+f_2\right)t\right)\cos\left(\pi\left(f_1-f_2\right)t\right)}{2\cos\left(\pi\left(f_1+f_2\right)t\right)\cos\left(\pi\left(f_1-f_2\right)t\right)}$$

分子分母的 $2\cos\left(\pi\left(f_1-f_2\right)t\right)$ 約掉：

$$\theta = \tan^{-1}\left(\tan\left(\pi\left(f_1+f_2\right)t\right)\right) = \pi\left(f_1+f_2\right)t$$

**Step 4：微分。** [▶ 21:58](https://youtu.be/Lhcuy-ukZG8?t=1318)

$$\frac{1}{2\pi}\frac{d\theta}{dt} = \frac{1}{2\pi}\cdot\pi\left(f_1+f_2\right) = \frac{f_1+f_2}{2}$$

[▶ 22:28](https://youtu.be/Lhcuy-ukZG8?t=1348) 結論：算出來的瞬時頻率是 $f_1$ 和 $f_2$ 的**平均**。希爾伯特轉換**永遠只會算出一個瞬時頻率**，沒辦法算出兩個以上，所以無法真實反映訊號的頻率成分在哪裡。

---

## 5. HHT 的基本精神：先分解、再求瞬時頻率

[▶ 23:31](https://youtu.be/Lhcuy-ukZG8?t=1411) 黃鍔院士提出 HHT，原本的定位就是**希爾伯特轉換的改良**——要解決它在兩個以上成分時算不準瞬時頻率的問題。

[▶ 24:04](https://youtu.be/Lhcuy-ukZG8?t=1444) 想法很直接：既然多成分算不準，就**先把訊號分解**成多個成分。以第 27 集的 Example 1 為例，把訊號拆成「趨勢＋低頻成分＋高頻成分」。拆完以後，每個成分都只有**單一頻率成分**，再對每個成分個別求瞬時頻率就行了。

講義 `TFW11.pdf` p. 343 整理成三句：

1. 先把訊號分成多個 **sinusoid-like components（類弦波成分）＋ trend（趨勢）**。和傅立葉分析不同的是，這些成分的**週期和振幅可以不固定**。
2. 再用希爾伯特轉換（或 STFT，或**過零點數目**）分析每個成分的瞬時頻率。
3. **完全不需要用到傅立葉轉換**。

【口頭】[▶ 25:37](https://youtu.be/Lhcuy-ukZG8?t=1537) 有點諷刺的是：原本是要對每個成分再用希爾伯特轉換求瞬時頻率，但後來黃院士發現**連希爾伯特轉換都不需要**——只要用**過零點的數目**，就能求出每個成分的瞬時頻率。HHT 本來是為了解決希爾伯特轉換的問題，最後卻用不到它。

---

## 6. 本質模態函數（IMF）

### 6.1 IMF 是弦波的一般化

[▶ 26:08](https://youtu.be/Lhcuy-ukZG8?t=1568) HHT 怎麼分解訊號？它的分解**很像傅立葉分析**：傅立葉分析把訊號拆成很多個 $\sin$／$\cos$ 函數；HHT 則把訊號拆成很多個黃院士定義的函數，叫做**本質模態函數（Intrinsic Mode Function, IMF）**，用它取代弦波。

【口頭】[▶ 27:14](https://youtu.be/Lhcuy-ukZG8?t=1634) 老師開玩笑：學過經濟學的同學可能知道 IMF 另一個意思是「國際貨幣基金」，但這裡不是。

IMF 可以看成 **$\cos$、$\sin$ 函數的一般化（generalization of sinusoid functions）**（`TFW_Write6.pdf` p. 344 紅字）。

**先看 $\cos$／$\sin$ 的兩個好性質** [▶ 27:45](https://youtu.be/Lhcuy-ukZG8?t=1665)：

- 它的局部極大值（local maxima）**永遠大於 $0$**，局部極小值（local minima）**永遠小於 $0$**；
- 所以極大值和極小值之間**一定有一個過零點**。數過零點，除以 $2$（極大→極小一個、極小→極大又一個，兩個過零點才是一個週期），就得到週期數，進而得到頻率。

**IMF 做了兩個一般化** [▶ 29:19](https://youtu.be/Lhcuy-ukZG8?t=1759)（`TFW11.pdf` p. 344：*Amplitude and frequency can vary with time*）：

1. **振幅不一定是常數**：看 `TFW11.pdf` p. 344 下方的圖（課堂說「315 頁下方」，即舊版頁碼），這是一個 IMF，振幅有的地方特別大、有的地方特別小。不像 $\cos$／$\sin$ 振幅永遠是 $1$。
2. **頻率不一定是常數** [▶ 29:49](https://youtu.be/Lhcuy-ukZG8?t=1789)：同一張圖，有的地方過零點比較密（頻率高），有的地方比較疏（頻率低）。不像 $\cos\left(2\pi t\right)$ 頻率永遠是 $1$。

[▶ 30:57](https://youtu.be/Lhcuy-ukZG8?t=1857) 雖然打破了這兩個限制，IMF 仍然必須保有 $\cos$／$\sin$ 的兩個特點，也就是下面兩個條件。

### 6.2 條件一：極值數與過零點數相等或差一

[▶ 31:29](https://youtu.be/Lhcuy-ukZG8?t=1889) 講義原文（`TFW11.pdf` p. 344）：

> (1) The number of extremes and the number of zero-crossings must either equal or differ at most by one.

老師的解釋：這個條件等價於**局部極大值都大於 $0$、局部極小值都小於 $0$**（`TFW_Write6.pdf` p. 344 紅字："local maximums always $> 0$, local minimums always $< 0$"）。

**為什麼等價？** [▶ 32:01](https://youtu.be/Lhcuy-ukZG8?t=1921) 若極大值都 $>0$、極小值都 $<0$，那相鄰的極大值和極小值之間**一定恰有一個過零點**。所以極值和過零點會交錯出現，兩者的數目要嘛相等、要嘛只差一個。

老師舉的數數例子（`TFW_Write6.pdf` p. 344 兩個小草圖）：

| 波形 | 極值數 | 過零點數 | 差 |
|---|---|---|---|
| 從零軸下方出發，極大→極小→極大，最後停在零軸下方 | $3$ | $2$ | $1$ |
| 從零軸上出發，極大→極小，再跨回零軸 | $2$ | $2$ | $0$ |

> ⚠️ 逐字稿缺字：[▶ 32:32](https://youtu.be/Lhcuy-ukZG8?t=1952) 第二例原字幕為「假設是加一次的話，這時候它的極值有兩個，然後那個過零點也會有兩個」，草圖的確切形狀依筆跡檔推定。

反過來，如果某個極大值掉到零軸下方，那它和旁邊的極小值之間就沒有過零點，極值數就會比過零點數多 $2$ 以上，條件一就不成立。

### 6.3 條件二：上下封包的平均接近零

[▶ 33:34](https://youtu.be/Lhcuy-ukZG8?t=2014) 講義原文（`TFW11.pdf` p. 344）：

> (2) At any point, the mean value of the envelope defined by the local maxima and the envelope defined by the local minima is near to zero.

解釋：雖然振幅不再是常數，但要求：

- 把所有局部極大值連起來，得到**上封包（upper envelope）** $e_{\max}\left(t\right)$；
- 把所有局部極小值連起來，得到**下封包（lower envelope）** $e_{\min}\left(t\right)$；
- 在**每一個時間點**，兩者的平均都要**接近 $0$**：

$$\frac{e_{\max}\left(t\right) + e_{\min}\left(t\right)}{2} \approx 0$$

[▶ 35:35](https://youtu.be/Lhcuy-ukZG8?t=2135) 以 p. 344 的圖為例：上封包大的地方，下封包也往下大；上封包小的地方，下封包也小。兩者上下大致對稱，平均就接近 $0$。

（[▶ 34:05](https://youtu.be/Lhcuy-ukZG8?t=2045)–[▶ 35:05](https://youtu.be/Lhcuy-ukZG8?t=2105) 老師在圖上畫封包的過程，被 whisper 幻覺字幕蓋掉。）

[▶ 36:08](https://youtu.be/Lhcuy-ukZG8?t=2168) **小結**：IMF 打破了「振幅、頻率是常數」兩個限制，但仍維持兩個特性——

1. local maxima $> 0$、local minima $< 0$；
2. 上下封包的平均接近 $0$。

只要滿足這兩個條件，就是 IMF。它把 $\cos$／$\sin$ 做了一般化。

---

## 7. 練習：哪些訊號是 IMF？

### 7.1 第一組：chirp、三角波、極值跨過零軸的訊號

[▶ 36:44](https://youtu.be/Lhcuy-ukZG8?t=2204) 老師先問：**chirp 是不是 IMF？**（`TFW_Write6.pdf` p. 344 紅字："chirp $\cos\left(\pi\eta t^2\right)$, Is chirp an IMF?"；這段逐字稿大多是亂碼。）

【課堂討論】[▶ 37:28](https://youtu.be/Lhcuy-ukZG8?t=2248) 老師在黑板畫三個例子，問哪些是 IMF。同學答：**前兩個是，第三個不是**。老師說沒錯。

1. **Chirp**（$\cos\left(\pi\eta t^2\right)$）：頻率不再固定，但
   - 局部極大值都 $>0$（都是 $1$），局部極小值都 $<0$（都是 $-1$）→ 條件一成立；
   - 上封包是 $1$、下封包是 $-1$，平均是 $0$ → 條件二成立。

   所以 **chirp 是 IMF**。
2. **三角波**（triangular wave）[▶ 39:05](https://youtu.be/Lhcuy-ukZG8?t=2345)：老師說就是電工實驗裡看到的那種。它不是弦波，但
   - 極大值 $>0$、極小值 $<0$；
   - 上封包等於 $1$、下封包等於 $-1$，平均為 $0$。

   所以**三角波是 IMF**。
3. **第三個訊號** [▶ 39:37](https://youtu.be/Lhcuy-ukZG8?t=2377)：有些局部極大值大於 $0$、有些小於 $0$（極值沒有乖乖跨在零軸兩邊）→ 條件一不成立，**不是 IMF**。

> ⚠️ 逐字稿缺字：第二例原字幕為「三小波」，依「電工實驗裡看到的、雖然不是弦波」推定為**三角波**；若是方波，則和 7.2 節第一例重複，故判定為三角波。第三例的確切波形是黑板畫的，講義沒有。

### 7.2 第二組：方波、極小值大於零的訊號、心電圖

[▶ 40:08](https://youtu.be/Lhcuy-ukZG8?t=2408) 老師再畫三個例子（畫圖段落 [▶ 40:41](https://youtu.be/Lhcuy-ukZG8?t=2441)–[▶ 41:41](https://youtu.be/Lhcuy-ukZG8?t=2501) 被幻覺字幕蓋掉）。

【課堂討論】[▶ 42:11](https://youtu.be/Lhcuy-ukZG8?t=2531) 同學答：**第一個是 IMF，下面兩個不算**。老師說沒錯。

1. **方波（square wave）**[▶ 42:41](https://youtu.be/Lhcuy-ukZG8?t=2561)：上面看起來是平的，有沒有局部極大值？如果一整段都是常數，**取那段的中點當作極值的位置**。這樣方波也滿足「最大值 $>0$、最小值 $<0$」，上下封包平均也接近 $0$ → **是 IMF**。
2. **第二個訊號** [▶ 43:12](https://youtu.be/Lhcuy-ukZG8?t=2592)：有些局部極小值**大於 $0$** → 條件一不成立，**不是 IMF**。
3. **心電圖（ECG）訊號** [▶ 43:43](https://youtu.be/Lhcuy-ukZG8?t=2623)：學過醫學訊號的人會知道這很像心電圖。
   - 如果零軸取得好，極大值 $>0$、極小值 $<0$，**條件一或許可以滿足**；
   - 但心跳尖峰讓**上封包很大、下封包很小**，平均不接近 $0$ → **條件二不成立**，**不是 IMF**。

[▶ 44:44](https://youtu.be/Lhcuy-ukZG8?t=2684) 總結：IMF 打破了弦波「振幅、頻率固定」的限制，但仍要滿足兩個條件。老師宣布休息 10 分鐘。

---

## 8. 一頁速查表

### 希爾伯特轉換

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 時域定義 | $x_H\left(t\right) = \frac{1}{\pi}\int \frac{x\left(\tau\right)}{t-\tau}d\tau$ | 即與 $h\left(t\right) = \frac{1}{\pi t}$ 卷積；$h$ 為奇對稱 |
| 頻域定義 | $X_H\left(f\right) = -j\,\mathrm{sgn}\left(f\right) X\left(f\right)$ | 正頻率乘 $-j$、負頻率乘 $j$ |
| 解析訊號 | $x_a = x + jx_H$，$X_a = 2X$（$f>0$）、$0$（$f<0$） | $1 + j\left(-j\right) = 2$，$1 + j\cdot j = 0$ |
| 單邊帶 | 實數訊號 $X\left(-f\right) = X^*\left(f\right)$ | 只傳正頻率就能還原，頻寬減半 |
| 邊緣偵測 | 奇對稱濾波器 $h\left(t\right) = -h\left(-t\right)$ | 平坦處左右抵消，邊緣處不抵消 |
| 瞬時頻率 | $\theta = \tan^{-1}\frac{x_H}{x}$，$f_{\text{inst}} = \frac{1}{2\pi}\frac{d\theta}{dt}$ | $\theta$ 是解析訊號的相位角 |

### 常用結果

| 輸入 | 希爾伯特轉換 | $\theta$ | 瞬時頻率 |
|---|---|---|---|
| $\cos\left(2\pi ft\right)$ | $\sin\left(2\pi ft\right)$ | $2\pi ft$ | $f$ ✅ |
| $\sin\left(2\pi ft\right)$ | $-\cos\left(2\pi ft\right)$ | $2\pi ft + \frac{\pi}{2}$（用 $-\cot\alpha = \tan\left(\alpha + \frac{\pi}{2}\right)$） | $f$ ✅ |
| $\cos\left(2\pi f_1 t\right) + \cos\left(2\pi f_2 t\right)$ | $\sin\left(2\pi f_1 t\right) + \sin\left(2\pi f_2 t\right)$ | $\pi\left(f_1+f_2\right)t$（和差化積後約掉 $\cos\left(\pi\left(f_1-f_2\right)t\right)$） | $\frac{f_1+f_2}{2}$ ❌ |

### 用希爾伯特轉換求瞬時頻率的四個限制

1. 複數訊號 → $\theta$ 是複數，沒有物理意義；
2. 不像弦波的訊號 → 不準；
3. 多成分 → 永遠只得到一個（平均）頻率；
4. $\theta$ 有多重解（$\tan^{-1}$ 只定到 $n\pi$）。

### HHT 基本精神

先拆成「多個類弦波成分（IMF）＋趨勢」→ 再對每個成分求瞬時頻率（希爾伯特轉換／STFT／過零點）→ 完全不用傅立葉轉換。

### IMF 的兩個條件

| 條件 | 講義原文 | 等價說法 |
|---|---|---|
| (1) | 極值數與過零點數相等或最多差一 | local max $>0$、local min $<0$（相鄰極值之間必有一個過零點） |
| (2) | 上下封包的平均處處接近零 | $\frac{e_{\max}\left(t\right)+e_{\min}\left(t\right)}{2} \approx 0$ |

IMF 允許振幅、頻率隨時間變化。

| 訊號 | 是否 IMF | 原因 |
|---|---|---|
| Chirp | ✅ | 極值 $\pm 1$，封包 $\pm 1$ 平均 $0$ |
| 三角波 | ✅ | 同上 |
| 方波 | ✅ | 平段取中點當極值位置 |
| 有極大值 $<0$ 或極小值 $>0$ 的訊號 | ❌ | 違反條件一 |
| 心電圖 | ❌ | 上封包大、下封包小，違反條件二 |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| IMF 兩個條件 | 下一集：EMD 的 Step 7 用這兩個條件檢查 $h_k\left(t\right)$ 是不是 IMF（`TFW11.pdf` p. 350） |
| 上下封包與其平均 | 下一集：EMD 的 Steps 2–6，用 cubic B-spline 連接極值得到封包、相減得到 residue（`TFW11.pdf` pp. 345–349） |
| 過零點求瞬時頻率 | 下一集：Step 9 Method 3，$F_s\left(t\right) = \frac{\#\text{zero-crossings in }\left[t-B,\,t+B\right]}{4B}$（`TFW11.pdf` p. 352） |
| 希爾伯特轉換求瞬時頻率 | 下一集：Step 9 Method 1，對每個 IMF 個別使用（`TFW11.pdf` p. 352） |

---

## 附：本集一句話總結

> **希爾伯特轉換能從相位 $\theta = \tan^{-1}\frac{x_H}{x}$ 求出單一弦波的瞬時頻率，但遇到多成分就只會給出平均頻率 $\frac{f_1+f_2}{2}$；HHT 因此先把訊號拆成振幅、頻率都可隨時間變化、但仍滿足「極大值 $>0$、極小值 $<0$」與「上下封包平均近零」兩條件的本質模態函數（IMF），再逐一求瞬時頻率。**

---

## ⚠️ 待確認清單

1. [▶ 06:31](https://youtu.be/Lhcuy-ukZG8?t=391) 老師說邊緣偵測應用在「另外一個課」講過，逐字稿聽成「數據信號主義」，確切課名待回聽確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/29-3 錄影逐字稿（whisper large-v3-turbo，45:24）與講義 `TFW11.pdf`、`TFW_Write6.pdf` 整理。*
