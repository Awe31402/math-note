---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 13
lecture: 10/18-1（第六週第一節）
date: 10/18
video: https://youtu.be/oQZynYYNbXI
notes: 講義 `TFW5.pdf`（V-E Digital Implementation of the WDF）pp. 152–159；筆跡檔 `TFW_Write3.pdf` pp. 152–159
---

# 第 13 集 · 10/18-1：韋格納分布（WDF）的快速演算法與運算複雜度分析 [▶ 影片](https://youtu.be/oQZynYYNbXI)

← 上一集：[12](12-wigner-distribution-properties-and-implementation.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[14](14-wdf-properties-and-windowed-wdf.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 13 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（20:20，whisper large-v3-turbo）＋ 講義 `TFW5.pdf` pp. 152–159、`TFW_Write3.pdf` pp. 152–159
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「韋格納分布（Wigner distribution）」常聽成「瑋格拉分布／委格納分部／偉格納分布／瑪格納分布／維尼拉根木／威格納分部／偉大分分／維克大分布／維格拉分布／微大分部／韋德納分部」，「STFT（short-time Fourier transform）」聽成「修泰弗利二純縫／修泰伏地的船風／休泰伏列存分／秀態忽略存互／show time 伏列存分／秋泰褲葉總統／修探物的複業轉破」，「window」聽成「溫度／密度／語度」，「summation」聽成「閃微許／3H／閃眉群／閃面訊／signation」，「time-limited」聽成「timing meet」，「digital implementation / implement」聽成「肥皮mentation／Digital Implantation／elementation／イペメTH／一拼美德」，「$\Delta_t$／$\Delta_f$」聽成「Data-T／data t／data piece／data D／data f」，「取樣間隔」聽成「取暗間隔」，「空集合」聽成「枯子一顆／空極核」，「填零（補零）」聽成「天寧」，「Chirp-Z transform」聽成「測過離存過／丘克的離純縫／Champ D 純縫」，「convolution」聽成「卡普律須／卡牧群」，「recursive method」聽成「呂科習武的方法／旅客棋有方法／旅科型的」，「rectangular window」聽成「Letangia window」，「auto-correlation function」聽成「歐洲correlation 翻循」。以下正文一律依講義還原為正確術語，僅在關鍵數學式處另行標註。

> 這一集承接上週韋格納分布（Wigner distribution function, WDF）的數位實作，完整剖析**直接實作法、FFT 快速演算法、Chirp-Z 轉換法**三種演算法的推導、限制條件與運算複雜度，並逐一對照 STFT 說明為何 WDF 的取樣條件會變成 $\Delta_t \Delta_f = \dfrac{1}{2N}$、為何即便同樣寫成 $\mathcal{O}\!\left(T N \log N\right)$ 實際執行仍遠慢於 STFT，以及為何 STFT 四大實作法中唯獨**遞迴法（recursive method）**無法套用到 WDF。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 課堂提問：WDF 與 STFT 誰比較花時間？](#1-課堂提問wdf-與-stft-誰比較花時間)
- [2. 回顧：時限訊號的 WDF 離散化與時變求和半寬 $Q(n)$](#2-回顧時限訊號的-wdf-離散化與時變求和半寬-qn)
  - [2.1 無限長訊號的實作困境與時限假設](#21-無限長訊號的實作困境與時限假設)
  - [2.2 固定 $n$ 時求和指標 $p$ 的範圍推導](#22-固定-n-時求和指標-p-的範圍推導)
  - [2.3 與 STFT 的關鍵差異：$Q(n)$ 隨時間位置變化](#23-與-stft-的關鍵差異qn-隨時間位置變化)
- [3. Method 1：直接實作法（Direct Implementation）與複雜度分析](#3-method-1直接實作法direct-implementation與複雜度分析)
- [4. Method 2：DFT / FFT 快速演算法](#4-method-2dft--fft-快速演算法)
  - [4.1 核心取樣條件：為何變為 $\Delta_t \Delta_f = 1/(2N)$？](#41-核心取樣條件為何變為-delta_t-delta_f--12n)
  - [4.2 變數代換、補零與標準 $N$ 點 DFT 推導](#42-變數代換補零與標準-n-點-dft-推導)
  - [4.3 與 STFT 之 FFT 實作的四大差異與七步驟流程](#43-與-stft-之-fft-實作的四大差異與七步驟流程)
  - [4.4 複雜度分析：為何同為 $\mathcal{O}(T N \log N)$ 卻仍比 STFT 慢？](#44-複雜度分析為何同為-mathcalot-n-log-n-卻仍比-stft-慢)
- [5. Method 3：Chirp-Z 轉換法（Chirp Z Transform）](#5-method-3chirp-z-轉換法chirp-z-transform)
  - [5.1 二次相位配方法推導與三步驟演算法](#51-二次相位配方法推導與三步驟演算法)
  - [5.2 複雜度分析與 Method 2 比較](#52-複雜度分析與-method-2-比較)
- [6. 課堂討論：為何遞迴法（Recursive Method）無法用於 WDF？](#6-課堂討論為何遞迴法recursive-method無法用於-wdf)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW5.pdf` 少 20 頁（本集 [▶ 03:13](https://youtu.be/oQZynYYNbXI?t=193) 課堂口頭報的「133 頁」對應現行新版 `TFW5.pdf` p. 153）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 課堂提問：WDF 與 STFT 計算量比較（缺乏 window） | [▶ 00:00](https://youtu.be/oQZynYYNbXI?t=0) | `TFW5.pdf` pp. 152, 159 |
| 回顧：時限訊號 WDF 離散化、$p$ 範圍與時變 $Q\left(n\right)$ | [▶ 02:09](https://youtu.be/oQZynYYNbXI?t=129) | `TFW5.pdf` pp. 152–155；`TFW_Write3.pdf` pp. 152–155 |
| Method 1：直接實作法與 $\mathcal{O}\!\left(T^2 F\right)$ 複雜度推導 | [▶ 06:50](https://youtu.be/oQZynYYNbXI?t=410) | `TFW5.pdf` pp. 155, 159；`TFW_Write3.pdf` p. 155 |
| Method 2：FFT 快速演算法（$\Delta_t\Delta_f = \frac{1}{2N}$ 與補零推導） | [▶ 08:22](https://youtu.be/oQZynYYNbXI?t=502) | `TFW5.pdf` pp. 156–157；`TFW_Write3.pdf` p. 156 |
| Method 2 複雜度分析：$\mathcal{O}\!\left(TN\log N\right)$ 與為何仍慢於 STFT | [▶ 13:15](https://youtu.be/oQZynYYNbXI?t=795) | `TFW5.pdf` pp. 156, 159；`TFW_Write3.pdf` p. 156 |
| Method 3：Chirp-Z 轉換法推導與三倍 FFT 複雜度 | [▶ 17:31](https://youtu.be/oQZynYYNbXI?t=1051) | `TFW5.pdf` pp. 158–159；`TFW_Write3.pdf` p. 158 |
| 課堂討論：為何 Recursive Method 不能用於 WDF | [▶ 19:04](https://youtu.be/oQZynYYNbXI?t=1144) | `TFW5.pdf` p. 159（延伸對照 `TFW4.pdf` p. 124） |

---

## 1. 課堂提問：WDF 與 STFT 誰比較花時間？

[▶ 00:00](https://youtu.be/oQZynYYNbXI?t=0)

【課堂討論】在進入韋格納分布（Wigner distribution function, WDF）的快速演算法之前，老師先問同學：與**短時傅立葉轉換（short-time Fourier transform, STFT）**比較起來，WDF 的計算所需要的時間是比較多還是比較少？計算比較複雜還是比較簡單？

**結論**：WDF 的計算時間**比較多（比較慢）**（`TFW5.pdf` p. 159）。

[▶ 00:31](https://youtu.be/oQZynYYNbXI?t=31) **核心原因只有一個：WDF 沒有視窗函數（window function）！**

- **STFT**：原本離散化後的求和（summation）範圍也是無限大（$-\infty$ 到 $+\infty$），但因為乘上了一個有限寬度（或有效支撐集有限）的視窗函數，每次計算只需要處理視窗內的 $2Q + 1$ 個點，大幅節省運算量。
- **WDF**：雖然沒有視窗模糊效應、因此時頻圖的**清晰度（clarity）**很高，但正因為少了視窗函數來截斷求和範圍，運算量無法像 STFT 那樣局部化，計算時間自然明顯長於 STFT。

---

## 2. 回顧：時限訊號的 WDF 離散化與時變求和半寬 $Q(n)$

[▶ 02:09](https://youtu.be/oQZynYYNbXI?t=129)

### 2.1 無限長訊號的實作困境與時限假設

先回顧 WDF 的連續定義與離散化形式（`TFW5.pdf` p. 152、`TFW_Write3.pdf` p. 152）：

$$
W_x\left(t, f\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\,d\tau
$$

為了避免直接取樣時出現半整數間隔 $\dfrac{1}{2}\Delta_t$（沒有對應的訊號取樣點），先做變數變換 $\tau' = \dfrac{\tau}{2}$（即 $\tau = 2\tau'$，$d\tau = 2\,d\tau'$）：

$$
W_x\left(t, f\right) = 2 \int_{-\infty}^{\infty} x\left(t + \tau'\right) x^*\left(t - \tau'\right) e^{-j 4\pi \tau' f}\,d\tau'
$$

接著令 $t = n\Delta_t$、$f = m\Delta_f$、$\tau' = p\Delta_t$，得到離散求和式：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2 \sum_{p=-\infty}^{\infty} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) \exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right) \Delta_t
$$

[▶ 02:39](https://youtu.be/oQZynYYNbXI?t=159) 若訊號 $x\left(t\right)$ 的時間長度是**無限長**的，由於 WDF 沒有視窗函數，我們沒有辦法把上述無限大的求和縮減為有限和，因此**無法直接對無限長訊號做 WDF 的數位實作（digital implementation）**。

唯一可行的簡化條件，就是假設 $x\left(t\right)$ 是一個**時限訊號（time-limited signal）**，只在有限區間 $\left[n_1\Delta_t,\, n_2\Delta_t\right]$ 內有值，區間以外皆為零（`TFW5.pdf` p. 153，[▶ 03:13](https://youtu.be/oQZynYYNbXI?t=193) 課堂口頭報舊版 p. 133）：

$$
x\left(t\right) = 0 \qquad \text{for } t < n_1\Delta_t \text{ and } t > n_2\Delta_t
$$

### 2.2 固定 $n$ 時求和指標 $p$ 的範圍推導

[▶ 03:43](https://youtu.be/oQZynYYNbXI?t=223) 對於固定的時間指標 $n$，求和式中的訊號自相關乘積 $x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right)$ 只要有任一因子落在 $\left[n_1\Delta_t, n_2\Delta_t\right]$ 之外就會等於 $0$，不需計算。因此，非零項必須**同時**滿足兩個條件（`TFW5.pdf` p. 153、`TFW_Write3.pdf` p. 153）：

1. $n + p \in \left[n_1, n_2\right] \implies n_1 \le n + p \le n_2 \implies n_1 - n \le p \le n_2 - n$；
2. $n - p \in \left[n_1, n_2\right] \implies n_1 \le n - p \le n_2 \implies n_1 - n \le -p \le n_2 - n \implies n - n_2 \le p \le n - n_1$。

取兩個不等式的交集（下界取較大者、上界取較小者）：

$$
\max\!\left(n_1 - n,\; n - n_2\right) \le p \le \min\!\left(n_2 - n,\; n - n_1\right)
$$

利用恆等式 $\max\!\left(-a, -b\right) = -\min\!\left(a, b\right)$（`TFW_Write3.pdf` p. 153 舉例：$\max\left(-3, -5\right) = -3 = -\min\left(3, 5\right)$），將左式改寫為負號形式，得到關於 $0$ 對稱的範圍：

$$
-\min\!\left(n_2 - n,\; n - n_1\right) \le p \le \min\!\left(n_2 - n,\; n - n_1\right)
$$

[▶ 04:44](https://youtu.be/oQZynYYNbXI?t=284) 定義求和半寬 $Q$ 為（`TFW5.pdf` p. 154）：

$$
Q = Q\left(n\right) = \min\!\left(n_2 - n,\; n - n_1\right)
$$

其幾何意義十分直觀：$\left(n - n_1\right)\Delta_t$ 是當前時間點 $n\Delta_t$ 距離左邊界 $n_1\Delta_t$ 的距離，$\left(n_2 - n\right)\Delta_t$ 是距離右邊界 $n_2\Delta_t$ 的距離，**$Q$ 就是與左右兩邊界距離中的較小值**。

[▶ 05:15](https://youtu.be/oQZynYYNbXI?t=315) **邊界外的空集合情況**（`TFW5.pdf` p. 154）：
- 當 $n < n_1$（在左邊界外）或 $n > n_2$（在右邊界外）時，$n - n_1$ 與 $n_2 - n$ 兩者必有一個為負數，使得 $Q < 0$。
- 此時不等式 $-Q \le p \le Q$ 變成「正的下界 $\le p \le$ 負的上界」，是**空集合（empty set）**，沒有任何 $p$ 滿足條件，直接得到 $W_x\left(n\Delta_t, m\Delta_f\right) = 0$，完全不需計算。

### 2.3 與 STFT 的關鍵差異：$Q(n)$ 隨時間位置變化

[▶ 05:47](https://youtu.be/oQZynYYNbXI?t=347) 綜合上述結果，時限訊號的離散 WDF 寫成有限求和（`TFW5.pdf` p. 155）：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2 \sum_{p=-Q}^{Q} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) \exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right) \Delta_t, \qquad n \in \left[n_1, n_2\right]
$$

表面上求和範圍同樣是 $-Q$ 到 $Q$，但它與 STFT 有一個極為關鍵的本質差異：

- **STFT**：$Q$ 完全由視窗函數的寬度 $B$ 決定（例如先前課堂例子 $B = 1$、$\Delta_t = 0.05$ 時，$Q = B/\Delta_t = 20$ 為固定常數），**不隨時間位置 $n$ 改變**。
- **WDF**：$Q\left(n\right) = \min\!\left(n_2 - n,\, n - n_1\right)$ **會隨 $n$ 改變**！

[▶ 06:19](https://youtu.be/oQZynYYNbXI?t=379) 畫出 $Q\left(n\right)$ 隨 $n \in \left[n_1, n_2\right]$ 變化的示意圖（`TFW_Write3.pdf` p. 155 紅筆手繪三角形）：
- 當 $n$ 靠近左右邊界（$n = n_1$ 或 $n = n_2$）時，$Q = 0$ 為**最小值**（此時 $2Q + 1 = 1$）；
- 當 $n$ 位於訊號正中央 $n = \dfrac{n_1 + n_2}{2}$ 時，$Q$ 達到**最大值**：
  $$
  Q_{\max} = \frac{n_2 - n_1}{2} \approx \frac{T}{2}
  $$
  其中 $T = n_2 - n_1 + 1$ 為時間軸上的總取樣點數，此時單點求和長度達到最大：
  $$
  2Q_{\max} + 1 = 2 \cdot \frac{n_2 - n_1}{2} + 1 = n_2 - n_1 + 1 = T
  $$

---

## 3. Method 1：直接實作法（Direct Implementation）與複雜度分析

[▶ 06:50](https://youtu.be/oQZynYYNbXI?t=410)

最直接的做法（brute force method）就是對每個輸出點 $\left(n, m\right)$ 直接照公式把 $p = -Q$ 到 $Q$ 的 $2Q + 1$ 項加起來（`TFW5.pdf` p. 155、`TFW_Write3.pdf` p. 155）。

假設輸出矩陣 $W_x\left(n\Delta_t, m\Delta_f\right)$ 在時間軸有 $T$ 個點、頻率軸有 $F$ 個點（共 $TF$ 個輸出點）：

1. **計算 $Q$ 與 $2Q + 1$ 的平均值**：
   - 由於 $Q\left(n\right)$ 在 $n \in \left[n_1, n_2\right]$ 上呈對稱的等腰三角形分布（兩端為 $0$、中央峰值為 $Q_{\max} \approx \dfrac{T}{2}$），因此 $Q$ 的平均值為：
     $$
     \bar{Q} \approx \frac{1}{2} Q_{\max} \approx \frac{T}{4}
     $$
   - 對應地，每個時間點所需加總的項數 $2Q + 1$ 在兩端為 $1$、中央為 $T$，其平均值為：
     $$
     \overline{2Q + 1} = \frac{T + 1}{2} \approx \frac{T}{2}
     $$
2. **總運算複雜度**：
   將輸出總點數 $T \cdot F$ 乘上每點平均求和項數 $\overline{2Q + 1}$：
   $$
   \text{Complexity}_{\text{Method 1}} = T \cdot F \cdot \frac{T + 1}{2} \approx \frac{T^2 F}{2} = \mathcal{O}\!\left(T^2 F\right)
   $$

> ⚠️ 逐字稿缺字：[▶ 07:21](https://youtu.be/oQZynYYNbXI?t=441) 原字幕「所以說它的運算複雜度就變成 T 則上 F 再則上 2T」，應為 $T \cdot F \cdot \dfrac{T}{2}$（前一句老師已明確算出 $2Q+1$ 的平均值為 $\dfrac{T}{2}$，且 `TFW_Write3.pdf` p. 155 板書為 $T \cdot \dfrac{T+1}{2} \cdot F \approx \dfrac{T^2}{2} F = \mathcal{O}\!\left(T^2 F\right)$）。

【口頭】[▶ 07:51](https://youtu.be/oQZynYYNbXI?t=471) **為何這個複雜度極為驚人？**
Method 1 的複雜度是三個大數（$T \cdot T \cdot F$）相乘，而實務上訊號的時間點數 $T$ 往往非常龐大——例如一段音樂訊號取樣後 $T$ 動輒幾萬（比如 $T \approx 70{,}000$），光是 $T^2$ 就已經逼近數十億（$10^9$ 量級），再乘上頻率點數 $F$ 更是難以負荷。因此必須比照 STFT，發展基於 FFT 的快速演算法。

> 【講義補充】`TFW_Write3.pdf` p. 155 另補充了 Method 1 的「唯一限制條件」為無混疊取樣間隔 $\Delta_t < \dfrac{1}{2\Omega}$，其中 $\Omega$ 為 $x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right)$ 關於 $\tau$ 的頻寬（若 $x\left(\tau\right)$ 頻寬為 $\Omega_x$，則兩因子時間拉寬 2 倍各具頻寬 $\Omega_x/2$，相乘後頻寬相加仍得 $\Omega = \Omega_x$）；本集課堂未展開推導此條。

---

## 4. Method 2：DFT / FFT 快速演算法

[▶ 08:22](https://youtu.be/oQZynYYNbXI?t=502)

對應講義 `TFW5.pdf` pp. 156–157 與筆跡檔 `TFW_Write3.pdf` p. 156。

### 4.1 核心取樣條件：為何變為 $\Delta_t \Delta_f = 1/(2N)$？

與 STFT 一樣，我們希望透過限制 $\Delta_t \Delta_f$ 的乘積，把離散 WDF 化為標準 $N$ 點離散傅立葉轉換（discrete Fourier transform, DFT），進而呼叫快速傅立葉轉換（fast Fourier transform, FFT）加速。

但這裡出現了**與 STFT 的第一個重大差異**：
- **STFT** 要求：$\Delta_t \Delta_f = \dfrac{1}{N}$；
- **WDF** 必須要求：
  $$
  \Delta_t \Delta_f = \frac{1}{2N} \qquad \left(\text{等價於 } 2\Delta_t \Delta_f = \frac{1}{N}\right)
  $$

> ⚠️ 逐字稿缺字：[▶ 09:06](https://youtu.be/oQZynYYNbXI?t=546) 原字幕「這必須要有 1 分之 1」「這裡是提起二分之套……top1 的二分之 t」，依 `TFW5.pdf` pp. 152, 156 應為 $\Delta_t \Delta_f = \dfrac{1}{2N}$ 與變數代換 $\tau' = \dfrac{\tau}{2}$。

[▶ 09:06](https://youtu.be/oQZynYYNbXI?t=546) **為什麼多出這個因子 $2$？**
關鍵源頭就在第 2.1 節做的變數代換 $\tau' = \dfrac{\tau}{2}$：
1. 原本 WDF 定義的指數是 $e^{-j 2\pi \tau f}$，代換 $\tau = 2\tau'$ 後變成 $e^{-j 4\pi \tau' f}$，離散化後核心變成 $\exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right)$，係數是 **$4\pi$**（而 STFT 是 $2\pi$）。
2. 要把 $\exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right)$ 湊成標準 $N$ 點 DFT 的核心 $\exp\!\left(-j \dfrac{2\pi m p}{N}\right)$，就必須多除掉一個 $2$：
   $$
   4\pi \Delta_t \Delta_f = \frac{2\pi}{N} \implies \Delta_t \Delta_f = \frac{1}{2N}
   $$

將 $\Delta_t \Delta_f = \dfrac{1}{2N}$ 代入離散 WDF，立刻化為：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t \sum_{p=-Q}^{Q} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j \frac{2\pi m p}{N}}
$$

同時，$N$ 點 DFT 的長度必須能容納得下所有時間點 $n$ 的求和點數 $2Q\left(n\right) + 1$，故第二條限制條件為（`TFW5.pdf` p. 156）：

$$
N \ge 2\max\left(Q\right) + 1 = 2 \cdot \frac{n_2 - n_1}{2} + 1 = n_2 - n_1 + 1 = T
$$

> 【講義補充】`TFW5.pdf` p. 156 右上角標註「3 大限制條件」，即：(1) $\Delta_t \Delta_f = \dfrac{1}{2N}$（$N$ 為正整數）、(2) $N \ge 2\max\left(Q\right) + 1 = T$，以及 (3) 無混疊取樣條件 $\Delta_t < \dfrac{1}{2\Omega}$。

### 4.2 變數代換、補零與標準 $N$ 點 DFT 推導

[▶ 10:07](https://youtu.be/oQZynYYNbXI?t=607) 接下來的推導步驟與 STFT 的 FFT-based 演算法非常類似：目前求和指標 $p$ 從 $-Q$ 到 $Q$，而標準 $N$ 點 DFT 要求指標從 $0$ 到 $N - 1$。

1. **變數代換**：令 $q = p + Q$（即 $p = q - Q$）。當 $p$ 從 $-Q$ 變到 $Q$ 時，$q$ 剛好從 $0$ 變到 $2Q$：
   - $n + p = n + q - Q$；
   - $n - p = n - q + Q$；
   - 指數項拆開為：
     $$
     e^{-j \frac{2\pi m p}{N}} = e^{-j \frac{2\pi m \left(q - Q\right)}{N}} = e^{j \frac{2\pi m Q}{N}} \cdot e^{-j \frac{2\pi m q}{N}}
     $$
   把與 $q$ 無關的相位因子 $e^{j \frac{2\pi m Q}{N}}$ 提到求和外面：
   $$
   W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t\, e^{j \frac{2\pi m Q}{N}} \sum_{q=0}^{2Q} x\!\left(\left(n + q - Q\right)\Delta_t\right) x^*\!\left(\left(n - q + Q\right)\Delta_t\right) e^{-j \frac{2\pi m q}{N}}
   $$

> ⚠️ 逐字稿缺字：[▶ 10:37](https://youtu.be/oQZynYYNbXI?t=637) 原字幕「小 Q 等於 P 乘 3 大 Q」「變成是 1 到 1 解 1」，依 `TFW5.pdf` p. 156 應為 $q = p + Q$，求和範圍由 $-Q \dots Q$ 變為 $0 \dots 2Q$（補零後為 $0 \dots N-1$）。

2. **補零（zero-padding）成 $N$ 點序列**：
   [▶ 11:10](https://youtu.be/oQZynYYNbXI?t=670) 因為 $N \ge 2Q + 1$，當 $N > 2Q + 1$（特別是 $n$ 不在正中央時，$2Q + 1$ 遠小於 $N$），超過 $2Q$ 到 $N - 1$ 之間不足的點一律**補零**。定義長度為 $N$ 的輸入序列 $c_1\left(q\right)$：
   $$
   c_1\left(q\right) = \begin{cases}
   x\!\left(\left(n + q - Q\right)\Delta_t\right) x^*\!\left(\left(n - q + Q\right)\Delta_t\right), & 0 \le q \le 2Q, \\
   0, & 2Q + 1 \le q \le N - 1.
   \end{cases}
   $$
   （若令 $k = q - Q \in \left[-Q, Q\right]$，亦可寫成更對稱的形式：$c_1\left(Q + k\right) = x\!\left(\left(n + k\right)\Delta_t\right) x^*\!\left(\left(n - k\right)\Delta_t\right)$。）

3. **標準 $N$ 點 DFT 形式**：
   $$
   W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t\, e^{j \frac{2\pi m Q}{N}} \sum_{q=0}^{N-1} c_1\left(q\right) e^{-j \frac{2\pi m q}{N}} = 2\Delta_t\, e^{j \frac{2\pi m Q}{N}} \cdot \mathrm{DFT}_N\!\left\{c_1\left(q\right)\right\}
   $$
   其中 $Q = \min\!\left(n_2 - n,\; n - n_1\right)$，$n \in \left[n_1, n_2\right]$。

### 4.3 與 STFT 之 FFT 實作的四大差異與七步驟流程

[▶ 11:40](https://youtu.be/oQZynYYNbXI?t=700) 老師整理了 WDF 與 STFT 採用 FFT 實作時的**四處不同**：

| 比較項目 | STFT（`TFW4.pdf` pp. 119–123） | WDF（`TFW5.pdf` pp. 156–157） |
|---|---|---|
| **1. 取樣間隔條件（主要差異）** | $\Delta_t \Delta_f = \dfrac{1}{N}$ | $\Delta_t \Delta_f = \dfrac{1}{2N}$ |
| **2. $Q$ 是否固定（主要差異）** | $Q$ 為常數（由視窗寬度決定，迴圈外算一次即可） | $Q = \min\!\left(n_2 - n,\, n - n_1\right)$ **隨 $n$ 改變**（迴圈內每次重算） |
| **3. 變數代換與相位因子（細節差異）** | 求和為 $p \in \left[n-Q,\, n+Q\right]$，令 $q = p - \left(n-Q\right)$，相位因子 $e^{j \frac{2\pi \left(Q - n\right) m}{N}}$ 含 $n$ | 求和為 $p \in \left[-Q,\, Q\right]$（上下界不含 $n$），令 $q = p + Q$，相位因子 $e^{j \frac{2\pi m Q}{N}}$ 形式不含 $n$ |
| **4. 視窗函數** | 輸入序列需乘上視窗 $w\left(\cdot\right)$ | **沒有視窗函數**，直接取自相關乘積 $x\!\left(\left(n+p\right)\Delta_t\right) x^*\!\left(\left(n-p\right)\Delta_t\right)$ |

> ⚠️ 逐字稿缺字：[▶ 12:15](https://youtu.be/oQZynYYNbXI?t=735) 老師口頭對比 STFT 變數代換時，原字幕聽成「因為我們小 p 是等於 n - q……小 q 就必須等於是小 p - Q」，對照 `TFW4.pdf` p. 119 實指 STFT 的求和下界為 $p = n - Q$，因此變數代換為 $q = p - \left(n - Q\right)$，式子中含有 $n$。

> 【講義補充】`TFW5.pdf` p. 157 列出 WDF 的 FFT 實作七步驟演算法（設 $t = n_0\Delta_t, \dots, n_1\Delta_t$、$f = m_0\Delta_f, \dots, m_1\Delta_f$；注意此頁端點符號改記為 $n_0, n_1$，且 Step 6 輸出記作 $C\left(n\Delta_t, m\Delta_f\right)$，實指 $W_x\left(n\Delta_t, m\Delta_f\right)$）：
> - **Step 1**：計算 $n_0, n_1, m_0, m_1, N$（**注意**：此時不能先決定 $Q$！）；
> - **Step 2**：令 $n = n_0$；
> - **Step 3**：**決定當前 $n$ 對應的 $Q$**（在迴圈內計算）；
> - **Step 4**：建構長度為 $N$ 的序列 $c_1\left(q\right)$（$0 \le q \le 2Q$ 填入乘積，其餘補零）；
> - **Step 5**：計算 $C_1\left(m\right) = \mathrm{FFT}\!\left[c_1\left(q\right)\right]$；
> - **Step 6**：乘上係數與相位因子 $2\Delta_t\, e^{j \frac{2\pi m Q}{N}}$，將 $C_1\!\left(m\ (\mathrm{mod}\ N)\right)$ 轉回 $W_x\left(n\Delta_t, m\Delta_f\right)$；
> - **Step 7**：令 $n = n + 1$，回到 Step 3 直到 $n = n_1$。

### 4.4 複雜度分析：為何同為 $\mathcal{O}(T N \log N)$ 卻仍比 STFT 慢？

[▶ 13:15](https://youtu.be/oQZynYYNbXI?t=795)

【課堂討論】假設時間軸有 $T$ 個點、頻率軸有 $F$ 個點。老師問同學：用 Method 2（FFT-based）實作 WDF，它的運算複雜度是多少？同學正確回答，老師記下學號加分。

**推導**（`TFW_Write3.pdf` p. 156）：
1. 【口頭】單次 $N$ 點 FFT 的運算複雜度為 $\mathcal{O}\!\left(N \log N\right)$（老師強調「學訊號處理的人一定要會的常識」）；
2. 對每一個時間點 $n$（共 $T$ 個點），都需要做一次 $N$ 點 FFT；
3. 故總運算複雜度為：
   $$
   \text{Complexity}_{\text{Method 2}} = \mathcal{O}\!\left(T N \log N\right)
   $$

接著老師釐清兩個非常容易混淆的重點：

1. **既然複雜度公式與 STFT 的 $\mathcal{O}\!\left(T N \log N\right)$ 一模一樣，為何 WDF 實際上還是明顯比 STFT 慢？**（[▶ 14:50](https://youtu.be/oQZynYYNbXI?t=890)）
   - 差別藏在 **$N$ 的最小值下限**裡！
   - 在 **STFT** 中：$N$ 只需要滿足 $\Delta_t \Delta_f = \dfrac{1}{N}$ 與 $N \ge 2Q + 1$，其中 $Q$ 只由視窗寬度決定，**完全不需考慮輸入訊號總長度 $T$**，所以 $N$ 可以選得很小。
   - 在 **WDF** 中：$Q$ 受訊號總長度影響，最大值為 $Q_{\max} = \dfrac{T}{2}$（精確為 $\dfrac{n_2 - n_1}{2}$），因此必須滿足：
     $$
     N \ge 2Q_{\max} + 1 \approx T
     $$
     亦即 $N$ **被迫至少與訊號總點數 $T$ 一樣大**！當訊號很長（$T$ 很大）時，$T N \log N$ 實際上至少高達 $\mathcal{O}\!\left(T^2 \log T\right)$，因此實測時間明顯遠多於 STFT。

> ⚠️ 逐字稿缺字：[▶ 15:20](https://youtu.be/oQZynYYNbXI?t=920) 原字幕「Q 最大的可能值是 2T……Q 加 H 大值就是僅次於 T」，應為 $Q_{\max} = \dfrac{T}{2}$（緊接著 [▶ 15:52](https://youtu.be/oQZynYYNbXI?t=952) 老師再次明確說「訊號長度一半就二分之 $T$」），故 $\max\!\left(2Q + 1\right) \approx T$。

2. **頻率軸明明有 $F$ 個點，為什麼複雜度中沒有出現 $F$？**（[▶ 16:24](https://youtu.be/oQZynYYNbXI?t=984)）
   - 【口頭】這是 FFT 實作的核心觀念：**做一次 $N$ 點 FFT，就會一次性把所有頻率點 $m$ 上的值全部算出來**（只要 $F \le N$，或利用 DFT 週期性取模索引）。
   - 因此不論頻率軸需要幾個 $m$ 值，都不會增加 FFT 的呼叫次數，計算複雜度時**不需要乘上 $F$**。

---

## 5. Method 3：Chirp-Z 轉換法（Chirp Z Transform）

[▶ 17:31](https://youtu.be/oQZynYYNbXI?t=1051)

對應講義 `TFW5.pdf` p. 158 與筆跡檔 `TFW_Write3.pdf` p. 158。

### 5.1 二次相位配方法推導與三步驟演算法

當取樣間隔不滿足 $\Delta_t \Delta_f = \dfrac{1}{2N}$ 時，與 STFT 相同，我們可以使用 **Chirp-Z 轉換（Chirp Z transform, CZT）**把離散 WDF 改寫成線性卷積（linear convolution）。

**關鍵代數分解（配方法）**：
利用完全平方展開式 $\left(p - m\right)^2 = p^2 - 2mp + m^2$，移項整理得：

$$
-2mp = -m^2 - p^2 + \left(p - m\right)^2
$$

兩邊同乘 $j 2\pi \Delta_t \Delta_f$（注意 WDF 原本的指數係數是 $-4\pi mp$，恰好是 $-2mp$ 的 $2\pi$ 倍）：

$$
-j 4\pi m p \Delta_t \Delta_f = -j 2\pi m^2 \Delta_t \Delta_f - j 2\pi p^2 \Delta_t \Delta_f + j 2\pi \left(p - m\right)^2 \Delta_t \Delta_f
$$

> ⚠️ 逐字稿缺字：[▶ 17:31](https://youtu.be/oQZynYYNbXI?t=1051)–[▶ 18:02](https://youtu.be/oQZynYYNbXI?t=1082) 原字幕「4 拍 NP 就變成 2 拍 NP3、2 拍 Q 平方、2 拍 P 減掉 NP3」，依 `TFW5.pdf` p. 158 實為 $-4\pi mp = -2\pi m^2 - 2\pi p^2 + 2\pi \left(p - m\right)^2$。

[▶ 18:02](https://youtu.be/oQZynYYNbXI?t=1082) **驗算**：將第三項展開 $2\pi\left(p - m\right)^2 = 2\pi p^2 - 4\pi mp + 2\pi m^2$，其中 $-4\pi mp$ 正是原式，而多出來的 $+2\pi p^2$ 與 $+2\pi m^2$ 剛好被前兩項的 $-2\pi p^2$ 與 $-2\pi m^2$ 完全抵銷！

取指數並代回離散 WDF 公式（因 $\left(p - m\right)^2 = \left(m - p\right)^2$）：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t\, e^{-j 2\pi m^2 \Delta_t \Delta_f} \sum_{p=-Q}^{Q} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j 2\pi p^2 \Delta_t \Delta_f} \cdot e^{j 2\pi \left(p - m\right)^2 \Delta_t \Delta_f}
$$

對每個固定的時間指標 $n$，拆成與 STFT 對應的三個步驟（`TFW5.pdf` p. 158）：

- **Step 1（輸入乘上 chirp 調變）**：
  $$
  x_1\left(n, p\right) = x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) e^{-j 2\pi p^2 \Delta_t \Delta_f}, \qquad -Q \le p \le Q
  $$
- **Step 2（線性卷積，以 FFT 實作）**：
  $$
  X_2\left[n, m\right] = \sum_{p=-Q}^{Q} x_1\left[n, p\right] c\left[m - p\right], \qquad \text{其中 } c\left[m\right] = e^{j 2\pi m^2 \Delta_t \Delta_f}
  $$
- **Step 3（輸出乘上 chirp 調變與縮放係數 $2\Delta_t$）**：
  $$
  W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t\, e^{-j 2\pi m^2 \Delta_t \Delta_f} X_2\left[n, m\right]
  $$
  （註：投影片 `TFW5.pdf` p. 158 Step 3 等號左側寫為 $X\left(n\Delta_t, m\Delta_f\right)$，實指 $W_x\left(n\Delta_t, m\Delta_f\right)$。）

（與 STFT 的 Chirp-Z 法 `TFW4.pdf` pp. 125–126 對比：STFT 的三個二次相位係數都是 $\pi$，而 WDF 因為原本是 $-j 4\pi m p \Delta_t \Delta_f$，三個二次相位係數全部變成 $2\pi$。）

### 5.2 複雜度分析與 Method 2 比較

[▶ 18:33](https://youtu.be/oQZynYYNbXI?t=1113) 由於 Step 2 需要計算一次線性卷積，而使用 FFT 計算一次線性卷積需要做 **3 次 FFT**（兩個序列各做一次 FFT，頻域相乘後再做一次 IFFT），因此對全部 $T$ 個時間點的總運算量約為（`TFW_Write3.pdf` p. 158）：

$$
\text{Complexity}_{\text{Method 3}} \approx T \cdot 3 N \log N = \mathcal{O}\!\left(T N \log N\right)
$$

雖然在漸近意義上與 Method 2 同階，但運算量大約是 FFT-based 方法的 **3 倍**，因此除非取樣條件無法滿足 $\Delta_t \Delta_f = \dfrac{1}{2N}$，否則優先選用 Method 2。

---

## 6. 課堂討論：為何遞迴法（Recursive Method）無法用於 WDF？

[▶ 19:04](https://youtu.be/oQZynYYNbXI?t=1144)

【課堂討論】老師總結：WDF 的數位實作幾乎與 STFT 一模一樣，STFT 可以用的方法經過微調後大多也能套用到 WDF——**唯獨有一個方法可以用在特定形態的 STFT，卻完全沒辦法用在 WDF**。老師問同學：STFT 四個實作方法（Direct、FFT-based、Recursive、Chirp-Z）中，哪一個無法用於 WDF？

同學正確答出：**遞迴法（recursive method）**！

[▶ 19:34](https://youtu.be/oQZynYYNbXI?t=1174) **原因解析**：
- 遞迴法雖然計算極快，但**適用限制最嚴苛**——它不只僅適用於 STFT，甚至**只適用於矩形視窗的 STFT（rec-STFT）**（`TFW4.pdf` p. 124）：只有在矩形窗下，相鄰兩個時刻 $n - 1$ 與 $n$ 的求和項高度重疊且權重皆為 $1$，才能把 $X\left(n\Delta_t, m\Delta_f\right)$ 寫成「前一步 $X\left(\left(n-1\right)\Delta_t, m\Delta_f\right)$ 減去離開視窗的一點、加上新進入視窗的一點」。
- 一旦視窗不是矩形窗，或者像 WDF 這樣被轉換的函數不是訊號本身 $x\left(p\Delta_t\right)$、而是**訊號自相關函數（signal auto-correlation function）** $x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right)$——當 $n$ 往前移動一格變成 $n + 1$ 時，所有對稱配對乘積全部改變，不存在「只差首尾兩項」的疊加結構——遞迴關係就徹底消失！

因此，STFT 的 4 種實作方法裡，**WDF 僅能使用 Direct、FFT-based、Chirp-Z 三種，唯獨 Recursive method 無法使用**。

（[▶ 20:05](https://youtu.be/oQZynYYNbXI?t=1205) 老師宣布先休息十分鐘，下節課繼續，本集結束。）

---

## 7. 一頁速查表

### WDF 數位實作核心公式與推導關鍵

| 項目 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 變數代換離散化（`TFW5.pdf` p. 152） | $W_x\!\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t \sum_{p=-Q}^{Q} x\!\left(\left(n+p\right)\Delta_t\right) x^*\!\left(\left(n-p\right)\Delta_t\right) e^{-j 4\pi m p \Delta_t \Delta_f}$ | 令 $\tau' = \tau/2$ 避免出現半取樣點 $\frac{1}{2}\Delta_t$；代價是係數變成 $2$ 與 $4\pi$ |
| 時限訊號的時變半寬 $Q\left(n\right)$（`TFW5.pdf` pp. 153–155） | $Q\left(n\right) = \min\!\left(n_2 - n,\; n - n_1\right)$，$n \in \left[n_1, n_2\right]$ | 同時要求 $n\pm p \in \left[n_1, n_2\right]$；$Q$ 為到左右邊界的較小距離，呈三角形分布（中央最大 $Q_{\max} \approx T/2$，邊界外 $Q < 0$ 為空集合） |
| FFT 取樣條件與 $N$ 下限（`TFW5.pdf` p. 156） | $\Delta_t \Delta_f = \dfrac{1}{2N}$，$N \ge 2Q_{\max} + 1 = T$ | 須消去 $4\pi$ 中的因子 $2$ 才能湊出 $e^{-j \frac{2\pi mp}{N}}$；$N$ 被訊號總長度 $T$ 綁死 |
| FFT 變數代換與補零（`TFW5.pdf` p. 156） | $q = p + Q$，$W_x\!\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t\, e^{j \frac{2\pi m Q}{N}} \mathrm{DFT}_N\!\left\{c_1\left(q\right)\right\}$ | $c_1\left(q\right) = x\!\left(\left(n+q-Q\right)\Delta_t\right) x^*\!\left(\left(n-q+Q\right)\Delta_t\right)$（$0\le q \le 2Q$），其餘 $2Q+1 \le q \le N-1$ 補零 |
| Chirp-Z 配方法分解（`TFW5.pdf` p. 158） | $e^{-j 4\pi m p \Delta_t \Delta_f} = e^{-j 2\pi m^2 \Delta_t \Delta_f} e^{-j 2\pi p^2 \Delta_t \Delta_f} e^{j 2\pi \left(p-m\right)^2 \Delta_t \Delta_f}$ | 由 $-2mp = -m^2 - p^2 + \left(p-m\right)^2$ 同乘 $2\pi$；轉為「乘 chirp → 卷積 → 乘 chirp」三步驟 |

### WDF 三種實作演算法比較（`TFW5.pdf` pp. 155–159）

| 方法 | 主要限制條件 | 運算複雜度 | 特色與評語 |
|---|---|---|---|
| **Method 1：Direct（暴力法）** | 訊號須時限（＋ $\Delta_t < \frac{1}{2\Omega}$） | $\dfrac{T^2 F}{2} = \mathcal{O}\!\left(T^2 F\right)$ | $2Q+1$ 平均為 $\frac{T+1}{2} \approx \frac{T}{2}$；$T$ 大時 $T^2 F$ 極度緩慢 |
| **Method 2：DFT / FFT** | $\Delta_t \Delta_f = \dfrac{1}{2N}$，$N \ge T$（＋ $\Delta_t < \frac{1}{2\Omega}$） | $\mathcal{O}\!\left(T N \log N\right)$（實際 $\gtrsim \mathcal{O}\!\left(T^2 \log T\right)$） | 最常用、最快；一次 FFT 算完所有頻率故無 $F$，但 $N \ge T$ 仍比 STFT 慢 |
| **Method 3：Chirp-Z** | 不需 $\Delta_t \Delta_f = \dfrac{1}{2N}$ | $\approx 3 T N \log N = \mathcal{O}\!\left(T N \log N\right)$ | 每次線性卷積需 3 次 FFT，運算量約為 Method 2 的 3 倍 |
| **Recursive（不可用）** | — | **不適用** | 自相關核 $x\left(\left(n+p\right)\Delta_t\right) x^*\left(\left(n-p\right)\Delta_t\right)$ 不具備相鄰時刻只差首尾兩項的遞迴關係 |

### WDF 與 STFT 實作對照

| 比較面向 | STFT | WDF |
|---|---|---|
| 無限長訊號能否直接實作 | 可（靠有限寬度 window 截斷） | **不可**（無 window，須假設時限訊號） |
| 求和半寬 $Q$ | 固定常數（由 window 寬度決定） | $Q\left(n\right) = \min\!\left(n_2-n,\, n-n_1\right)$ 隨 $n$ 變化 |
| FFT 取樣關係 | $\Delta_t \Delta_f = \dfrac{1}{N}$ | $\Delta_t \Delta_f = \dfrac{1}{2N}$ |
| FFT 長度 $N$ 下限 | $N \ge 2Q + 1$（與訊號長度 $T$ 無關） | $N \ge 2Q_{\max} + 1 = T$（隨 $T$ 線性增大） |
| Chirp-Z 二次相位係數 | $\pi$ | $2\pi$ |
| 可否用 Recursive Method | 僅 rec-STFT 可用 | **完全不可用** |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 無視窗導致無限長訊號難實作、$Q_{\max} \approx T/2$ 使運算極慢 | 第 14 集（`TFW5.pdf` V-G、V-H pp. 167–174）引入**加窗韋格納分布（Windowed WDF / Pseudo Wigner-Ville Distribution）**，乘上時限遮罩 $w\left(\tau\right)$ 把 $Q$ 壓回常數 $\dfrac{B}{2\Delta_t}$，同時加速運算並抑制交叉項 |
| WDF 與 STFT 計算量與清晰度的取捨 | Ch. VI（`TFW6.pdf` pp. 177–208）Cohen's Class 與 Gabor-Wigner Transform（GWT）如何在清晰度、去交叉項與計算效率之間取得平衡 |

---

## 附：本集一句話總結

> **因為 WDF 沒有視窗函數，不僅必須依賴時限假設讓求和半寬變成隨位置變化的三角形 $Q\left(n\right) = \min\!\left(n_2-n,\, n-n_1\right)$，而且變數代換 $\tau' = \tau/2$ 讓 FFT 取樣條件改為 $\Delta_t \Delta_f = \dfrac{1}{2N}$、長度被迫滿足 $N \ge T$（且無法用遞迴法），導致即便套用 FFT 或 Chirp-Z 加速，WDF 的實際運算時間仍顯著大於 STFT。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/18-1 錄影逐字稿（whisper large-v3-turbo，20:20）與講義 `TFW5.pdf`、`TFW_Write3.pdf` 整理。*
