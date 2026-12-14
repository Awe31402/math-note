---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 12
lecture: 10/11-3（第五週第三節）
date: 10/11
video: https://youtu.be/tPMOQ4D01Xw
notes: 講義 `TFW5.pdf`（V. Wigner Distribution Function）pp. 144–156（筆跡檔 `TFW_Write3.pdf` pp. 146, 150–156）；對照 `TFW3.pdf` pp. 96–97
---

# 第 12 集 · 10/11-3：Wigner 分布的非線性交互項、模擬實例與數位實作基礎 [▶ 影片](https://youtu.be/tPMOQ4D01Xw)

← 上一集：[11](11-wigner-distribution-definition-and-examples.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[13](13-wdf-fast-algorithms.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 12 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（52:47，whisper large-v3-turbo）＋ 講義 `TFW5.pdf` pp. 144–156、`TFW_Write3.pdf` pp. 146, 150–156、`TFW3.pdf` pp. 96–97
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「Wigner 分布」常聽成「維格納／瑋格納／韋格納／尾根拉／維克拉／維格拉分析／分布／登錄／科目」，「STFT（Short-Time Fourier Transform）」聽成「休泰複裂存縫／Short-Tile Clear Support／修泰伏理核准控」，「Gabor transform」聽成「根本存縫／GAPER 存貨／CAMBER 承諷／Gaben 存縫／基本存分」，「auto-correlation function」聽成「AUTOCOR 輪行翻訊／Auto-Coloration／autocolution 番群／AutoBorneging 發行／歐多可侖性番群」，「cross-correlation」聽成「Close Collection／cost collection」，「auto term / cross term」聽成「Auto-Turn／歐多推／Costent／Costment／頭史特／Postein／Postum／偶爾斯特／靠時吞／多十分」，「測不準原理」聽成「側部組員／測不准原點」，「phase」聽成「face」，「chirp」聽成「Chill／Chimp／Chip-Lin」，「rectangular function」聽成「Lentangular／冷天高的番茄／detegra」，「recursive」聽成「理科型／旅科型／米科洗五」，「balanced / unbalanced form」聽成「Balance／unvalence 的縫」，「$\tau$ / $\tau'$」聽成「套／淘／燕／Top1／TiPi／Ti」，「$\Delta_t$ / $\Delta_f$」聽成「data t／βT／dataF」，「conjugation」聽成「cation／cannigation」，「upper / lower bound」聽成「UPPERBUN／upper bag／Low bar／ROBUN」，「direct implementation / brute force」聽成「Delete Illumination／The Rate of Immigration／Wood force major」，「aliasing effect」聽成「Elector Affair／AD 小貼／any effect」，「bandwidth（頻寬）」聽成「平方／頻繁／平凡／分比」，「time-limited」聽成「太粒密」，「time-reversal」聽成「Tite-reverse」，「$\Omega_x$ / $\Omega_s$」聽成「Om1／OmS」。以下正文一律依講義與筆跡檔還原為正確術語，不再逐處標註。

> 這一集承接上一集對 Wigner 分布函數（WDF）清晰度優勢的推導，正式進入 WDF 的核心缺陷與數位實作：先證明 WDF 為**非線性分布**，會產生虛假的**交互項（cross terms）**；接著透過五組 WDF 與 Gabor 轉換的模擬對比，說明連「單一成分但相位為三次以上多項式」也會產生 cross terms；後半段切入 **WDF 數位實作（Digital Implementation）**，比較 STFT 四種演算法在 WDF 上的適用性，完成 $\tau' = \tau/2$ 變數變換與有限支撐求和範圍 $p \in \left[-Q, Q\right]$ 的推導，並分析**方法一（直接實作法）**的 $\mathcal{O}\left(T^2 F\right)$ 複雜度與唯一防混疊限制條件，最後引出**方法二（DFT/FFT 法）**的關鍵條件 $\Delta_t \Delta_f = \dfrac{1}{2N}$。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 承上回顧：為何 WDF 能打破測不準原理的清晰度限制](#1-承上回顧為何-wdf-能打破測不準原理的清晰度限制)
- [2. WDF 是非線性分布：自項（Auto Terms）與交互項（Cross Terms）](#2-wdf-是非線性分布自項auto-terms與交互項cross-terms)
  - [2.1 線性運算的定義與平方類比](#21-線性運算的定義與平方類比)
  - [2.2 完整推導：兩個訊號相加時的四項展開](#22-完整推導兩個訊號相加時的四項展開)
- [3. WDF 與 Gabor 轉換的五個模擬實例比較](#3-wdf-與-gabor-轉換的五個模擬實例比較)
  - [3.1 雙成分訊號 f(t) = s(t) + r(t)：高清晰度與 Cross Terms 的強烈對比](#31-雙成分訊號-ft--st--rt高清晰度與-cross-terms-的強烈對比)
  - [3.2 餘弦訊號 cos(2πt)：看似單一式子實為雙成分](#32-餘弦訊號-cos2πt看似單一式子實為雙成分)
  - [3.3 矩形函數：邊緣高頻與高精細度](#33-矩形函數邊緣高頻與高精細度)
  - [3.4 三次相位訊號：為何單一成分也會產生 Cross Terms](#34-三次相位訊號為何單一成分也會產生-cross-terms)
  - [3.5 高斯函數：超越 Gabor 的極致能量集中度](#35-高斯函數超越-gabor-的極致能量集中度)
  - [3.6 模擬實例小結：WDF 的適用邊界](#36-模擬實例小結wdf-的適用邊界)
- [4. WDF 的數位實作：演算法篩選與變數變換離散化](#4-wdf-的數位實作演算法篩選與變數變換離散化)
  - [4.1 四種快速演算法中，哪一種無法用於 WDF？](#41-四種快速演算法中哪一種無法用於-wdf)
  - [4.2 變數變換 τ' = τ/2 與均衡取樣離散化](#42-變數變換-τ--τ2-與均衡取樣離散化)
- [5. 有限時間支撐下的求和範圍推導](#5-有限時間支撐下的求和範圍推導)
  - [5.1 無窗函數的困境與有限時間假設](#51-無窗函數的困境與有限時間假設)
  - [5.2 聯立不等式推導與 Q(n) 的物理意義](#52-聯立不等式推導與-qn-的物理意義)
  - [5.3 邊界外直接為零與 Q 的極值](#53-邊界外直接為零與-q-的極值)
- [6. 方法一：直接實作法（Direct Implementation）——複雜度與唯一限制條件](#6-方法一直接實作法direct-implementation複雜度與唯一限制條件)
  - [6.1 運算複雜度推導：O(T^2 F)](#61-運算複雜度推導ot2-f)
  - [6.2 唯一限制條件：防混疊與自相關函數的頻寬推導](#62-唯一限制條件防混疊與自相關函數的頻寬推導)
- [7. 引出方法二（DFT / FFT 法）：Δt Δf = 1/(2N) 的由來](#7-引出方法二dft--fft-法δt-δf--12n-的由來)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW5.pdf` 少約 20 頁，且 V-D 模擬實例的排列順序略有更動（課堂報的舊版 pp. 124–131 對應新版 `TFW5.pdf` pp. 144–151，其中舊版 p. 127 移至新版 p. 150、舊版 p. 130 移至新版 p. 151、舊版 p. 131 移至新版 p. 149；課堂提及的 Gabor 舊版 pp. 84–85 對應新版 `TFW3.pdf` pp. 96–97）。下表與正文一律依**影片實際講授順序**編排，並標註現行新版講義頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 回顧 WDF 打破測不準原理清晰度限制的原因 | [▶ 00:00](https://youtu.be/tPMOQ4D01Xw?t=0) | `TFW5.pdf` pp. 144–145（回顧） |
| V-C：WDF 非線性與 Auto Terms / Cross Terms 推導 | [▶ 02:08](https://youtu.be/tPMOQ4D01Xw?t=128) | `TFW5.pdf` p. 146；`TFW_Write3.pdf` p. 146 |
| V-D：五個 WDF vs. Gabor 模擬實例比較 | [▶ 08:07](https://youtu.be/tPMOQ4D01Xw?t=487) | `TFW5.pdf` pp. 150, 147, 148, 151, 149；`TFW_Write3.pdf` pp. 150–151；對照 `TFW3.pdf` pp. 96–97 |
| V-E：WDF 快速演算法篩選與 $\tau' = \tau/2$ 離散化 | [▶ 18:58](https://youtu.be/tPMOQ4D01Xw?t=1138) | `TFW5.pdf` p. 152；`TFW_Write3.pdf` p. 152 |
| 有限支撐訊號的求和上下界 $p \in \left[-Q, Q\right]$ 推導 | [▶ 25:55](https://youtu.be/tPMOQ4D01Xw?t=1555) | `TFW5.pdf` pp. 153–155；`TFW_Write3.pdf` pp. 153–155 |
| 方法一（直接實作法）：複雜度 $\mathcal{O}\left(T^2 F\right)$ 與防混疊條件 | [▶ 38:31](https://youtu.be/tPMOQ4D01Xw?t=2311) | `TFW5.pdf` p. 155；`TFW_Write3.pdf` p. 155 |
| 引出方法二（DFT/FFT 法）的關鍵條件 $\Delta_t\Delta_f = \dfrac{1}{2N}$ | [▶ 51:22](https://youtu.be/tPMOQ4D01Xw?t=3082) | `TFW5.pdf` p. 156（開頭）；`TFW_Write3.pdf` p. 156 |

---

## 1. 承上回顧：為何 WDF 能打破測不準原理的清晰度限制

[▶ 00:00](https://youtu.be/tPMOQ4D01Xw?t=0) 對應講義 `TFW5.pdf` pp. 144–145（回顧上一集 V-B）。

**Wigner 分布函數（Wigner Distribution Function, WDF）**與先前學過的**短時傅立葉轉換（Short-Time Fourier Transform, STFT）**最大不同之處在於「做傅立葉轉換的對象」：

- **STFT**：本質上仍與傳統傅立葉轉換（Fourier transform, FT）相近，是對**原始訊號乘上窗函數**後再做傅立葉轉換。因此它必然受到**測不準原理（uncertainty principle）**的制約——舉例來說，若對常數訊號 $x\left(t\right) = 1$ 的時頻結果很理想（能量緊貼 $t$ 軸），那麼對脈衝訊號 $\delta\left(t\right)$ 的時頻結果就會發散模糊；亦即沿著 $t$ 軸與沿著 $f$ 軸的清晰度無法兼得。
- **WDF**：傅立葉轉換的對象不是訊號本身，而是**訊號自相關函數（signal auto-correlation function）** $C_x\left(t, \tau\right) = x\left(t + \tau/2\right) x^*\left(t - \tau/2\right)$：
  $$
  W_x\left(t, f\right) = \int_{-\infty}^{\infty} x\!\left(t + \frac{\tau}{2}\right) x^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\, d\tau
  $$
  正因為對自相關函數做轉換，WDF 得以**打破測不準原理的限制**，讓某些訊號無論沿著 $t$ 軸或 $f$ 軸都能同時達到極高的清晰度——例如上一集推導過的 $x\left(t\right) = 1$（結果只在 $t$ 軸是一條細線 $\delta\left(f\right)$）與 $x\left(t\right) = \delta\left(t\right)$（結果只在 $f$ 軸是一條細線 $\delta\left(t\right)$）。

[▶ 02:08](https://youtu.be/tPMOQ4D01Xw?t=128) 然而，天下沒有白吃的午餐：WDF 雖然清晰度極高，卻也伴隨著一個非常致命的缺點與限制——它**不是線性運算**。

---

## 2. WDF 是非線性分布：自項（Auto Terms）與交互項（Cross Terms）

[▶ 02:08](https://youtu.be/tPMOQ4D01Xw?t=128) 對應講義 `TFW5.pdf` p. 146（課堂報舊版 p. 126）與筆跡檔 `TFW_Write3.pdf` p. 146。

### 2.1 線性運算的定義與平方類比

回顧數學與《信號與系統》中**線性（linear）**的定義：若系統對輸入 $x_1$ 的輸出為 $y_1$、對輸入 $x_2$ 的輸出為 $y_2$，則對任意常數 $\alpha, \beta$，輸入兩者的線性組合時，輸出必須滿足：

$$
x_1 \to y_1,\quad x_2 \to y_2 \quad\Longrightarrow\quad \alpha x_1 + \beta x_2 \to \alpha y_1 + \beta y_2
$$

[▶ 03:10](https://youtu.be/tPMOQ4D01Xw?t=190) WDF 並不滿足這項性質，因為它是一個**二次型（quadratic）**運算——把訊號與自身往相反方向平移後相乘，就像做平方一樣：

$$
\left(a + b\right)^2 = a^2 + b^2 + 2ab
$$

除了 $a^2$ 與 $b^2$ 各自獨立的貢獻外，還會冒出由 $a$ 與 $b$ 交互作用產生的交叉項 $2ab$。

### 2.2 完整推導：兩個訊號相加時的四項展開

[▶ 03:43](https://youtu.be/tPMOQ4D01Xw?t=223) 設合成訊號為兩個成分的線性組合：

$$
h\left(t\right) = \alpha g\left(t\right) + \beta s\left(t\right)
$$

將 $h\left(t\right)$ 代入 WDF 定義式：

$$
\begin{aligned}
W_h\left(t, f\right) &= \int_{-\infty}^{\infty} h\!\left(t + \frac{\tau}{2}\right) h^*\!\left(t - \frac{\tau}{2}\right) e^{-j 2\pi \tau f}\, d\tau \\
&= \int_{-\infty}^{\infty} \left[\alpha\, g\!\left(t + \frac{\tau}{2}\right) + \beta\, s\!\left(t + \frac{\tau}{2}\right)\right] \left[\alpha^* g^*\!\left(t - \frac{\tau}{2}\right) + \beta^* s^*\!\left(t - \frac{\tau}{2}\right)\right] e^{-j 2\pi \tau f}\, d\tau
\end{aligned}
$$

將兩個括號展開相乘，總共得到四項：

1. **第一項 × 第一項**：$\left|\alpha\right|^2 g\!\left(t + \dfrac{\tau}{2}\right) g^*\!\left(t - \dfrac{\tau}{2}\right)$（$g$ 的自相關函數乘上 $\left|\alpha\right|^2$）；
2. **第二項 × 第二項**：$\left|\beta\right|^2 s\!\left(t + \dfrac{\tau}{2}\right) s^*\!\left(t - \dfrac{\tau}{2}\right)$（$s$ 的自相關函數乘上 $\left|\beta\right|^2$）；
3. **第一項 × 第二項**：$\alpha \beta^*\, g\!\left(t + \dfrac{\tau}{2}\right) s^*\!\left(t - \dfrac{\tau}{2}\right)$；
4. **第二項 × 第一項**：$\alpha^* \beta\, g^*\!\left(t - \dfrac{\tau}{2}\right) s\!\left(t + \dfrac{\tau}{2}\right)$。

將前兩項與後兩項分開寫出，即得（`TFW_Write3.pdf` p. 146）：

$$
\begin{aligned}
W_h\left(t, f\right) &= \underbrace{\left|\alpha\right|^2 W_g\left(t, f\right) + \left|\beta\right|^2 W_s\left(t, f\right)}_{\text{auto terms（自項）}} \\
&\quad + \underbrace{\int_{-\infty}^{\infty} \left[\alpha\beta^*\, g\!\left(t + \frac{\tau}{2}\right) s^*\!\left(t - \frac{\tau}{2}\right) + \alpha^*\beta\, g^*\!\left(t - \frac{\tau}{2}\right) s\!\left(t + \frac{\tau}{2}\right)\right] e^{-j 2\pi \tau f}\, d\tau}_{\text{cross terms（交互項）}}
\end{aligned}
$$

- **自項（auto terms）**[▶ 06:20](https://youtu.be/tPMOQ4D01Xw?t=380)：前兩項分別是 $g$ 與 $s$ 各自的自相關函數做傅立葉轉換，也就是我們真正想看到的 $\left|\alpha\right|^2 W_g\left(t, f\right)$ 與 $\left|\beta\right|^2 W_s\left(t, f\right)$。
- **交互項（cross terms）**[▶ 07:05](https://youtu.be/tPMOQ4D01Xw?t=425)：後兩項的積分核心不再是同一函數與自己相乘，而是一個來自 $g$、一個來自 $s$，稱為**互相關函數（cross-correlation function）**；經傅立葉轉換後產生的結果稱為**交互項（cross terms）**。

**實務後果**[▶ 07:37](https://youtu.be/tPMOQ4D01Xw?t=457)：由於 WDF 是非線性的，當訊號由多個成分相加時，時頻圖上除了原本的成分外，還會憑空冒出 cross terms，造成**時頻分析的誤判**（把原本不存在的成分誤認為訊號頻率）。

---

## 3. WDF 與 Gabor 轉換的五個模擬實例比較

[▶ 08:07](https://youtu.be/tPMOQ4D01Xw?t=487) 對應講義 `TFW5.pdf` pp. 147–151（V-D Examples of the WDF）與筆跡檔 `TFW_Write3.pdf` pp. 150–151。本節依影片講解順序逐一對比 WDF 與 Gabor 轉換的模擬結果。

### 3.1 雙成分訊號 f(t) = s(t) + r(t)：高清晰度與 Cross Terms 的強烈對比

[▶ 08:07](https://youtu.be/tPMOQ4D01Xw?t=487) 對應 `TFW5.pdf` p. 150（課堂報舊版 p. 127）與 `TFW_Write3.pdf` p. 150。考慮由兩個線性 chirp 成分相加而成的訊號：

$$
\begin{aligned}
s\left(t\right) &= \exp\!\left(\frac{j t^2}{10} - j 3t\right) \quad \text{for } -9 \le t \le 1,\qquad s\left(t\right) = 0 \text{ otherwise}, \\
r\left(t\right) &= \exp\!\left(\frac{j t^2}{2} + j 6t\right) \exp\!\left[-\frac{\left(t - 4\right)^2}{10}\right], \\
f\left(t\right) &= s\left(t\right) + r\left(t\right).
\end{aligned}
$$

與先前 Gabor 轉換章節的同一組訊號（`TFW3.pdf` pp. 96–97，課堂報舊版 pp. 84–85）比較：

| 測試對象 | Gabor 轉換（`TFW3.pdf` pp. 96–97） | WDF（`TFW5.pdf` p. 150） |
|---|---|---|
| 單獨分析 $s\left(t\right)$ 或 $r\left(t\right)$ | 能量較發散，線條粗糊 | 能量極度集中，線條非常清晰銳利 |
| 合成訊號 $s\left(t\right) + r\left(t\right)$ | 因 Gabor 為**線性**運算，結果即是兩張圖直接相加，兩成分中間乾乾淨淨 | 除了原本兩條清晰軌跡外，在兩成分**正中間**冒出一大片劇烈震盪的虛假紋理（**cross terms**） |

[▶ 10:12](https://youtu.be/tPMOQ4D01Xw?t=612) 這個例子鮮明地點出 WDF 的兩面刃特性：**最主要的優點是清晰度高，最主要的缺點則是多成分產生的 cross terms 問題**。

### 3.2 餘弦訊號 cos(2πt)：看似單一式子實為雙成分

[▶ 10:45](https://youtu.be/tPMOQ4D01Xw?t=645) 對應 `TFW5.pdf` p. 147（課堂報舊版 p. 128）。考慮單純的餘弦訊號：

$$
x\left(t\right) = \cos\!\left(2\pi t\right) = \frac{1}{2}\left(e^{j 2\pi t} + e^{-j 2\pi t}\right)
$$

雖然看起來只有一個函數式，但以歐拉公式展開後，它嚴格來講包含 $f = +1\text{ Hz}$ 與 $f = -1\text{ Hz}$ **兩個複指數成分**：

- **優點**：在 $f = +1$ 與 $f = -1$ 處，WDF 呈現兩條極細的水平亮線，清晰度遠勝 Gabor 轉換的粗白帶。
- **缺點**：在 $f = +1$ 與 $f = -1$ 的正中間（即 $f = 0$ 附近），出現了一整排黑白相間的震盪 **cross terms**。這並不代表餘弦訊號含有 $f = 0$ 的直流成分，而是正負頻率兩項交互干擾造成的假象。

### 3.3 矩形函數：邊緣高頻與高精細度

[▶ 11:48](https://youtu.be/tPMOQ4D01Xw?t=708) 對應 `TFW5.pdf` p. 148（課堂報舊版 p. 129），其中 $\Pi$ 為矩形函數（rectangular function），中心在 $t = 5$、寬度為 $4$（支撐區間 $t \in \left[3, 7\right]$）：

- **能量集中度**：由於是單一成分，WDF 遠比 Gabor 轉換清晰，更忠實呈現出矩形函數在平坦區間內能量高度集中於 $f = 0$ 附近、其餘頻率幾乎無能量的特徵。
- **邊緣高頻效應**[▶ 12:20](https://youtu.be/tPMOQ4D01Xw?t=740)：觀察左右兩個邊緣（$t = 3$ 與 $t = 7$）附近，能量明顯往高頻方向偏移／展開，反映不連續跳變處含有大量高頻成分；這與 Gabor 轉換反映的物理現象一致，但 WDF 的精細度高出許多。

### 3.4 三次相位訊號：為何單一成分也會產生 Cross Terms

[▶ 13:21](https://youtu.be/tPMOQ4D01Xw?t=801) 對應 `TFW5.pdf` p. 151（課堂報舊版 p. 130）與 `TFW_Write3.pdf` p. 151。

先前在 `TFW5.pdf` pp. 144–145（課堂報舊版 pp. 124–125）舉過的理想單一成分範例，其相位多項式最高只到**二次式**（0 次常數、1 次複指數、2 次線性 chirp）。那麼當單一成分的相位變成**三次（含）以上多項式**時，WDF 還會理想嗎？

考慮三次相位訊號：

$$
x\left(t\right) = \exp\!\left(\frac{j}{2}\left(t - 5\right)^3 - j 6\pi t\right)
$$

【課堂討論】[▶ 13:53](https://youtu.be/tPMOQ4D01Xw?t=833) 老師請同學計算該訊號的瞬時頻率（相位微分除以 $2\pi$）。令相位 $\phi\left(t\right) = \dfrac{1}{2}\left(t - 5\right)^3 - 6\pi t$：

$$
\phi'\left(t\right) = \frac{3}{2}\left(t - 5\right)^2 - 6\pi
$$

除以 $2\pi$，得瞬時頻率為一個開口向上的**二次多項式**（微笑拋物線）：

$$
f_{\text{inst}}\left(t\right) = \frac{\phi'\left(t\right)}{2\pi} = \frac{3\left(t - 5\right)^2}{4\pi} - 3
$$

- 在頂點 $t = 5$ 時，瞬時頻率達到最低值 $f_{\text{inst}}\left(5\right) = -3\text{ Hz}$；
- 離 $t = 5$ 越遠，瞬時頻率呈拋物線往正頻率攀升（例如 $t = 0$ 或 $t = 10$ 時，$f_{\text{inst}} = \dfrac{75}{4\pi} - 3 \approx +2.97\text{ Hz}$）。

> ⚠️ 待確認：[▶ 14:31](https://youtu.be/tPMOQ4D01Xw?t=871) 學生口頭報出微分結果時，離麥克風較遠導致 whisper 轉為「3P減50方除以2P減掉2P 減掉3P」；隨後老師明確補充確認後項「$-6\pi t$ 微分變 $-6\pi$，除以 $2\pi$ 變成 $-3$」（whisper 亦漏負號並將 $\pi$ 聽成 P），故推導公式依 `TFW5.pdf` p. 151 確認為 $\dfrac{3\left(t-5\right)^2}{4\pi} - 3$，唯學生原始作答措辭待確認。

[▶ 15:02](https://youtu.be/tPMOQ4D01Xw?t=902) 比較模擬結果（`TFW5.pdf` p. 151）：
- **Gabor 轉換**：雖然線條較粗、清晰度有限，但忠實描繪出這條開口向上的微笑拋物線。
- **WDF**：「爆掉了！」在微笑拋物線的凹面內部（曲線正上方中間區域）塞滿了密密麻麻的震盪條紋——這些同樣是 **cross terms**！

【口頭】[▶ 16:21](https://youtu.be/tPMOQ4D01Xw?t=981) **物理直覺（為何單一成分也會出現 cross terms？）**：
務必記住，WDF **不是只有兩個以上成分才會出現 cross terms**！一條彎曲的拋物線可以視為無數小段直線（局部線性 chirp）拼接組合而成；拋物線左半段的直線與右半段的直線之間會彼此交互作用，進而在兩段直線之間（也就是彎曲線的內側）產生大量 cross terms！因此只要訊號相位為**三次、四次或更高階多項式**（瞬時頻率軌跡為曲線而非直線），即使只有單一成分，WDF 依然會產生 cross terms。

> 【講義補充】筆跡檔 `TFW_Write3.pdf` p. 151 上方以紅字標註了 `windowed WDF`（加窗 WDF，即後續章節用來抑制此類 cross terms 的變體），本集課堂尚未展開。

### 3.5 高斯函數：超越 Gabor 的極致能量集中度

[▶ 17:24](https://youtu.be/tPMOQ4D01Xw?t=1044) 對應 `TFW5.pdf` p. 149（課堂報舊版 p. 131）。考慮中心在 $t = 5$ 的高斯函數（Gaussian function）：

$$
x\left(t\right) = \exp\!\left[-\pi\left(t - 5\right)^2\right], \qquad e^{-\pi t^2} \xrightarrow{\text{FT}} e^{-\pi f^2}
$$

高斯函數滿足測不準原理的下限，是所有函數中時頻分布面積最小的訊號。對它同時做 Gabor 轉換與 WDF 可見：
- Gabor 轉換的亮點仍略顯分散（因為還額外乘上一次高斯窗函數，相當於在時頻平面上再做一次平滑展寬）；
- WDF 的結果則極度集中，只在 $\left(t, f\right) = \left(5, 0\right)$ 處留下一個面積更小的清晰亮點。

### 3.6 模擬實例小結：WDF 的適用邊界

[▶ 18:27](https://youtu.be/tPMOQ4D01Xw?t=1107) 綜合以上五個範例：
- **WDF 表現極佳**：**單一成分**，且相位為**二次多項式以下**（瞬時頻率為常數或直線）。
- **WDF 產生 Cross Terms**：**兩個以上成分**相加，或雖為單一成分但相位為**三次多項式以上**（瞬時頻率為曲線）。

---

## 4. WDF 的數位實作：演算法篩選與變數變換離散化

[▶ 18:58](https://youtu.be/tPMOQ4D01Xw?t=1138) 對應講義 `TFW5.pdf` p. 152（V-E Digital Implementation of the WDF）與筆跡檔 `TFW_Write3.pdf` p. 152。

### 4.1 四種快速演算法中，哪一種無法用於 WDF？

[▶ 19:32](https://youtu.be/tPMOQ4D01Xw?t=1172) 先前在 STFT 章節（`TFW4.pdf`）介紹過四種實作演算法：
1. 直接實作法（Direct Implementation）
2. 基於 FFT / DFT 的方法（FFT-Based Method）
3. 遞迴法（Recursive Method）
4. Chirp-Z 轉換法（Chirp-Z Transform Method）

【課堂討論】[▶ 20:07](https://youtu.be/tPMOQ4D01Xw?t=1207) 老師問同學：這四種方法稍作修改幾乎都能套用到 WDF，唯獨**哪一種方法不能用在 WDF 上？**

同學正確答出：**第三種——遞迴法（Recursive Method）**！

**原因**[▶ 20:38](https://youtu.be/tPMOQ4D01Xw?t=1238)：
- 遞迴法僅適用於**矩形窗 STFT**——當窗函數在非零區間內值恆為 $1$ 時，第 $n$ 個時間點與第 $n - 1$ 個時間點的求和只差最左與最右兩端各一項，因此兩者之間存在簡單的遞迴關係。
- 一旦換成其他非矩形窗函數，或像 WDF 一樣被積函數改為訊號自相關函數 $x\left(t + \tau/2\right) x^*\left(t - \tau/2\right)$ 時，相鄰兩點 $n$ 與 $n - 1$ 對應的每一項乘積都會全部改變，不再存在明顯的遞迴關係。

因此，WDF 可採用的數位實作演算法為**其餘三種**：直接實作法、DFT/FFT 法與 Chirp-Z 轉換法。

### 4.2 變數變換 τ' = τ/2 與均衡取樣離散化

[▶ 21:40](https://youtu.be/tPMOQ4D01Xw?t=1300) 要把連續的 WDF 搬到數位電腦上計算，第一步同樣是**取樣（sampling）**。

【口頭】如同 STFT 有均衡（balanced）與非均衡（unbalanced）兩種取樣形式，WDF 其實也能採用 unbalanced form（讓輸出時間間隔與輸入取樣間隔不同）；但為了便於講解，本處先討論 **balanced form**，令輸入時間軸與輸出時間軸共用取樣間隔 $\Delta_t$，頻率軸取樣間隔為 $\Delta_f$。

#### 為何不能直接令 $\tau = p\Delta_t$？

[▶ 22:45](https://youtu.be/tPMOQ4D01Xw?t=1365) 觀察連續 WDF 定義式中的 $x\!\left(t + \dfrac{\tau}{2}\right)$ 與 $x^*\!\left(t - \dfrac{\tau}{2}\right)$：
- 如果直接對 $\tau$ 取樣令 $\tau = p\Delta_t$，代入後就會出現 $\dfrac{p\Delta_t}{2}$，導致我們需要讀取**半個取樣間隔**位置上的訊號值！
- 但在實際應用中，輸入訊號的取樣間隔已經固定（例如標準音訊檔的取樣頻率固定為 $44{,}100\text{ Hz}$，即 $\Delta_t = \dfrac{1}{44100}\text{ s}$），電腦裡根本沒有半格位置的樣本點，處理起來極為棘手。

> ⚠️ 逐字稿缺字：[▶ 23:15](https://youtu.be/tPMOQ4D01Xw?t=1395) 原字幕誤記「聲音信號取暗間隔就已經是 44,100%」，正確語意為取樣頻率固定為 $44{,}100\text{ Hz}$（對應取樣間隔 $\Delta_t = \dfrac{1}{44100}\text{ s}$）。

#### Step 1：變數變換消除分母 $2$

[▶ 23:51](https://youtu.be/tPMOQ4D01Xw?t=1431) 定義新積分變數：

$$
\tau' = \frac{\tau}{2} \quad\Longleftrightarrow\quad \tau = 2\tau',\qquad d\tau = 2\,d\tau'
$$

代入原 WDF 積分式：
- $t + \dfrac{\tau}{2} \to t + \tau'$，$t - \dfrac{\tau}{2} \to t - \tau'$；
- 指數項 $e^{-j 2\pi \tau f} \to e^{-j 4\pi \tau' f}$（原本的 $2\pi$ 變成 **$4\pi$**！）；
- 微分元 $d\tau \to 2\,d\tau'$（積分前面多出一個常數倍數 **$2$**！）。

整理得改寫後的連續 WDF：

$$
W_x\left(t, f\right) = 2 \int_{-\infty}^{\infty} x\!\left(t + \tau'\right) x^*\!\left(t - \tau'\right) e^{-j 4\pi \tau' f}\, d\tau'
$$

#### Step 2：均勻取樣離散化

[▶ 24:51](https://youtu.be/tPMOQ4D01Xw?t=1491) 現在對三個變數同步取樣：

$$
t = n\Delta_t, \qquad f = m\Delta_f, \qquad \tau' = p\Delta_t
$$

代入上式，並將積分 $\int_{-\infty}^{\infty} \cdots\, d\tau'$ 換為求和 $\sum_{p=-\infty}^{\infty} \cdots\, \Delta_t$（筆跡檔 `TFW_Write3.pdf` p. 152 特以紅筆圈出 $d\tau' \to \Delta_t$，實作時切勿漏乘）：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2 \sum_{p=-\infty}^{\infty} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) \exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right) \Delta_t
$$

如此一來，所有訊號索引 $\left(n + p\right)$ 與 $\left(n - p\right)$ 都是整數，完美對齊既有的數位取樣點！

---

## 5. 有限時間支撐下的求和範圍推導

[▶ 25:55](https://youtu.be/tPMOQ4D01Xw?t=1555) 對應講義 `TFW5.pdf` pp. 153–155 與筆跡檔 `TFW_Write3.pdf` pp. 153–155。

### 5.1 無窗函數的困境與有限時間假設

在 STFT 中，雖然離散化後的初始求和範圍也是 $p = -\infty$ 到 $+\infty$，但因為 STFT 有一個有限寬度的窗函數 $w\left(t\right)$（$\left|t\right| > B$ 時為 $0$），只要令 $Q = B / \Delta_t$，就能立刻把求和範圍縮減為固定寬度的 $\left[n - Q, n + Q\right]$。

但 **WDF 沒有窗函數**！因此：
- 若輸入訊號 $x\left(t\right)$ 不是**時間受限（time-limited）**的訊號，求和範圍從 $-\infty$ 到 $+\infty$，數位電腦根本無法實作（`TFW5.pdf` p. 152：`When x(t) is not a time-limited signal, it is hard to implement.`）。
- [▶ 27:27](https://youtu.be/tPMOQ4D01Xw?t=1647) 不過實際處理的訊號通常有起訖時間。假設 $x\left(t\right)$ 只在有限區間內非零：
  $$
  x\left(t\right) = 0 \qquad \text{for } t < n_1 \Delta_t \text{ and } t > n_2 \Delta_t
  $$
  （即僅在 $\left[n_1\Delta_t,\, n_2\Delta_t\right]$ 內不為 $0$。）

> ⚠️ 逐字稿缺字：[▶ 27:57](https://youtu.be/tPMOQ4D01Xw?t=1677) 原字幕誤記「它就只有在 N1DataT 到 N2DataT 之間不為 1 的話」，應為「不為 $0$」。

### 5.2 聯立不等式推導與 Q(n) 的物理意義

[▶ 28:27](https://youtu.be/tPMOQ4D01Xw?t=1707) 固定時間索引 $n$，觀察求和項中的乘積 $x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right)$。只要這兩個因子有任何一個掉出 $\left[n_1, n_2\right]$ 之外，乘積就會變成 $0$。因此乘積不為 $0$ 的必要條件是**兩者同時落在 $\left[n_1, n_2\right]$ 內**：

1. 由 $n_1 \le n + p \le n_2$，兩邊同減 $n$：
   $$
   n_1 - n \le p \le n_2 - n
   $$
2. 由 $n_1 \le n - p \le n_2$，兩邊同減 $n$ 得 $n_1 - n \le -p \le n_2 - n$，再同乘 $-1$（不等號方向反轉，上下界對調）：
   $$
   n - n_2 \le p \le n - n_1
   $$

[▶ 31:07](https://youtu.be/tPMOQ4D01Xw?t=1867) 要同時滿足以上兩個不等式（取交集），$p$ 的**下界（lower bound）**必須取兩個下界的**最大值**，**上界（upper bound）**必須取兩個上界的**最小值**：

$$
\max\!\left(n_1 - n,\; n - n_2\right) \le p \le \min\!\left(n_2 - n,\; n - n_1\right)
$$

[▶ 31:40](https://youtu.be/tPMOQ4D01Xw?t=1900) 仔細觀察左右兩邊的括號內容：
- $n_1 - n = -\left(n - n_1\right)$
- $n - n_2 = -\left(n_2 - n\right)$

兩組數字剛好**正負號完全相反**！利用實數性質 $\max\left(-a, -b\right) = -\min\left(a, b\right)$（課堂數值例，`TFW_Write3.pdf` p. 153：$\max\left(-3, -5\right) = -3 = -\min\left(3, 5\right)$），下界可改寫成上界加負號：

$$
-\min\!\left(n_2 - n,\; n - n_1\right) \le p \le \min\!\left(n_2 - n,\; n - n_1\right)
$$

[▶ 37:29](https://youtu.be/tPMOQ4D01Xw?t=2249) 定義半求和寬度 $Q$：

$$
Q = \min\!\left(n_2 - n,\; n - n_1\right)
$$

便得到可供電腦實作的有限求和 WDF 公式（`TFW5.pdf` p. 155）：

$$
W_x\left(n\Delta_t, m\Delta_f\right) = 2 \sum_{p=-Q}^{Q} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) \exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right) \Delta_t
$$

**幾何與物理意義**[▶ 33:44](https://youtu.be/tPMOQ4D01Xw?t=2024)（`TFW5.pdf` p. 154）：
- $\left(n - n_1\right)\Delta_t$ 是目前時間點 $n\Delta_t$ 距離**左邊界** $n_1\Delta_t$ 的距離；
- $\left(n_2 - n\right)\Delta_t$ 是目前時間點 $n\Delta_t$ 距離**右邊界** $n_2\Delta_t$ 的距離；
- 因此 $Q = \min\left(n_2 - n,\, n - n_1\right)$ 就是**時間點 $n$ 距離左右兩邊界較近那一側的點數**！

> **與 STFT 的關鍵差異**[▶ 37:29](https://youtu.be/tPMOQ4D01Xw?t=2249)：在 STFT 中，$Q = \left\lfloor B / \Delta_t \right\rfloor$ 由窗寬決定，是一個**固定常數**；在 WDF 中，$Q = \min\left(n_2 - n,\, n - n_1\right)$ **會隨著時間點 $n$ 而動態改變**！

### 5.3 邊界外直接為零與 Q 的極值

1. **$Q$ 的最大值出現在何處？**【課堂討論】[▶ 34:48](https://youtu.be/tPMOQ4D01Xw?t=2088)
   - 當 $n$ 愈靠近左邊界 $n_1$ 或右邊界 $n_2$ 時，$Q$ 愈小（在端點 $n = n_1$ 或 $n = n_2$ 時，$Q = 0$，只剩 $p = 0$ 一項）。
   - 當 $n$ 剛好落在區間正中央 $n = \dfrac{n_1 + n_2}{2}$ 時，到左右邊界距離相等，$Q$ 達到最大值：
     $$
     Q_{\max} = \frac{n_2 - n_1}{2}
     $$
2. **訊號區間之外不需計算**[▶ 36:27](https://youtu.be/tPMOQ4D01Xw?t=2187)（`TFW5.pdf` p. 154）：
   - 若 $n < n_1$（則 $n - n_1 < 0$）或 $n > n_2$（則 $n_2 - n < 0$），都會導致 $Q < 0$。
   - 此時上界 $Q$ 為負、下界 $-Q$ 為正，沒有任何整數 $p$ 能滿足 $-Q \le p \le Q$（為空集合），因此直接得：
     $$
     W_x\left(n\Delta_t, m\Delta_f\right) = 0 \qquad \text{for } n < n_1 \text{ or } n > n_2
     $$
   - 例如若訊號僅分布在 $t \in \left[-10, 10\right]$，則 $t < -10$ 與 $t > 10$ 的區域完全不需要計算，結果恆為 $0$。

> ⚠️ 逐字稿缺字：[▶ 36:27](https://youtu.be/tPMOQ4D01Xw?t=2187)–[▶ 36:57](https://youtu.be/tPMOQ4D01Xw?t=2217) 原字幕誤記「N 比 Ny 還要小，或是 N 比 N2 來得小的話」以及「t 從負值到正值之間的話……t 小語實的時候要不要算呢？不需要；t 大語實的時候也不需要算」，正確應為「$n < n_1$ 或 $n > n_2$」以及「$t \in \left[-10, 10\right]$ 時，$t < -10$ 與 $t > 10$ 皆不需計算」。

---

## 6. 方法一：直接實作法（Direct Implementation）——複雜度與唯一限制條件

[▶ 38:31](https://youtu.be/tPMOQ4D01Xw?t=2311) 對應講義 `TFW5.pdf` p. 155 與筆跡檔 `TFW_Write3.pdf` p. 155。

直接利用雙層迴圈逐點計算上節的有限求和式，稱為**方法一：直接實作法（Direct Implementation，亦稱暴力法 brute force method）**。

### 6.1 運算複雜度推導：O(T^2 F)

[▶ 38:31](https://youtu.be/tPMOQ4D01Xw?t=2311) 假設在 $\left[n_1, n_2\right]$ 內總共有 $T = n_2 - n_1 + 1$ 個時間點，頻率軸總共有 $F$ 個頻率點。由於 $Q$ 會隨 $n$ 改變，我們用幾何面積求其平均值（`TFW_Write3.pdf` p. 155）：

1. **畫出 $Q\left(n\right)$ 的等腰三角形圖**：
   - 橫軸為 $n \in \left[n_1, n_2\right]$（底寬為 $n_2 - n_1 \approx T$）；
   - 縱軸為 $Q = \min\left(n_2 - n,\, n - n_1\right)$：在兩端點 $n = n_1, n_2$ 為 $0$，在正中央 $n = \dfrac{n_1 + n_2}{2}$ 達到頂點高度 $Q_{\max} = \dfrac{n_2 - n_1}{2} \approx \dfrac{T}{2}$。
2. **計算平均求和項數**：
   - 底為 $T$、高為 $\dfrac{T}{2}$ 的三角形，面積等價於底為 $T$、高為 $\dfrac{T}{4}$ 的矩形，故 $Q$ 的平均值約為 $\dfrac{T}{4}$。
   - 每個 $n$ 的求和指標 $p$ 從 $-Q$ 到 $+Q$，共有 $2Q + 1$ 項（在端點 $n = n_1, n_2$ 時 $2Q + 1 = 1$；在正中央時 $2Q + 1 = n_2 - n_1 + 1 = T$）。
   - 因此 $2Q + 1$ 的平均值為：
     $$
     \overline{2Q + 1} = \frac{1 + T}{2} \approx 2 \cdot \frac{T}{4} = \frac{T}{2}
     $$
     （相較於 $T$，常數 $1$ 微不足道可忽略。）

> ⚠️ 逐字稿缺字：[▶ 41:52](https://youtu.be/tPMOQ4D01Xw?t=2512) 原字幕誤記「4 分之 T 再乘以 2 就變成是 T……2Q 加 1 的平均值是不是就變成是那個 2 分之 1」，正確計算為 $\dfrac{T}{4} \times 2 = \dfrac{T}{2}$，且 $2Q + 1$ 的平均值為 $\dfrac{T}{2}$（緊接著 [▶ 42:25](https://youtu.be/tPMOQ4D01Xw?t=2545) 字幕已正確轉錄為「平均而言是差不多 2 分之 T 左右」）。

3. **總運算複雜度**【課堂討論】[▶ 42:25](https://youtu.be/tPMOQ4D01Xw?t=2545)：
   共有 $T$ 個時間點、$F$ 個頻率點，每一組 $\left(n, m\right)$ 平均須做 $\dfrac{T}{2}$ 次乘加，將三者相乘即得：
   $$
   \text{Complexity} = T \cdot F \cdot \frac{T + 1}{2} \approx \frac{T^2 F}{2} = \mathcal{O}\!\left(T^2 F\right)
   $$

【口頭】[▶ 43:31](https://youtu.be/tPMOQ4D01Xw?t=2611) **實務量級感**：這個數字非常龐大！以先前上課用過的 $7$ 萬多點音樂訊號（$T \approx 70{,}000$）為例，光是 $T^2$ 就高達 $4.9 \times 10^9$（49 億），再乘上頻率點數 $F$ 更是天文數字。

> ⚠️ 逐字稿缺字：[▶ 43:31](https://youtu.be/tPMOQ4D01Xw?t=2611) 原字幕誤記「T 等 C1 的話，T 等 C1 就變成 491」，正確為「$T$ 等於 $7$ 萬的話，$T^2$ 就變成 $49$ 億」。

### 6.2 唯一限制條件：防混疊與自相關函數的頻寬推導

【課堂討論】[▶ 43:31](https://youtu.be/tPMOQ4D01Xw?t=2611) 雖然直接實作法速度極慢，但它的好處和 STFT 的方法一相同——**限制條件非常少**！老師詢問同學唯一的限制條件是什麼，同學正確答出：**取樣間隔 $\Delta_t$ 不能太大，必須避免混疊效應（aliasing effect）**。

[▶ 44:50](https://youtu.be/tPMOQ4D01Xw?t=2690) 對應筆跡檔 `TFW_Write3.pdf` p. 155。由取樣定理，防混疊條件為：

$$
\Delta_t < \frac{1}{2\Omega}
$$

但這裡同樣要注意「**$\Omega$ 是誰的頻寬？**」——WDF 做傅立葉轉換的對象是訊號自相關函數 $x\!\left(t + \dfrac{\tau}{2}\right) x^*\!\left(t - \dfrac{\tau}{2}\right)$（以 $\tau$ 為自變數、$t$ 視為常數），因此 $\Omega$ 是此自相關函數對 $\tau$ 的頻寬。

以下逐步推導 $\Omega$ 與原始訊號 $x\left(\tau\right)$ 頻寬 $\Omega_x$ 之間的關係（註：課堂口頭偶將輸入訊號稱為 $s\left(t\right)$、頻寬記為 $\Omega_s$；筆跡檔 `TFW_Write3.pdf` p. 155 統一記為 $x\left(\tau\right)$ 與 $\Omega_x$）：

1. **原始訊號**：設 $x\left(\tau\right)$ 的頻寬為 $\Omega_x$。
2. **時間展寬（$\tau \to \dfrac{\tau}{2}$）**[▶ 46:23](https://youtu.be/tPMOQ4D01Xw?t=2783)：將自變數除以 $2$，相當於讓訊號在時域變動速度放慢為原來的一半（展寬 $2$ 倍）；依傅立葉轉換的縮放性質，時域變慢為 $\dfrac{1}{2}$ 倍，頻寬就縮減為原來的一半：
   $$
   \text{bandwidth of } x\!\left(\frac{\tau}{2}\right) = \frac{\Omega_x}{2}
   $$
3. **時間反轉、取共軛與平移**[▶ 47:30](https://youtu.be/tPMOQ4D01Xw?t=2850)：
   - **時間反轉（time reversal）**：將 $\dfrac{\tau}{2}$ 換為 $-\dfrac{\tau}{2}$ 在頻域上也僅對應頻譜反轉，**不影響頻寬**（取共軛亦不影響頻寬）。
   - **時間平移（time shift）**：加上常數 $t$ 在頻域上對應乘上單位振幅的複指數 $e^{j 2\pi f t}$，只改變相位不改變振幅支撐範圍，**不影響頻寬**。
   - 因此，兩個因子對 $\tau$ 的頻寬完全相同：
     $$
     \text{bandwidth of } x\!\left(t + \frac{\tau}{2}\right) = \frac{\Omega_x}{2}, \qquad \text{bandwidth of } x^*\!\left(t - \frac{\tau}{2}\right) = \frac{\Omega_x}{2}
     $$
4. **時域相乘 $=$ 頻域卷積**【課堂討論】[▶ 48:45](https://youtu.be/tPMOQ4D01Xw?t=2925)：
   把這兩個函數在 $\tau$ 域相乘，在頻域中對應兩者頻譜做卷積，總頻寬等於兩者頻寬相加（同一個頻寬相加即乘以 $2$）：
   $$
   \Omega = \frac{\Omega_x}{2} + \frac{\Omega_x}{2} = \Omega_x
   $$
5. **課堂結論**[▶ 50:19](https://youtu.be/tPMOQ4D01Xw?t=3019)：展寬變 $\dfrac{1}{2}$ 倍與自乘變 $2$ 倍剛好相互抵銷，故 $\Omega = \Omega_x$！因此直接實作法的**唯一限制條件**為：
   $$
   \Delta_t < \frac{1}{2\Omega_x}
   $$
   （除了這個條件之外，對 $\Delta_f$ 等其他參數皆無任何限制。）

> ⚠️ 待確認（數學細部核對）：以下**不是逐字稿內容**，是依變數變換 $\tau = 2\tau'$ 推論的——在離散化公式中，我們是對 $\tau' = \tau/2$ 以間隔 $\Delta_t$ 取樣（$\tau' = p\Delta_t$），對應原本 $\tau$ 軸的實際取樣間隔實為 $\Delta_\tau = 2\Delta_t$（亦即若改以 $\tau'$ 為自變數，$x\left(t+\tau'\right) x^*\left(t-\tau'\right)$ 的頻寬為 $2\Omega_x$，且離散和因指數含 $4\pi$ 而對 $f$ 具週期 $\dfrac{1}{2\Delta_t}$）；嚴格而言無混疊應要求 $\Delta_\tau < \dfrac{1}{2\Omega_x} \iff \Delta_t < \dfrac{1}{4\Omega_x}$。本集課堂與筆跡檔 `TFW_Write3.pdf` p. 155 皆直接將 $\Omega = \Omega_x$ 代入 $\Delta_t < \dfrac{1}{2\Omega}$ 得到 $\Delta_t < \dfrac{1}{2\Omega_x}$，未討論此 $2$ 倍係數，列於待確認清單供讀者留意。

---

## 7. 引出方法二（DFT / FFT 法）：Δt Δf = 1/(2N) 的由來

[▶ 51:22](https://youtu.be/tPMOQ4D01Xw?t=3082) 對應講義 `TFW5.pdf` p. 156（開頭）與筆跡檔 `TFW_Write3.pdf` p. 156。

除了慢速的直接實作法外，WDF 同樣可以套用**方法二（DFT / FFT 法）**與**方法三（Chirp-Z 轉換法）**來大幅加速。本集最後先點出將 WDF 離散和對齊標準 $N$ 點 DFT 時，與 STFT 最關鍵的一個差別：

- **回顧 STFT**：離散求和的指數項為 $\exp\!\left(-j 2\pi m p \Delta_t \Delta_f\right)$，為了對齊標準 DFT 的 $\exp\!\left(-j \dfrac{2\pi m p}{N}\right)$，我們令 $\Delta_t \Delta_f = \dfrac{1}{N}$。
- **對於 WDF**：離散求和的指數項因變數變換 $\tau = 2\tau'$ 而含有 **$4\pi$**：
  $$
  W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t \sum_{p=-Q}^{Q} x\!\left(\left(n + p\right)\Delta_t\right) x^*\!\left(\left(n - p\right)\Delta_t\right) \exp\!\left(-j 4\pi m p \Delta_t \Delta_f\right)
  $$
  因此，我們必須改令（`TFW_Write3.pdf` p. 156 紅筆特別圈出 $\dfrac{1}{2N}$）：
  $$
  \Delta_t \Delta_f = \frac{1}{2N}
  $$
  代入後，指數項 $4\pi m p \cdot \dfrac{1}{2N}$ 剛好化簡為 $\dfrac{2\pi m p}{N}$，成為標準 DFT 的核心 $\exp\!\left(-j \dfrac{2\pi m p}{N}\right)$！接著只要像 STFT 一樣做適當的變數平移（將 $p \in \left[-Q, Q\right]$ 平移為從 $0$ 開始），就能套用 FFT 快速演算法。

[▶ 52:22](https://youtu.be/tPMOQ4D01Xw?t=3142) 老師宣布本堂課先到此為止，快速演算法剩餘細節與 WDF 的其他數學性質留待下次上課講解。

> 【講義補充】`TFW5.pdf` pp. 156–159 尚包含方法二（DFT/FFT 法）的三大限制條件與 7 步演算法、方法三（Chirp-Z 轉換法）步驟與三種方法之複雜度比較，以及 `TFW5.pdf` pp. 160–161（V-F Properties of the WDF），本集尚未展開。

---

## 8. 一頁速查表

### WDF 非線性與 Cross Terms（`TFW5.pdf` pp. 146–151）

| 概念 | 公式／條件 | 關鍵一步／物理意義 |
|---|---|---|
| 非線性展開（p. 146） | $h = \alpha g + \beta s \implies W_h = \left|\alpha\right|^2 W_g + \left|\beta\right|^2 W_s + \text{Cross Terms}$ | 類似 $\left(a+b\right)^2 = a^2 + b^2 + 2ab$；跨成分互相關 $g\left(t+\tau/2\right) s^*\left(t-\tau/2\right)$ 造成虛假交互項 |
| WDF 適用邊界（pp. 147–151） | 單一成分且相位次數 $\le 2$ $\implies$ 極清晰、無交互項 | 雙成分（含 $\cos\left(2\pi t\right) = \frac{1}{2}\left(e^{j2\pi t} + e^{-j2\pi t}\right)$）或單成分三次以上相位（彎曲軌跡可視為多段直線交互作用）$\implies$ 必生 cross terms |
| 三次相位瞬時頻率（p. 151） | $x\left(t\right) = \exp\!\left(\frac{j}{2}\left(t-5\right)^3 - j6\pi t\right) \implies f_{\text{inst}}\left(t\right) = \dfrac{3\left(t-5\right)^2}{4\pi} - 3$ | 開口向上拋物線（頂點 $t=5, f=-3\text{ Hz}$）；Gabor 忠實呈現，WDF 凹面內側佈滿 cross terms |

### WDF 數位實作與直接實作法（`TFW5.pdf` pp. 152–156）

| 概念 | 公式／結論 | 關鍵一步／物理意義 |
|---|---|---|
| 可用演算法篩選 | Direct、DFT/FFT、Chirp-Z 可用；**Recursive 不可用** | 遞迴法依賴矩形窗（值恆為 $1$）使相鄰點只差頭尾兩項；WDF 無矩形窗且自相關乘積逐點全變 |
| 變數變換與離散化（p. 152） | 令 $\tau' = \tau/2$，取 $t=n\Delta_t, f=m\Delta_f, \tau'=p\Delta_t$：<br>$W_x\left(n\Delta_t, m\Delta_f\right) = 2\Delta_t \sum_{p=-Q}^{Q} x\!\left(\left(n+p\right)\Delta_t\right) x^*\!\left(\left(n-p\right)\Delta_t\right) e^{-j4\pi mp\Delta_t\Delta_f}$ | 消除 $\tau/2$ 的半格取樣問題；切記係數 $2$、指數 $4\pi$ 與微分元 $\Delta_t$ |
| 有限支撐求和範圍（pp. 153–154） | 設 $x\left(t\right)$ 支撐於 $\left[n_1\Delta_t, n_2\Delta_t\right]$，則<br>$Q\left(n\right) = \min\!\left(n_2 - n,\; n - n_1\right)$，$p \in \left[-Q, Q\right]$ | 聯立 $n \pm p \in \left[n_1, n_2\right]$ 並用 $\max\left(-a,-b\right) = -\min\left(a,b\right)$；$Q$ 為離左右邊界較近距離（隨 $n$ 變動）；$n \notin \left[n_1, n_2\right]$ 時 $Q < 0 \implies W_x = 0$ |
| 方法一複雜度（p. 155） | $\text{Complexity} \approx \dfrac{T^2 F}{2} = \mathcal{O}\!\left(T^2 F\right)$ | $Q\left(n\right)$ 呈底 $T$、高 $T/2$ 的等腰三角形 $\implies \overline{2Q+1} \approx T/2$，乘以 $T$ 點與 $F$ 點 |
| 方法一防混疊條件（p. 155） | 課堂結論：$\Delta_t < \dfrac{1}{2\Omega_x}$（見待確認項 2） | $x\left(\tau/2\right)$ 頻寬縮半為 $\Omega_x/2$，平移/反轉/共軛不變，兩者相乘（頻域卷積）相加回 $\Omega = \Omega_x$ |
| 方法二 DFT 對齊條件（p. 156） | $\Delta_t \Delta_f = \dfrac{1}{2N}$ | 因離散 WDF 指數含 $4\pi$（非 STFT 的 $2\pi$），取 $\frac{1}{2N}$ 才化為標準 DFT 核心 $e^{-j\frac{2\pi mp}{N}}$ |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 方法二（DFT/FFT 法）條件 $\Delta_t\Delta_f = \dfrac{1}{2N}$ 與方法三（Chirp-Z 法） | 下一集（`TFW5.pdf` pp. 156–159）完成 WDF 快速演算法推導與複雜度比較（$\mathcal{O}\left(TN\log N\right)$） |
| $n \notin \left[n_1, n_2\right]$ 時 $W_x = 0$ | Ch. V-F（`TFW5.pdf` p. 161）WDF 的區域性質（Region properties）與其他數學性質 |
| WDF 的 cross-term 缺陷與筆跡提及的 `windowed WDF` | Ch. VI（`TFW6.pdf`）Cohen's Class 時頻分布（如 Pseudo WDF、Choi-Williams、Gabor-Wigner Transform），透過平滑核或與 Gabor 結合來兼顧高清晰度並抑制 cross terms |

---

## 附：本集一句話總結

> **Wigner 分布函數因對訊號自相關函數做轉換而打破測不準原理、獲得極高清晰度，但也付出非線性「交互項（cross terms）」的代價（多成分或三次以上相位皆會出現）；進行數位實作時須以 $\tau' = \tau/2$ 避開半格取樣、依訊號有限時間邊界決定隨 $n$ 變動的求和半寬 $Q = \min\left(n_2 - n, n - n_1\right)$，直接實作複雜度高達 $\mathcal{O}\left(T^2 F\right)$，故須進一步以 $\Delta_t\Delta_f = \dfrac{1}{2N}$ 引入 FFT 快速演算法。**

---

## ⚠️ 待確認清單

1. [▶ 14:31](https://youtu.be/tPMOQ4D01Xw?t=871) 計算三次相位訊號 $x\left(t\right) = \exp\!\left(\frac{j}{2}\left(t-5\right)^3 - j6\pi t\right)$ 的瞬時頻率時，學生口頭回答收音模糊（whisper 轉為「3P減50方除以2P減掉2P 減掉3P」），數學正解已依 `TFW5.pdf` p. 151 確認為 $f_{\text{inst}}\left(t\right) = \dfrac{3\left(t-5\right)^2}{4\pi} - 3$，唯學生原始回答內容待確認。
2. [▶ 44:50](https://youtu.be/tPMOQ4D01Xw?t=2690)–[▶ 50:50](https://youtu.be/tPMOQ4D01Xw?t=3050) 方法一防混疊條件的係數 2：課堂與筆跡檔 `TFW_Write3.pdf` p. 155 皆依自相關函數 $x\left(t+\tau/2\right) x^*\left(t-\tau/2\right)$ 對 $\tau$ 的頻寬 $\Omega = \Omega_x$ 直接給出 $\Delta_t < \dfrac{1}{2\Omega_x}$；但因變數變換 $\tau = 2\tau'$ 後對 $\tau' = p\Delta_t$ 取樣實際對應 $\Delta_\tau = 2\Delta_t$（且離散和對 $f$ 之週期為 $\dfrac{1}{2\Delta_t}$），嚴格防混疊條件應為 $\Delta_t < \dfrac{1}{4\Omega_x}$，待確認後續課程是否有再補充說明此差異。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/11-3 錄影逐字稿（whisper large-v3-turbo，52:47）與講義 `TFW5.pdf`、`TFW_Write3.pdf`、`TFW3.pdf` 整理。*
