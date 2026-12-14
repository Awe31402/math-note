---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 19
lecture: 10/25-3（第七週第三節）
date: 10/25
video: https://youtu.be/BdWXIE_7ryk
notes: 講義 `TFW7.pdf`（VII. Other Time-Frequency Distributions (II)）pp. 209–212, 214–216, 221–224, 230（筆跡檔 `TFW_Write4.pdf` 同頁碼）；回顧 `TFW1.pdf` p. 31、`TFW3.pdf` pp. 95, 102
---

# 第 19 集 · 10/25-3：S 轉換、一般化頻譜圖與時變基底展開 [▶ 影片](https://youtu.be/BdWXIE_7ryk)

← 上一集：[18](18-polynomial-wdf-and-gabor-wigner-transform.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[20](20-matching-pursuit-and-tf-motions-intro.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 19 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（44:35，whisper large-v3-turbo）＋ 講義 `TFW7.pdf` pp. 209–212, 214–216, 221–224, 230、`TFW_Write4.pdf` pp. 209–212, 214–216, 221–224, 230；回顧 `TFW1.pdf` p. 31、`TFW3.pdf` pp. 95, 102
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析」常聽成「視頻分析／實力分析／食品分析」，「傅立葉轉換／級數」聽成「複裂／弗利A／副業轉換／技術」，「STFT（Short-Time Fourier Transform）」聽成「修太夫妮／秀泰伏列／修奈弗列純鳳／存放」，「Gabor Transform」聽成「Gamer／Gaver／Cable／Gapper 存貨／存放／成功」，「Scaled Gabor Transform」聽成「Square Cable 存貨／Gable 存放」，「S Transform」聽成「S純說答／S純鳳／S程度／S吹風／X傳播／S存貨」，「Spectrogram / Generalized Spectrogram」聽成「spatial／special／一般化的平均／平補圖／正亂實力分析」，「Time-Variant Basis / Signal Expansion」聽成「Type-Valien and Seagull Invasion／Ti-Valiant-Basic-Mation／它Valient的Basis Vagic」，「Compressive Sensing」聽成「Tandrease Research／conversion型／Compli-Sensing」，「Matching Pursuit」聽成「Mation可數／Vation可數」，「Wigner Distribution / Cohen's Class / Gabor-Wigner」聽成「維格納／可佩無法爾斯／Copent Plus／Candle Week／Gable Wiggen」，「Hilbert-Huang」聽成「Kill of Fun」，「basis」聽成「PACES／飛行詞／飛旗／非旗」，「atom」聽成「A等／A肯／ATM」，「chirp / chirplet」聽成「chip／秀的版品」，「resolution」聽成「Vaser-Louch／risk ratio／質固形／整數許／車路徑」，「time / frequency domain」聽成「開頭面／太狗妹／云本統面／Crivenomator」，「conjugate」聽成「感覺H／很gation」，「phase」聽成「費值／配置／費死」，「取樣點」聽成「取暗點／群岸」，「振幅」聽成「政府／正朴／質圖」，「測不準原理」聽成「設復者原因」。以下正文一律依講義還原為正確術語，不再逐處標註。

> 這一集進入講義第七章《Other Time-Frequency Distributions (II)》，先盤點近年時頻分析的發展趨勢，再依序介紹三個核心工具：透過讓高斯窗寬隨頻率動態改變、實現「低頻高頻率解析度、高頻高時間解析度」的 **S 轉換（S Transform）**及其修正版**一般化 S 轉換**；藉由相乘寬窗與窄窗 STFT 兼顧雙軸清晰度與低運算量的**一般化頻譜圖（Generalized Spectrogram）**；在回顧「時頻分析大家族」總表後，正式開啟**時變基底展開（Time-Variant Basis Expansion）**，以三參數原子與四參數啁啾小波（chirplet）示範如何用極少項數大幅超越傳統傅立葉級數的逼近精度。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 近年時頻分析的發展趨勢](#1-近年時頻分析的發展趨勢)
- [2. S 轉換（S Transform）](#2-s-轉換s-transform)
  - [2.1 定義與 Gabor／Scaled Gabor 轉換的比較](#21-定義與-gaborscaled-gabor-轉換的比較)
  - [2.2 隨頻率變動的時頻解析度與三段餘弦實例](#22-隨頻率變動的時頻解析度與三段餘弦實例)
  - [2.3 物理與聽覺直覺：為何「低頻重頻率、高頻重時間」？](#23-物理與聽覺直覺為何低頻重頻率高頻重時間)
- [3. 一般化 S 轉換（Generalized S Transform）](#3-一般化-s-轉換generalized-s-transform)
  - [3.1 原始 S 轉換的兩個極端缺陷](#31-原始-s-轉換的兩個極端缺陷)
  - [3.2 一般化公式與窗寬函數 s(f) 的設計原則](#32-一般化公式與窗寬函數-sf-的設計原則)
- [4. 一般化頻譜圖（Generalized Spectrogram）](#4-一般化頻譜圖generalized-spectrogram)
  - [4.1 定義：以雙窗乘積取代單窗平方](#41-定義以雙窗乘積取代單窗平方)
  - [4.2 突破單次測量的解析度取捨與實驗對比](#42-突破單次測量的解析度取捨與實驗對比)
  - [4.3 降低運算量的實作技巧](#43-降低運算量的實作技巧)
- [5. 回顧「時頻分析大家族」與後續課程地圖](#5-回顧時頻分析大家族與後續課程地圖)
- [6. 時變基底展開（Time-Variant Basis Expansion）](#6-時變基底展開time-variant-basis-expansion)
  - [6.1 非時變基底（傅立葉級數）的兩大局限](#61-非時變基底傅立葉級數的兩大局限)
  - [6.2 三參數原子（Three-Parameter Atoms）](#62-三參數原子three-parameter-atoms)
  - [6.3 四參數原子／啁啾小波（Four-Parameter Atoms / Chirplet）](#63-四參數原子啁啾小波four-parameter-atoms--chirplet)
  - [6.4 數值實例：3 項三參數原子 vs. 31 項傅立葉級數](#64-數值實例3-項三參數原子-vs-31-項傅立葉級數)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份使用的舊版講義頁碼比現行新版 `TFW7.pdf` 少約 23–26 頁（課堂口頭報的 p. 28、83、187、190、195、196、198、205，分別對應現行講義 `TFW1.pdf` p. 31、`TFW3.pdf` p. 95、`TFW7.pdf` p. 210、215–216、221、222、224、230）。新版 `TFW7.pdf` 後續新增的「S 轉換快速演算法（p. 213）」與「Reassignment / Synchrosqueezing（pp. 218–220）」本集未講。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| 近年時頻分析的發展趨勢 | [▶ 00:00](https://youtu.be/BdWXIE_7ryk?t=0) | `TFW7.pdf` p. 209 |
| S 轉換定義、解析度特性與物理直覺 | [▶ 02:15](https://youtu.be/BdWXIE_7ryk?t=135) | `TFW7.pdf` pp. 210–211；`TFW_Write4.pdf` pp. 210–211（對照 `TFW3.pdf` pp. 95, 102） |
| 一般化 S 轉換與窗寬函數 $s\left(f\right)$ 設計 | [▶ 14:58](https://youtu.be/BdWXIE_7ryk?t=898) | `TFW7.pdf` p. 212；`TFW_Write4.pdf` p. 212 |
| 一般化頻譜圖（雙窗乘積、實驗與加速） | [▶ 18:38](https://youtu.be/BdWXIE_7ryk?t=1118) | `TFW7.pdf` pp. 214–216；`TFW_Write4.pdf` pp. 214–216 |
| 回顧「時頻分析大家族」與後續章節預告 | [▶ 28:13](https://youtu.be/BdWXIE_7ryk?t=1693) | `TFW1.pdf` p. 31（課堂報舊版 p. 28） |
| 時變基底展開：三參數原子、四參數 Chirplet 與逼近實例 | [▶ 31:52](https://youtu.be/BdWXIE_7ryk?t=1912) | `TFW7.pdf` pp. 221–224, 230；`TFW_Write4.pdf` pp. 221–224, 230 |

---

## 1. 近年時頻分析的發展趨勢

[▶ 00:00](https://youtu.be/BdWXIE_7ryk?t=0)

第七章開宗明義（`TFW7.pdf` p. 209）整理近年時頻分析領域較多學者投入研究的幾個主要方向：

1. **第一項（錄影切入點）**：影片從第一項句尾（「或是說蠻多做法是可以分析研究的」）切入，完整內容未錄入。
   > ⚠️ 待確認：[▶ 00:00](https://youtu.be/BdWXIE_7ryk?t=0) 錄影起點已進入第一項結尾，無法確認課堂當下所列第一項為何（新版 `TFW7.pdf` p. 209 所列四項為：(1) S transform and its generalization、(2) Time-frequency reassignment and the synchrosqueezing transform、(3) Time-variant signal expansion (Compressive sensing)、(4) Improvement for the Hilbert-Huang transform；對照老師本段順序，推測第一項可能是 Hilbert-Huang transform 的改進，待確認）。
2. **時變訊號展開（Time-Variant Signal Expansion）／壓縮感知（Compressive Sensing）**（[▶ 00:00](https://youtu.be/BdWXIE_7ryk?t=0) – [▶ 01:11](https://youtu.be/BdWXIE_7ryk?t=71)）：
   - 「時變訊號展開」一詞對許多同學或許較陌生，但若提到其密切相關的理論——**壓縮感知（compressive sensing）**，在訊號處理界則廣為人知。
   - 壓縮感知約於 **2006 年**被正式提出（Donoho 2006），近十幾年來吸引大量學者投入研究。
3. **S 轉換（S Transform）及其一般化**（[▶ 01:11](https://youtu.be/BdWXIE_7ryk?t=71) – [▶ 02:15](https://youtu.be/BdWXIE_7ryk?t=135)）：
   - 相對於 STFT、WDF 等古典時頻分析理論，S 轉換發展年代較晚（1996 年提出），至今仍有許多學者探討其改進與窗函數設計。
4. **課堂口頭補充的一項趨勢**（[▶ 01:11](https://youtu.be/BdWXIE_7ryk?t=71) – [▶ 01:43](https://youtu.be/BdWXIE_7ryk?t=103)）：老師指出當時投影片還漏掉一個為了改善時頻分析清晰度而發展的熱門方向。
   > ⚠️ 待確認：[▶ 01:11](https://youtu.be/BdWXIE_7ryk?t=71) 老師口頭補充漏掉的趨勢名稱，whisper 辨識為「許可奇 許有三年份」與「這看這個女兒三年」。對照發音及新版 `TFW7.pdf` p. 209 新增的第 (2) 項 `Time-frequency reassignment and the synchrosqueezing transform`，高度疑似為 **time-frequency reassignment**，但未回聽原音訊確認，暫列待確認。

---

## 2. S 轉換（S Transform）

### 2.1 定義與 Gabor／Scaled Gabor 轉換的比較

[▶ 02:15](https://youtu.be/BdWXIE_7ryk?t=135)

S 轉換由 R. G. Stockwell、L. Mansinha 與 R. P. Lowe 於 1996 年提出（`TFW7.pdf` p. 210，課堂報舊版 p. 187），定義如下：

$$
S_x\left(t, f\right) = \left|f\right| \int_{-\infty}^{\infty} x\left(\tau\right) \exp\!\left[-\pi \left(t - \tau\right)^2 f^2\right] \exp\!\left(-j 2\pi f \tau\right) d\tau
$$

【課堂討論】[▶ 02:47](https://youtu.be/BdWXIE_7ryk?t=167) 老師問同學：S 轉換和之前學過的短時傅立葉轉換（STFT）／Gabor 轉換一樣，都是把輸入訊號 $x\left(\tau\right)$ 乘上高斯窗（Gaussian window）後再做傅立葉轉換，究竟多了什麼東西？同學答出：窗函數多了與頻率 $f$ 有關的項。

我們將三者的公式並列對照（`TFW_Write4.pdf` p. 210 註記對照 `TFW3.pdf` p. 102）：

| 轉換 | 高斯窗 $w\left(t\right)$ | 窗寬控制參數 | 是否隨頻率 $f$ 改變 |
|---|---|---|---|
| **標準 Gabor Transform**（`TFW7.pdf` p. 211） | $\exp\!\left(-\pi t^2\right)$ | 固定（相當於 $\sigma = 1$） | 否 |
| **Scaled Gabor Transform**（`TFW3.pdf` p. 102） | $\sigma^{1/4} \exp\!\left(-\sigma \pi t^2\right)$ | 常數 $\sigma$（調整衰減速率） | 否（全頻帶共用同一個 $\sigma$） |
| **S Transform**（`TFW7.pdf` pp. 210–211） | $\left\lvert f \right\rvert \exp\!\left(-\pi t^2 f^2\right)$ | $\sigma = f^2$（且前方常數改為 $\left\lvert f \right\rvert$） | **是（窗寬隨 $\left\lvert f \right\rvert$ 動態縮放）** |

[▶ 04:20](https://youtu.be/BdWXIE_7ryk?t=260) 關鍵差別在於：Scaled Gabor Transform 雖然能靠調整 $\sigma$ 改變高斯窗的衰減速度（decay rate），但一旦選定 $\sigma$，無論分析哪個頻率 $f$ 都套用同一個窗寬；而 S 轉換相當於令 $\sigma = f^2$，使**高斯窗寬度自動隨著頻率 $f$ 改變**，這也讓它與後續會學到的**小波轉換（wavelet transform）**關係非常密切。

### 2.2 隨頻率變動的時頻解析度與三段餘弦實例

[▶ 05:25](https://youtu.be/BdWXIE_7ryk?t=325)

【課堂討論】老師提問：根據 S 轉換的公式，當頻率較高還是較低時，時域解析度（time resolution）會比較好？同學答：頻率較高時。

由高斯窗 $\exp\!\left[-\pi \left(t - \tau\right)^2 f^2\right]$ 的衰減速度可立即推得（`TFW_Write4.pdf` p. 210 板書）：

- **頻率較高（$\left|f\right| \uparrow$）**：$f^2$ 變大 $\implies$ 高斯窗衰減變快 $\implies$ **窗寬度變窄（window width $\downarrow$）** $\implies$ **時域解析度上升（time resolution $\uparrow$）**；但因觀測區間變窄，**頻域解析度下降（frequency resolution $\downarrow$）**。
- **頻率較低（$\left|f\right| \downarrow$）**：$f^2$ 變小 $\implies$ 高斯窗衰減變慢 $\implies$ **窗寬度變寬（window width $\uparrow$）** $\implies$ **時域解析度下降（time resolution $\downarrow$）**，**頻域解析度上升（frequency resolution $\uparrow$）**。

#### 三段餘弦訊號時頻圖對照（`TFW7.pdf` p. 211）

[▶ 07:39](https://youtu.be/BdWXIE_7ryk?t=459) 考慮與 `TFW3.pdf` p. 95（課堂報舊版 p. 83）相同的三段分段餘弦訊號：

$$
x\left(t\right) = \begin{cases}
\cos\!\left(2\pi t\right), & t < 10 \qquad \left(1\text{ Hz}\right), \\
\cos\!\left(6\pi t\right), & 10 \le t < 20 \quad \left(3\text{ Hz}\right), \\
\cos\!\left(4\pi t\right), & t \ge 20 \qquad \left(2\text{ Hz}\right).
\end{cases}
$$

- 在傳統 **STFT／Gabor Transform** 中，無論 $1\text{ Hz}$、$2\text{ Hz}$ 還是 $3\text{ Hz}$，縱軸與橫軸的清晰度到處都一致。
- 改用 **S Transform** 後（`TFW7.pdf` p. 211、`TFW_Write4.pdf` p. 211）：
  1. **縱軸（頻率軸）清晰度**：$1\text{ Hz}$（最細、最清晰）$>$ $2\text{ Hz}$ $>$ $3\text{ Hz}$（頻帶最寬、較模糊）。
  2. **橫軸（時間軸）清晰度**：$1\text{ Hz}$ 本應在 $t = 10$ 結束，但在圖上 $t = 10$ 之後（筆跡檔紅虛線右側）仍明顯可見殘留拖尾，時間解析度較差；相對地，高頻的 $3\text{ Hz}$ 成分在 $t = 10$ 與 $t = 20$ 邊界切換乾脆，時間解析度最高。

### 2.3 物理與聽覺直覺：為何「低頻重頻率、高頻重時間」？

[▶ 10:17](https://youtu.be/BdWXIE_7ryk?t=617)

【口頭】為什麼要刻意讓不同頻率擁有不同的時頻解析度？老師從**頻率軸**與**時間軸**兩個角度說明 S 轉換的設計精神：

1. **頻率軸：人類聽覺感知的是「頻率比值」而非「頻率差值」**（[▶ 10:48](https://youtu.be/BdWXIE_7ryk?t=648)）
   - 比較兩組同樣相差 $1\text{ Hz}$ 的訊號：（$1\text{ Hz}$ vs. $2\text{ Hz}$）與（$1000\text{ Hz}$ vs. $1001\text{ Hz}$），或同樣相差 $100\text{ Hz}$ 的（$100\text{ Hz}$ vs. $200\text{ Hz}$）與（$1000\text{ Hz}$ vs. $1100\text{ Hz}$）。
   - 前者相差了 $2$ 倍，後者僅多了 $1.1$ 倍——人們會覺得前者差異遠大於後者。
   - 以音樂十二平均律為例：中央 Do 的頻率為 $261.63\text{ Hz}$，往上差 $k$ 個半音的頻率為：
     $$
     f_k = 261.63 \times 2^{k/12}\text{ Hz}
     $$
     例如 Re 與 Do 差 $2$ 個半音（$261.63 \times 2^{2/12}$），Mi 與 Do 差 $4$ 個半音（$261.63 \times 2^{4/12}$）。可見音階在頻率上是**等比級數**，而非等差級數。
   - > ⚠️ 逐字稿缺字：[▶ 12:23](https://youtu.be/BdWXIE_7ryk?t=743) 原字幕誤記「人對於聲音的感覺是根據頻率的差」，依前後文 [▶ 11:19](https://youtu.be/BdWXIE_7ryk?t=679)（「是根據音樂信號的比，而不是音樂信號的差」）與 $2$ 倍 vs. $1.1$ 倍的論證，應為「根據頻率的**比**」。
   - **結論**：**低頻區**只要差一點點頻率，音高與物理性質就截然不同，若頻率解析度不夠高便會混在一起，因此必須給低頻更高的頻率解析度；**高頻區**頻率差一點點相對無關緊要，可容許較低的頻率解析度。

2. **時間軸：高頻訊號隨時間變化更劇烈**（[▶ 13:24](https://youtu.be/BdWXIE_7ryk?t=804)）
   - **低頻訊號**本身隨時間變化緩慢，時間軸解析度低一點較容易容忍；
   - **高頻訊號**隨時間變化快速，時間稍微偏移波形就截然不同，因此必須在時間軸上給予更高的解析度。

綜上所述，「**低頻重頻率解析度、高頻重時間解析度**」既符合人類聽覺特性，也貼合訊號的物理變化速率，這正是 S 轉換的核心理念。

---

## 3. 一般化 S 轉換（Generalized S Transform）

### 3.1 原始 S 轉換的兩個極端缺陷

[▶ 14:58](https://youtu.be/BdWXIE_7ryk?t=898)

雖然 S 轉換的出發點合理，但原始定義中直接取窗寬參數為 $f$（指數項含 $f^2$）在兩個極端頻率上過於極端：

1. **當 $f = 0$（直流）時**：
   - 指數項 $\exp\!\left[-\pi \left(t - \tau\right)^2 \cdot 0^2\right] \equiv 1$，高斯窗退化成寬度無限大的常數 $1$（完全失去時間局部化能力，不再具備時頻分析的意義）。
2. **當 $\left|f\right|$ 較大（高頻）時**：
   - 由於指數裡是 $f^2$ 且高斯函數呈平方指數快速衰減，只要頻率稍微拉高，窗函數就會縮得極窄——甚至窄到**整個窗內只剩下 $1$ 個取樣點**。
   - 若窗內只剩一個取樣點，對單一點做傅立葉／時頻分析便毫無意義。

### 3.2 一般化公式與窗寬函數 s(f) 的設計原則

[▶ 15:59](https://youtu.be/BdWXIE_7ryk?t=959)

為修正上述兩大極端問題，C. R. Pinnegar 與 L. Mansinha（*Geophysics*, 2003）等人提出**一般化 S 轉換（Generalized S Transform）**（`TFW7.pdf` p. 212），將窗函數中的 $f$ 替換成隨頻率遞增的函數 $s\left(f\right)$：

$$
S_x\left(t, f\right) = \left|s\left(f\right)\right| \int_{-\infty}^{\infty} x\left(\tau\right) \exp\!\left[-\pi \left(t - \tau\right)^2 s^2\left(f\right)\right] \exp\!\left(-j 2\pi f \tau\right) d\tau
$$

（當 $s\left(f\right) = f$ 時即退化回 p. 210 的原始 S 轉換。）

[▶ 16:31](https://youtu.be/BdWXIE_7ryk?t=991) 設計 $s\left(f\right)$ 的兩個關鍵原則（對應 `TFW_Write4.pdf` p. 212 手寫曲線與公式）：

1. **零頻率不歸零**：在 $f = 0$ 處令 $s\left(0\right) = f_0 > 0$，避免窗函數變成無限寬。
2. **次線性遞增（成長慢於一次方）**：當 $f$ 增加時，$s\left(f\right)$ 仍單調遞增，但上升速度比 $f$ 的一次方更慢，例如（對 $f \ge 0$）：
   $$
   s\left(f\right) = f_0 + f^{\alpha}, \qquad 0 < \alpha < 1
   $$
   常見選擇包括 $\alpha = \frac{1}{2}$（$\sqrt{f}$）、$\frac{1}{4}$（$f^{1/4}$）、甚至 $\frac{1}{6}$（$f^{1/6}$）。
   > ⚠️ 逐字稿缺字：[▶ 17:01](https://youtu.be/BdWXIE_7ryk?t=1021)、[▶ 17:34](https://youtu.be/BdWXIE_7ryk?t=1054) 原字幕將「$f$ 的一次方」與「$f^{1/4}$、$f^{1/6}$」分別聽成「F 的 148」與「F 的 148、F 的 168」，依 `TFW_Write4.pdf` p. 212 筆跡 $s\left(f\right) = f_0 + f^{\alpha}\ \left(0 < \alpha < 1\right)$ 還原。

如此設計後，高頻時窗寬依然會變窄（保留 S 轉換的優點），但不會窄到只剩一個取樣點，使窗內仍保留足夠的取樣點進行有效的時頻分析。如何挑選最佳的 $s\left(f\right)$ 至今仍是學界持續研究的課題。

> 【講義補充】`TFW7.pdf` p. 213 另有「Fast algorithm of the S transform」（固定每個 $f$ 後將 S 轉換改寫為沿 $t$ 軸的卷積 $S_x\left(t,f\right) = \left|s\left(f\right)\right|\left(x\left(t\right)e^{-j 2\pi f t} * e^{-\pi t^2 s^2\left(f\right)}\right)$，並提問能否套用 p. 121 的 FFT 法實作），本集課堂未講。

---

## 4. 一般化頻譜圖（Generalized Spectrogram）

### 4.1 定義：以雙窗乘積取代單窗平方

[▶ 18:38](https://youtu.be/BdWXIE_7ryk?t=1118)

【課堂討論】[▶ 19:08](https://youtu.be/BdWXIE_7ryk?t=1148) 老師先複習傳統**頻譜圖（spectrogram）**的定義，請同學回答它與 STFT 的關係。同學答出：頻譜圖就是 STFT 結果的絕對值平方：

$$
\mathrm{SP}_{x, w}\left(t, f\right) = \left|G_{x, w}\left(t, f\right)\right|^2 = G_{x, w}\left(t, f\right)\, G_{x, w}^{*}\left(t, f\right)
$$

[▶ 20:58](https://youtu.be/BdWXIE_7ryk?t=1258) 既然傳統頻譜圖是「一個 STFT 乘上自己的共軛複數（complex conjugate）」，P. Boggiatto、G. De Donno 與 A. Oliaro（2009）提出一個簡單卻極具威力的想法（`TFW7.pdf` p. 214）：**為何兩個 STFT 非得使用同一個窗函數？**

將兩個因子分別改用不同的窗函數 $w_1\left(t\right)$ 與 $w_2\left(t\right)$，即得到**一般化頻譜圖（Generalized Spectrogram）**：

$$
\mathrm{SP}_{x, w_1, w_2}\left(t, f\right) = G_{x, w_1}\left(t, f\right)\, G_{x, w_2}^{*}\left(t, f\right)
$$

其中：

$$
G_{x, w_1}\left(t, f\right) = \int_{-\infty}^{\infty} w_1\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau, \qquad G_{x, w_2}\left(t, f\right) = \int_{-\infty}^{\infty} w_2\left(t - \tau\right) x\left(\tau\right) e^{-j 2\pi f \tau}\, d\tau
$$

當 $w_1\left(t\right) = w_2\left(t\right)$ 時，就退化回原始的頻譜圖。

### 4.2 突破單次測量的解析度取捨與實驗對比

[▶ 21:29](https://youtu.be/BdWXIE_7ryk?t=1289)

一般化頻譜圖的核心精神與上一集（第 18 集）介紹的 **Gabor-Wigner Transform** 異曲同工：利用乘法「**只要兩個因子中有一個為 $0$，乘積就為 $0$**」的特性：

- 選取 $w_1\left(t\right)$ 為**較寬的窗** $\implies$ 頻率解析度高、時間解析度差；
- 選取 $w_2\left(t\right)$ 為**較窄的窗** $\implies$ 時間解析度高、頻率解析度差；
- 兩者相乘後，在時間上被窄窗截斷多餘拖尾，在頻率上被寬窗壓縮多餘頻寬，**同時保有優良的時間與頻率解析度**！

#### 三段餘弦訊號實驗對比（`TFW7.pdf` pp. 215–216，課堂報舊版 p. 190）

[▶ 22:30](https://youtu.be/BdWXIE_7ryk?t=1350) 繼續以三段餘弦訊號（$1\text{ Hz}$ for $t<10$、$3\text{ Hz}$ for $10\le t<20$、$2\text{ Hz}$ for $t\ge 20$）搭配 Scaled Gabor Transform（`TFW3.pdf` p. 102）比較四種結果：

| 子圖 | 方法與參數 | 時間軸解析度 | 頻率軸解析度 | 說明 |
|---|---|---|---|---|
| **(a)** | Scaled Gabor，$\sigma = 0.1$（寬窗） | 差（$t=10, 20$ 明顯重疊拖尾） | **極佳**（細銳亮線） | 高頻率解析度 |
| **(b)** | Scaled Gabor，$\sigma = 1.6$（窄窗） | **極佳**（$t=10, 20$ 界線分明） | 差（寬糊亮帶） | 高時間解析度 |
| **(c)** | **Generalized Spectrogram**（(a) $\times$ (b)） | **極佳** | **極佳** | 在 $t=10$ 處 $1\text{ Hz}$ 立刻結束、$3\text{ Hz}$ 立刻開始，雙軸皆清晰 |
| **(d)** | Scaled Gabor，$\sigma = 0.4$（居中折衷） | 中等 | 中等 | 雖取兩者之間，但雙軸解析度皆遠不如 (c) |

[▶ 25:05](https://youtu.be/BdWXIE_7ryk?t=1505) **為何這沒有違反測不準原理（uncertainty principle）？**
- 測不準原理限制的是：**只做「一次」測量（單一線性轉換／單一窗函數）**時，無法同時精準量測時間與頻率（如圖 (d) 的 $\sigma = 0.4$ 必然兩邊都妥協）。
- 若我們改做**兩次（或多次）不同尺度的測量**再相乘融合，就能突破單次測量的限制，在兩個維度都呈現高清晰度。

### 4.3 降低運算量的實作技巧

[▶ 26:08](https://youtu.be/BdWXIE_7ryk?t=1568)

表面上看，一般化頻譜圖要算兩個不同窗的 STFT 再相乘，計算量似乎會變成單次 STFT 的兩倍；但實務上，它的運算量**只需比做一次 STFT 稍微多一點點**。

【課堂討論】[▶ 26:08](https://youtu.be/BdWXIE_7ryk?t=1568) 老師詢問同學原因為何？同學答出：先算窄窗的 STFT！

完整加速步驟（[▶ 26:39](https://youtu.be/BdWXIE_7ryk?t=1599) – [▶ 28:13](https://youtu.be/BdWXIE_7ryk?t=1693)）：
1. **先算窄窗（$w_2$）的 STFT**：窗函數較窄代表離散窗半寬點數 $Q$ 較小，滿足無混疊條件 $N \ge 2Q + 1$ 所需的 FFT 點數 $N$ 也能設得較小，因此窄窗 STFT 的計算耗時很短。
2. **跳過零值區域**：算完窄窗 STFT 後，凡是 $G_{x, w_2}\left(t, f\right) \approx 0$ 的 $\left(t, f\right)$ 位置，因為任何數乘以 $0$ 都是 $0$，完全不需要計算寬窗 STFT。
3. **只對非零點補算寬窗 STFT**：僅在窄窗 STFT **不為 $0$** 的少量位置上計算 $G_{x, w_1}\left(t, f\right)$ 並相乘。因此總計算時間只比單次 STFT 略多一點。

> 【講義補充】`TFW7.pdf` p. 217 進一步列出加權冪次推廣形式 $\mathrm{SP}_{x,w_1,w_2}\left(t,f\right) = G_{x,w_1}^{\alpha}\left(t,f\right)\overline{G_{x,w_2}^{\beta}\left(t,f\right)}$ 或 $\left|G_{x,w_1}\left(t,f\right)\right|^{\alpha}\left|G_{x,w_2}\left(t,f\right)\right|^{\beta}$；此外 `TFW7.pdf` pp. 218–220 另有「VII-C Reassignment Method 與 Synchrosqueezing Transform」，本集課堂皆未講解。

---

## 5. 回顧「時頻分析大家族」與後續課程地圖

[▶ 28:13](https://youtu.be/BdWXIE_7ryk?t=1693)

講完一般化頻譜圖後，老師帶大家回到第一章的「時頻分析大家族」總表（`TFW1.pdf` p. 31，課堂報舊版 p. 28），盤點目前進度與各類方法的定位：

1. **已涵蓋的兩大家族（STFT 系列與 WDF 系列）**：
   - **STFT 家族**：Rectangular STFT、Gabor Transform、Spectrogram（與 STFT 同年代提出）、Generalized Spectrogram（2009）、Asymmetric STFT（約 2001 年前後提出，用於地震或意外等需要即時偵測的應用）、S Transform（1996）、以及結合 STFT 與 WDF 的 Gabor-Wigner Transform。
   - **WDF 家族**：WDF、Windowed WDF、Cohen's Class Distribution、Polynomial Wigner Distribution。
2. **1960 年代以後各種改良轉換共同面對的三大目標**（[▶ 29:17](https://youtu.be/BdWXIE_7ryk?t=1757)）：
   - **目標一：高清晰度（high clarity）**；
   - **目標二：避免交互項（avoid cross-terms）**；
   - **目標三：低運算量（low computational complexity）**。
   - 評比：Cohen's Class（運算量約為 WDF 的 3 倍）與 Polynomial WDF（多項式相乘耗時）能達成前兩個目標，但在第三個目標（運算量）上難以兼顧；而 **Gabor-Wigner Transform** 與 **Generalized Spectrogram** 則在相當程度上同時改善了運算量問題。未來時頻分析的發展方向仍是持續追求更高清晰度與更低運算量。
3. **本學期接下來要學的三大類**（[▶ 30:50](https://youtu.be/BdWXIE_7ryk?t=1850)）：
   - **時變基底展開（Time-Variant Basis Expansion）**：包含 1993 年的 Matching Pursuit 與 2006 年的 Compressive Sensing $\implies$ **本集接下來立即進入**。
   - **希爾伯特–黃轉換（Hilbert-Huang Transform, HHT）**：預計於本學期約第 11 週講解。【口頭】老師提及表中共有兩個由臺灣學者提出的方法，HHT 是其中之一（另一個則是老師自謙「與 HHT 相比微不足道」的 Gabor-Wigner Transform）。
   - **小波轉換（Wavelet Transform）**：預計於本學期最後四週講解。

---

## 6. 時變基底展開（Time-Variant Basis Expansion）

### 6.1 非時變基底（傅立葉級數）的兩大局限

[▶ 31:52](https://youtu.be/BdWXIE_7ryk?t=1912)

對應講義 `TFW7.pdf` p. 221（課堂報舊版 p. 195）與筆跡檔 `TFW_Write4.pdf` p. 221。

傳統訊號分析方法（如大學工數的**傅立葉級數 Fourier series**、影像處理常用的**餘弦轉換 cosine transform**）都是使用**非時變基底（time-invariant basis）**。以週期 $T$ 的傅立葉級數為例：

$$
\varphi_m\left(t\right) = \exp\!\left(j 2\pi f_m t\right), \qquad f_m = \frac{m}{T}, \qquad x\left(t\right) \approx \sum_{m=1}^{M} a_m \exp\!\left(j 2\pi f_m t\right)
$$

由於傅立葉基底滿足正交性 $\left\langle \varphi_m\left(t\right), \varphi_n\left(t\right) \right\rangle = 0\ \left(m \ne n\right)$，展開係數可直接由內積算出（`TFW_Write4.pdf` p. 221）：

$$
a_m = \frac{\left\langle x\left(t\right), \varphi_m\left(t\right) \right\rangle}{\left\langle \varphi_m\left(t\right), \varphi_m\left(t\right) \right\rangle} = \frac{1}{T} \int_{0}^{T} x\left(t\right) \exp\!\left(-j 2\pi f_m t\right) dt
$$

[▶ 33:32](https://youtu.be/BdWXIE_7ryk?t=2012) 但仔細檢視 $\varphi_m\left(t\right) = \exp\!\left(j 2\pi f_m t\right)$，它有兩個與自然界現實格格不入的特性：

1. **振幅永遠恆定為 $1$**（$\left|\varphi_m\left(t\right)\right| \equiv 1$，從 $t = -\infty$ 到 $+\infty$）：
   - 自然界絕大多數訊號（語音、機器噪音、雷達波、影像與視訊）都是**有限時間長度**的；
   - 真正時間無限長的訊號鳳毛麟角（多屬理論概念，如地球從遠古至今的溫度變化），即便如此，實際分析時人們也往往只關心其中一小段（例如近一百年或近幾天）。
2. **瞬時頻率永遠恆定為 $f_m$**：
   - 自然界眾多訊號（音樂、語音、動物叫聲、chirp 訊號）的瞬時頻率都會隨時間改變。

因此，只靠振幅與頻率皆固定不變的基底來分析自然訊號，效果必然受限。**時變基底展開**的目標（`TFW7.pdf` p. 221），就是將基底 $\varphi_m\left(t\right)$ 一般化，使振幅與／或頻率皆能隨時間改變，以線性組合逼近訊號：

$$
x\left(t\right) \approx \sum_{m=1}^{M} a_m \varphi_m\left(t\right)
$$

並在固定項數 $M$ 的前提下，最小化**近似誤差（approximation error）**：

$$
\text{approximation error} = \int_{-\infty}^{\infty} \left|x\left(t\right) - \sum_{m=1}^{M} a_m \varphi_m\left(t\right)\right|^2 dt
$$

### 6.2 三參數原子（Three-Parameter Atoms）

[▶ 36:36](https://youtu.be/BdWXIE_7ryk?t=2196)

對應講義 `TFW7.pdf` pp. 222, 224（課堂報舊版 pp. 196, 198）與筆跡檔 `TFW_Write4.pdf` p. 222。

S. G. Mallat 與 Z. Zhang 於 1993 年提出以**三參數原子（Three-Parameter Atoms）**作為時頻字典（【口頭】老師提及此論文在錄影前 2–3 年才剛獲獎）：

$$
x\left(t\right) \approx \sum a_{t_0, f_0, \sigma}\, \varphi_{t_0, f_0, \sigma}\left(t\right)
$$

其中每個原子（atom）定義為在傳統傅立葉基底上多乘一個**高斯包絡（Gaussian envelope）**：

$$
\varphi_{t_0, f_0, \sigma}\left(t\right) = \frac{2^{1/4}}{\sigma^{1/2}} \exp\!\left(j 2\pi f_0 t\right) \exp\!\left(-\frac{\pi \left(t - t_0\right)^2}{\sigma^2}\right)
$$

各成分與三個參數的物理意義：
- **為何乘上高斯項 $\exp\!\left(-\frac{\pi\left(t-t_0\right)^2}{\sigma^2}\right)$？** 為了解決傅立葉基底「振幅永遠為 $1$」的問題。乘上高斯函數後，原子的振幅 $\left|\varphi_{t_0, f_0, \sigma}\left(t\right)\right|$ 在中心時間 $t_0$ 處最大，遠離 $t_0$ 則迅速衰減趨近於 $0$，更符合自然界僅出現在特定時間區間的訊號特徵。
- **三個參數**（相較於傅立葉基底只有 $1$ 個頻率參數 $f_0$，多了 $2$ 個參數）：
  1. $t_0$：控制**中心時間（central time）**；
  2. $f_0$：控制**頻率（frequency）**；
  3. $\sigma$：控制**縮放因子（scaling factor）**。
- **注意 $\sigma$ 的方向與 Scaled Gabor 相反**（[▶ 38:37](https://youtu.be/BdWXIE_7ryk?t=2317)）：這裡 $\sigma^2$ 位於**分母**，因此 **$\sigma$ 越大，高斯窗越寬；$\sigma$ 越小，高斯窗越窄**。
- **時頻圖形態**（[▶ 39:07](https://youtu.be/BdWXIE_7ryk?t=2347)，`TFW7.pdf` p. 224）：
  - 傳統傅立葉基底的 STFT（圖 (a)）是橫跨整個時間軸的水平亮帶；
  - 三參數原子的 STFT（圖 (b)）則集中在中心時間 $t_0$（圖中 $t_0 = 4$）附近，形成一個**水平的局部橢圓亮斑**，遠離 $t_0$ 即趨近於 $0$。

（註：由於三參數原子彼此**不正交**，展開係數 $a_{t_0, f_0, \sigma}$ 無法直接用單一內積算出，必須透過下集將介紹的 **Matching Pursuit** 演算法求解。）

### 6.3 四參數原子／啁啾小波（Four-Parameter Atoms / Chirplet）

[▶ 40:10](https://youtu.be/BdWXIE_7ryk?t=2410)

對應講義 `TFW7.pdf` pp. 223–224。

三參數原子雖然讓**振幅**隨時間局部化，但它的**瞬時頻率**依然固定為常數 $f_0$。A. Bultan（1999）等人進一步提出**四參數原子（Four-Parameter Atoms）**，又稱**啁啾小波（chirplet）**：

$$
x\left(t\right) \approx \sum a_{t_0, f_0, \sigma, \eta}\, \varphi_{t_0, f_0, \sigma, \eta}\left(t\right)
$$

$$
\varphi_{t_0, f_0, \sigma, \eta}\left(t\right) = \frac{2^{1/4}}{\sigma^{1/2}} \exp\!\left(j 2\pi \left(f_0 t + \frac{\eta}{2} t^2\right) - \frac{\pi \left(t - t_0\right)^2}{\sigma^2}\right)
$$

（註：講義 `TFW7.pdf` p. 223 公式左側略寫了下標 $\eta$，此處補齊為 $\varphi_{t_0, f_0, \sigma, \eta}\left(t\right)$。）

- **新增的第 4 個參數 $\eta$（chirp rate）**：將原本的一次多項式相位 $2\pi f_0 t$ 推廣為**二次多項式相位** $\phi\left(t\right) = 2\pi \left(f_0 t + \frac{\eta}{2} t^2\right)$。
- **瞬時頻率推導**：
  $$
  f_{\text{inst}}\left(t\right) = \frac{\phi'\left(t\right)}{2\pi} = \frac{1}{2\pi} \frac{d}{dt}\left[2\pi \left(f_0 t + \frac{\eta}{2} t^2\right)\right] = f_0 + \eta t
  $$
  瞬時頻率變成時間的一次函數（$f_0$ 為初始頻率、$\eta$ 為調頻斜率），不再隨時間固定！
- **時頻圖形態**（`TFW7.pdf` p. 224 圖 (c)）：呈現以 $t_0$ 為中心的**傾斜橢圓亮斑**，可精準貼合線性 chirp 類型的時變頻率成分。

### 6.4 數值實例：3 項三參數原子 vs. 31 項傅立葉級數

[▶ 41:12](https://youtu.be/BdWXIE_7ryk?t=2472)

對應講義 `TFW7.pdf` p. 230（課堂報舊版 p. 205）。

增加參數代表字典的選擇更豐富，讓我們有機會用**極為精簡的項數**精準表達訊號。圖中藍線是一個帶有雜訊的實測／合成訊號，主要能量集中在 $t \in \left[3, 10\right]$ 之間（在 $t = 5$ 處有一個平緩波峰，並在 $t = 8$ 附近快速震盪數次）：

| 展開方式 | 使用項數 | 繪圖顏色 | 正規化均方根誤差（Normalized Root Square Error） | 逼近效果 |
|---|---|---|---|---|
| **傳統傅立葉級數** | **31 項** | 綠線 | **$3.22\%$**（課堂口頭約估 $3.2\%$） | 在原訊號波峰（peak）等多處仍有顯著誤差 |
| **三參數原子展開** | **3 項** | 紅線 | **$0.39\%$**（見下註） | 除雜訊毛邊外，幾乎與藍線完全重疊 |

其中三參數原子展開的 $3$ 項解析式為（`TFW7.pdf` p. 230）：

$$
x\left(t\right) \approx 3 e^{-0.2\pi \left(t - 5\right)^2} + 2.5 e^{-0.4\pi \left(t - 8\right)^2 + j 2\pi t} + 2.5 e^{-0.4\pi \left(t - 8\right)^2 - j 2\pi t}
$$

- 第 1 項對應 $\left(t_0, f_0, \sigma^2\right) = \left(5, 0, 5\right)$（描繪 $t = 5$ 的低頻高斯波峰）；
- 第 2、3 項對應 $\left(t_0, f_0, \sigma^2\right) = \left(8, \pm 1, 2.5\right)$（兩共軛複指數相加即 $5 e^{-0.4\pi\left(t-8\right)^2}\cos\!\left(2\pi t\right)$，描繪 $t = 8$ 處的局部震盪；註：課堂口頭 [▶ 42:46](https://youtu.be/BdWXIE_7ryk?t=2566) 說「$\sigma = 2.5$，倒數是 $0.4$」，實指 $\sigma^2 = 2.5$、$1/\sigma^2 = 0.4$，另原字幕「$F_0$ 等於 8」亦係將 $t_0 = 8$ 聽誤）。
- > ⚠️ 逐字稿缺字：[▶ 43:47](https://youtu.be/BdWXIE_7ryk?t=2627) 原字幕將誤差聽成「$0.9\%$ 左右」，依講義 `TFW7.pdf` p. 230（及下一集開頭老師重述「$0.4\%$ 左右」）應為 **$0.39\%$**（whisper 漏聽了「三」）。

**小結**：透過允許基底的振幅與瞬時頻率隨時間變化，時變基底展開（與延伸出的壓縮感知）能用極少的基底數量達到極高的逼近精度，是時頻分析開拓出的另一個重要分支。

> 【講義補充】`TFW7.pdf` pp. 225–228 另有第 (3) 種基底「Prolate Spheroidal Wave Function (PSWF)」，以及 pp. 229, 231–236「附錄十：Compressive Sensing and Matching Pursuit 的觀念」（含 $L_0 / L_1 / L_2$ norm、Matching Pursuit 貪婪演算法與 Basis Pursuit），本集尚未講到（將於第 20 集繼續介紹）。

（[▶ 44:18](https://youtu.be/BdWXIE_7ryk?t=2658) 老師宣布本週課程結束，未講完的部分留待下週繼續，並提醒尚未領回作業的同學到講台領取。）

---

## 7. 一頁速查表

### 核心轉換與基底公式

| 方法 | 公式 | 關鍵一步／物理意義 |
|---|---|---|
| **S Transform**（`TFW7.pdf` p. 210） | $S_x\left(t, f\right) = \left\lvert f \right\rvert \displaystyle\int_{-\infty}^{\infty} x\left(\tau\right) e^{-\pi\left(t-\tau\right)^2 f^2} e^{-j 2\pi f \tau} d\tau$ | 相當於 Scaled Gabor 取 $\sigma = f^2$：$\left\lvert f \right\rvert \downarrow \implies$ 窗寬 $\uparrow$（頻率清晰、時間模糊）；$\left\lvert f \right\rvert \uparrow \implies$ 窗寬 $\downarrow$（時間清晰、頻率模糊），符合人耳等比音階感知與高頻快變特性 |
| **Generalized S Transform**（`TFW7.pdf` p. 212） | $S_x\left(t, f\right) = \left\lvert s\left(f\right) \right\rvert \displaystyle\int_{-\infty}^{\infty} x\left(\tau\right) e^{-\pi\left(t-\tau\right)^2 s^2\left(f\right)} e^{-j 2\pi f \tau} d\tau$ | 以 $s\left(f\right) = f_0 + f^\alpha\ \left(f_0 > 0,\ 0 < \alpha < 1\right)$ 取代 $f$，避免 $f = 0$ 窗無限寬、高頻窗窄到只剩 $1$ 個取樣點 |
| **Generalized Spectrogram**（`TFW7.pdf` p. 214） | $\mathrm{SP}_{x,w_1,w_2}\left(t, f\right) = G_{x,w_1}\left(t, f\right)\, G_{x,w_2}^{*}\left(t, f\right)$ | $w_1$ 取寬窗（高頻率解析度）、$w_2$ 取窄窗（高時間解析度），兩者相乘兼顧雙軸清晰度；實作時**先算窄窗 STFT**，僅於非零處補算寬窗 STFT，運算量僅略高於單次 STFT |
| **Three-Parameter Atom**（`TFW7.pdf` p. 222） | $\varphi_{t_0, f_0, \sigma}\left(t\right) = \dfrac{2^{1/4}}{\sigma^{1/2}} e^{j 2\pi f_0 t} e^{-\frac{\pi\left(t-t_0\right)^2}{\sigma^2}}$ | 以高斯包絡讓振幅局部化（中心 $t_0$、寬度隨 $\sigma$ 增大而變寬、頻率 $f_0$）；3 項即可達 $0.39\%$ 誤差（遠勝 31 項傅立葉級數的 $3.22\%$） |
| **Four-Parameter Atom / Chirplet**（`TFW7.pdf` p. 223） | $\varphi_{t_0, f_0, \sigma, \eta}\left(t\right) = \dfrac{2^{1/4}}{\sigma^{1/2}} \exp\!\left(j 2\pi \left(f_0 t + \dfrac{\eta}{2} t^2\right) - \dfrac{\pi\left(t-t_0\right)^2}{\sigma^2}\right)$ | 相位升級為二次多項式 $\implies$ 瞬時頻率 $f_{\text{inst}}\left(t\right) = f_0 + \eta t$ 隨時間線性變化，時頻圖為傾斜橢圓亮斑 |

### 三大設計目標對照（1960 年代以後的時頻分析改良）

| 目標 | 典型代表與取捨 |
|---|---|
| 高清晰度＋避免交互項 | Cohen's Class、Polynomial WDF（可達成，但運算量大：Cohen's Class 約為 WDF 的 3 倍） |
| 同時改善運算量 | Gabor-Wigner Transform、Generalized Spectrogram（先算較快／較窄的 STFT，跳過零值點） |
| 精簡稀疏展開 | Time-Variant Basis Expansion（3-parameter atoms、Chirplets）$\implies$ 導向 Matching Pursuit 與 Compressive Sensing |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三參數／四參數原子非正交與過完備字典（over-complete dictionary） | 第 20 集（`TFW7.pdf` pp. 229–236）：以 **Matching Pursuit**（$L_0$ norm 貪婪演算法）與 **Basis Pursuit**（$L_1$ norm 凸最佳化）求解係數，並討論壓縮感知的運算量挑戰 |
| S 轉換「低頻寬窗、高頻窄窗」的多解析度精神 | Ch. XII–XIV（`TFW12–14.pdf`）：**小波轉換（Wavelet Transform）**以伸縮參數 $b$ 達成更系統化的多解析度時頻分析 |
| 四參數 Chirplet 的二次相位與斜向時頻分布 | Ch. VIII（`TFW8.pdf`）：時頻平面上的幾何變換（旋轉、錯切）與**分數傅立葉轉換（FRFT）** |
| 時頻分析大家族總表中的第 (5) 類 | Ch. XI（`TFW11.pdf`）：唯一跳脫傅立葉架構的 **Hilbert-Huang Transform（HHT）** |

---

## 附：本集一句話總結

> **為了突破傳統固定窗 STFT 與非時變傅立葉基底的限制，本集分別以隨頻率縮放窗寬的 S 轉換（及一般化 S 轉換）呼應「低頻重頻率、高頻重時間」的物理直覺、以雙窗相乘的一般化頻譜圖兼顧雙軸高清晰度與低運算量，並以三／四參數時變原子開啟「用極少基底精準逼近非平穩訊號」的稀疏展開思維。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/BdWXIE_7ryk?t=0) 影片開頭從近年時頻分析趨勢清單的第一項句尾切入（「或是說蠻多做法是可以分析研究的」），無法確認錄影前老師列的第一項確切為何（新版 `TFW7.pdf` p. 209 另含「Improvement for the Hilbert-Huang transform」）。
2. [▶ 01:11](https://youtu.be/BdWXIE_7ryk?t=71) 老師口頭補充投影片漏掉的一項趨勢，whisper 辨識為「許可奇 許有三年份」與「這看這個女兒三年」；依發音及新版 `TFW7.pdf` p. 209 第 (2) 項高度疑似為 **time-frequency reassignment**，待回聽原音訊確認。

---

*筆記依據丁建均教授「時頻分析與小波轉換」10/25-3 錄影逐字稿（whisper large-v3-turbo，44:35）與講義 `TFW7.pdf`、`TFW_Write4.pdf`、`TFW1.pdf`、`TFW3.pdf` 整理。*
