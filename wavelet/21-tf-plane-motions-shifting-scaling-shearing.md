---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 21
lecture: 11/1-2（第八週第二節）
date: 11/1
video: https://youtu.be/ffBmrTHgGpc
notes: 講義 `TFW8.pdf`（VIII. Motions on the Time-Frequency Distribution）pp. 237–242（含 p. 241, 243 講義補充）；筆跡檔 `TFW_Write4.pdf` pp. 237–242；另參照 `TFW3.pdf` p. 88、`TFW1.pdf` p. 27
---

# 第 21 集 · 11/1-2：時頻平面的幾何運動——位移、伸縮、錯切與廣義錯切 [▶ 影片](https://youtu.be/ffBmrTHgGpc)

← 上一集：[20](20-matching-pursuit-and-tf-motions-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[22](22-rotation-and-fractional-fourier-transform.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 21 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（1:03:21，whisper large-v3-turbo）＋ 講義 `TFW8.pdf` pp. 237–243、`TFW_Write4.pdf` pp. 237–242（另參照 `TFW3.pdf` p. 88、`TFW1.pdf` p. 27）
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析／時頻分布」常聽成「視頻分析／時評分布／濕平分布／詞頻分布／實評圖／拾幣分布」，「傅立葉轉換」聽成「副列轉換／負列轉換／福育轉換／複列轉換」，「STFT（Short-Time Fourier Transform）」聽成「休泰伏列寸鋒／修太夫妮純佛／修改組業」，「Wigner Distribution Function（韋格納分布）」聽成「維克拉分布／偉格拉分布」，「modulation」聽成「正暖 relation／馬力雷群／滿／Mondulation／Mindulation／拿 H」，「scaling」聽成「spending／scanning／spelling／stealing／十元力」，「dilation」聽成「dination／Illation／diagent／Di-H／Dilection／dellation／逮捩」，「shearing」聽成「虛擬／虛零／虛領／趨励／驅離」，「generalized shearing」聽成「Tenernize 區域／正乃時序力／Jer 乃斯虛零／自由乃時虛擬／最後暖的虛擬／信用暖虛擬」，「twisting」聽成「Twitter／推移／twitting」，「chirp」聽成「chip／休克／修盒／秀德／SHIP／確保／削本」，「convolution」聽成「卡文虛／康弗虛／可能／坦克遜／卡路取／母親母子」，「time / frequency domain」聽成「胎斗面／胎腫面／PiDOMET／開頭面／拍斗面／Fugan-Dobain／徐梗斗面」，「phase」聽成「base／費斯／配色／對式／FACE」，「eigenfunction」聽成「埃格單區」，「lower border／bound」聽成「low bond／low band」，「bandwidth（頻寬）」聽成「平壞／平坦／平方」，「instantaneous frequency（瞬時頻率）」聽成「順時平地／順勢比率／寸子頻率／次子比例」，「平行四邊形」聽成「脾行式边形／平時識別形／平極式变形／平息式平行」，「矩形」聽成「舉行／曲型／曲奇」，「取樣」聽成「取暗」，「real-time」聽成「REALTIE／virtide／Lurotype」，「鯨魚」聽成「金魚／金銀」。以下正文一律依講義還原為正確術語，僅在關鍵數字或公式易生誤解處另行標註。

> 本集正式展開第八章「時頻分布上的幾何運動（Motions on the Time-Frequency Distribution）」。相較於一維傅立葉頻譜僅有調變與縮放兩種操作，二維時頻平面上共有七種幾何運動與變形。本集先從廣播頻段分配與適應性廣義調變出發，說明為何需要對時頻分布進行「整形」，再依序推導前五種操作——**水平位移、垂直位移、伸縮（Dilation）、垂直與水平錯切（乘以 Chirp 與卷積 Chirp）**以及**廣義錯切（高次多項式相位）**——並以鯨魚叫聲為例，示範如何把彎曲帶狀訊號「拉直」成窄矩形以大幅壓縮頻寬與取樣點數。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 從一維傅立葉頻譜到二維時頻平面的七種運動](#1-從一維傅立葉頻譜到二維時頻平面的七種運動)
- [2. 為何要在時頻平面做移動與變形？——從傳統調變到廣義調變](#2-為何要在時頻平面做移動與變形從傳統調變到廣義調變)
- [3. 基本運動：水平位移、垂直位移與伸縮（Dilation）](#3-基本運動水平位移垂直位移與伸縮dilation)
  - [3.1 水平位移（Horizontal Shifting）](#31-水平位移horizontal-shifting)
  - [3.2 垂直位移（Vertical Shifting）](#32-垂直位移vertical-shifting)
  - [3.3 伸縮（Dilation / Scaling）與面積守恆](#33-伸縮dilation--scaling與面積守恆)
  - [3.4 WDF 與 STFT／Gabor 數學性質比較](#34-wdf-與-stftgabor-數學性質比較)
- [4. 錯切（Shearing）：乘以 Chirp 與卷積 Chirp](#4-錯切shearing乘以-chirp-與卷積-chirp)
  - [4.1 垂直錯切：乘以 Chirp 函數](#41-垂直錯切乘以-chirp-函數)
  - [4.2 水平錯切：與 Chirp 函數做卷積（Chirp 的傅立葉轉換推導）](#42-水平錯切與-chirp-函數做卷積chirp-的傅立葉轉換推導)
- [5. 廣義錯切（Generalized Shearing）與訊號整形應用](#5-廣義錯切generalized-shearing與訊號整形應用)
  - [5.1 微笑曲線例子：從二次相位推廣到高次多項式相位](#51-微笑曲線例子從二次相位推廣到高次多項式相位)
  - [5.2 一般化廣義錯切公式](#52-一般化廣義錯切公式)
  - [5.3 反向拉直（Reshaping）與鯨魚叫聲的頻寬壓縮應用](#53-反向拉直reshaping與鯨魚叫聲的頻寬壓縮應用)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：本集課堂口頭引用舊版第一章「第 24 頁」的鯨魚叫聲範例，對應現行新版 `TFW1.pdf` p. 27（相差 3 頁）；其餘第八章投影片頁碼與現行新版 `TFW8.pdf` pp. 237–242 完全一致。

| 主題 | 影片 | 講義 |
|---|---|---|
| 一維頻譜兩種運動 vs. 二維時頻平面七種運動總覽 | [▶ 00:00](https://youtu.be/ffBmrTHgGpc?t=0) | `TFW8.pdf` p. 237、`TFW_Write4.pdf` p. 237 |
| 工程動機：傳統調變、縮放傳窄頻帶與廣義調變 | [▶ 07:06](https://youtu.be/ffBmrTHgGpc?t=426) | `TFW8.pdf` p. 237（延伸講解） |
| 水平位移、垂直位移與伸縮（Dilation） | [▶ 17:56](https://youtu.be/ffBmrTHgGpc?t=1076) | `TFW8.pdf` pp. 238–239、`TFW_Write4.pdf` pp. 238–239 |
| 垂直錯切（乘以 Chirp）與斜率正負判斷 | [▶ 25:05](https://youtu.be/ffBmrTHgGpc?t=1505) | `TFW8.pdf` p. 240（p. 241 補充）、`TFW_Write4.pdf` p. 240 |
| 水平錯切（與 Chirp 卷積）與 Chirp 的 FT 推導 | [▶ 35:16](https://youtu.be/ffBmrTHgGpc?t=2116) | `TFW8.pdf` p. 240、`TFW_Write4.pdf` p. 240、`TFW3.pdf` p. 88 |
| 廣義錯切（高次多項式相位）與微笑曲線範例 | [▶ 48:45](https://youtu.be/ffBmrTHgGpc?t=2925) | `TFW8.pdf` p. 242、`TFW_Write4.pdf` pp. 240, 242 |
| 反向拉直整形應用：鯨魚叫聲與壓縮／取樣／傳輸 | [▶ 57:28](https://youtu.be/ffBmrTHgGpc?t=3448) | `TFW8.pdf` p. 242（p. 243 補充）、`TFW_Write4.pdf` p. 242、`TFW1.pdf` p. 27 |

---

## 1. 從一維傅立葉頻譜到二維時頻平面的七種運動

[▶ 00:00](https://youtu.be/ffBmrTHgGpc?t=0)

承接上一集結尾對第八章的開場（`TFW8.pdf` p. 237），傳統的**傅立葉頻譜（Fourier spectrum）**是**一維（1-D）**函數（僅有頻率軸 $f$），因此能對它做的幾何運動或變形相當單純，只有兩種：

1. **調變（Modulation）**：在時域乘上複指數 $e^{j 2\pi f_0 t}$，使頻譜沿頻率軸平移 $f_0$：
   $$
   e^{j 2\pi f_0 t} x\left(t\right) \xrightarrow{\text{FT}} X\left(f - f_0\right)
   $$
2. **縮放（Scaling）**：在時域將訊號拉寬或壓窄，頻域會呈現反向伸縮（時域變寬則頻域變窄、時域變窄則頻域變寬）：
   $$
   x\!\left(\frac{t}{a}\right) \xrightarrow{\text{FT}} \left|a\right| X\left(af\right)
   $$

[▶ 01:01](https://youtu.be/ffBmrTHgGpc?t=61) 然而，**時頻分析（time-frequency analysis）**展開在**二維（2-D）**平面上（橫軸為時間 $t$、縱軸為頻率 $f$），可用的運動與變形就豐富許多，總共分為 **7 種**（`TFW8.pdf` p. 237）：

### （一）不改變形狀的剛體移動（3 種）

[▶ 01:31](https://youtu.be/ffBmrTHgGpc?t=91) 若暫不改變時頻分布的形狀，單純移動位置或方向，有：
1. **水平位移（Horizontal shifting）**：沿橫軸（時間軸 $t$）左右平移。
2. **垂直位移（Vertical shifting）**：沿縱軸（頻率軸 $f$）上下平移。
3. **旋轉（Rotation）**：在時頻平面上繞原點旋轉特定角度（下集將說明由傅立葉轉換 FT 與分數傅立葉轉換 FRFT 達成）。

### （二）改變形狀的變形（4 種）

[▶ 02:02](https://youtu.be/ffBmrTHgGpc?t=122) 若連同形狀一起改變，則有：
4. **伸縮／縮放（Dilation / Scaling）**：把原本矩形的時頻分布拉成「又矮又胖」或「又高又瘦」，但四個邊彼此依然**維持正交（orthogonal）**，結果**仍是矩形**。
5. **錯切（Shearing）**：
   - 【課堂討論】[▶ 02:35](https://youtu.be/ffBmrTHgGpc?t=155) 老師問英文 *shear* 的原意——當動詞用時專門指「**剪羊毛**」。當剪刀斜著剪過去時，就會切出一個斜向的邊緣。
   - 幾何意義：把原本四邊正交的**矩形**，變成四邊不再正交的**平行四邊形（parallelogram）**，不過其中仍**至少有一對邊維持水平或垂直**。
6. **廣義錯切（Generalized Shearing）**：進一步把原本直線的邊緣彎曲成曲線（例如微笑曲線或波浪帶狀），讓上下兩邊維持平行的曲線偏移（詳見第 5 節）。
7. **扭曲（Twisting）**：[▶ 04:38](https://youtu.be/ffBmrTHgGpc?t=278) 英文 *twist* 即「扭曲（把東西扭成麻花狀）」。與 shearing 相比，twisting 能把原本矩形的時頻分布變成**任意方向、面積不變的平行四邊形**——四個邊都不必再與 $t$ 軸或 $f$ 軸平行（由線性正則轉換 LCT 實現，留待後續集數介紹）。

（[▶ 06:50](https://youtu.be/ffBmrTHgGpc?t=410) 課堂短暫休息並提醒同學繳交作業，剪輯後直接接續講解動機。）

---

## 2. 為何要在時頻平面做移動與變形？——從傳統調變到廣義調變

[▶ 07:06](https://youtu.be/ffBmrTHgGpc?t=426)

【口頭】在推導數學公式之前，老師先從通訊與訊號處理的物理需求出發，說明為什麼我們需要這七種時頻運動。

### 傳統頻域調變與縮放的配合

1. **一般調變（Modulation）**（[▶ 07:22](https://youtu.be/ffBmrTHgGpc?t=442)）：
   - 人耳可聽見的聲音頻率約為 $20\text{ Hz}\text{–}20\text{ kHz}$，因此一段音訊的頻寬約 $20\text{ kHz}$。
   - 廣播電台傳輸時彼此協調分配頻帶：例如第 1 台配 $1.00\text{–}1.02\text{ MHz}$、第 2 台配 $1.02\text{–}1.04\text{ MHz}$、第 3 台配 $1.04\text{–}1.06\text{ MHz}$。
   - 要傳送第 3 台時，只需令調變載波頻率 $f_0 = 1.04\text{ MHz}$，就把原本位於 $\left[0, 20\text{ kHz}\right]$ 的頻譜搬移到 $\left[1.04\text{ MHz}, 1.06\text{ MHz}\right]$ 的空頻帶中。
2. **當空頻帶不夠寬時——Scaling + Modulation**（[▶ 09:57](https://youtu.be/ffBmrTHgGpc?t=597)）：
   - 假設頻譜幾乎都排滿了，第 4 個電台只分到 $5\text{ kHz}$ 的空頻帶（$1.060\text{–}1.065\text{ MHz}$），卻要傳頻寬 $20\text{ kHz}$ 的音訊。
   - 若系統**不要求即時（real-time）**收聽（例如非即時檔案或預錄節目傳輸），就可以先在時域做 **scaling**，將訊號時間寬度**拉寬為原來的 $4$ 倍**，則頻寬會縮小為原來的 $\dfrac{1}{4}$（從 $20\text{ kHz}$ 降為 $5\text{ kHz}$），再調變至 $1.060\text{–}1.065\text{ MHz}$ 送出，接收端再反向縮放還原。
   > ⚠️ 逐字稿缺字：[▶ 10:59](https://youtu.be/ffBmrTHgGpc?t=659) 老師先清楚說明「變寬 4 倍的話，它的頻寬是不是就變成是原本 1/4」，接著 [▶ 11:15](https://youtu.be/ffBmrTHgGpc?t=675) 原字幕誤記為「在 time domain 把信號的寬度變原本的 10 倍」，依前後文 $20\text{ kHz} \to 5\text{ kHz}$ 應為「4 倍」。

### 時頻平面上的廣義調變（Generalized Modulation）

[▶ 12:00](https://youtu.be/ffBmrTHgGpc?t=720) 傳統調變假設「空出來的頻帶是不隨時間改變的固定區間」，但實務上非常浪費頻譜：

- 正如第 1 集提過的，人聲頻率極少超過 $3\text{ kHz}$（真正超過 $3\text{ kHz}$ 多半是非人類的機器噪音、生物叫聲，或是能量隨倍數遞減的整數倍頻諧波），卻隨時固定配給每個電台 $20\text{ kHz}$ 頻寬。
- 若改採**適應性（adaptive）**動態分配，不同時刻空出來的頻帶位置就會隨時間漂移——例如：
  - $t = 0$ 時空頻帶在 $1.04\text{–}1.06\text{ MHz}$；
  - $t = 1$ 時往下移動至 $1.03\text{–}1.05\text{ MHz}$；
  - $t = 2$ 時移至 $1.02\text{–}1.04\text{ MHz}$。
- 這樣的時變空頻帶在時頻平面上構成一個**傾斜的平行四邊形**。此時只要對原本矩形的待傳訊號做**錯切（shearing）**變形為平行四邊形，再搭配**垂直位移（vertical shifting）**，就能像「整形」一樣嚴絲合縫地塞進這塊空閒通道，達成**廣義調變（generalized modulation）**！
- 除了通訊頻寬的有效利用外，這套時頻幾何運動在後續章節的**濾波器設計（filter design）**與**訊號取樣（sampling）**上也扮演關鍵角色。

---

## 3. 基本運動：水平位移、垂直位移與伸縮（Dilation）

[▶ 17:56](https://youtu.be/ffBmrTHgGpc?t=1076)

對應講義 `TFW8.pdf` pp. 238–239（8-1 Basic Motions）與筆跡檔 `TFW_Write4.pdf` pp. 238–239。以下符號中，$S_x\left(t, f\right)$ 代表 STFT 或 Gabor transform，$W_x\left(t, f\right)$ 代表韋格納分布（Wigner Distribution Function, WDF）。

### 3.1 水平位移（Horizontal Shifting）

[▶ 18:05](https://youtu.be/ffBmrTHgGpc?t=1085) 橫軸為時間軸 $t$，因此只要將原訊號 $x\left(t\right)$ 延遲為 $x\left(t - t_0\right)$，時頻分布就會沿橫軸平移 $t_0$（原本在 $t = 0$ 處移到 $t = t_0$）：

$$
\begin{aligned}
x\left(t - t_0\right) &\longrightarrow S_x\left(t - t_0, f\right) e^{-j 2\pi f t_0} \qquad \text{（STFT, Gabor）} \\
x\left(t - t_0\right) &\longrightarrow W_x\left(t - t_0, f\right) \qquad\qquad\;\; \text{（WDF）}
\end{aligned}
$$

### 3.2 垂直位移（Vertical Shifting）

[▶ 18:57](https://youtu.be/ffBmrTHgGpc?t=1137) 與傳統頻域調變完全相同：將訊號乘上複指數載波 $e^{j 2\pi f_0 t}$（其瞬時頻率恆為常數 $f_0$），整個時頻分布就會沿縱軸（頻率軸）向上平移 $f_0$（例如 $f_0 = 1\text{ MHz}$）：

$$
\begin{aligned}
e^{j 2\pi f_0 t} x\left(t\right) &\longrightarrow S_x\left(t, f - f_0\right) \qquad \text{（STFT, Gabor）} \\
e^{j 2\pi f_0 t} x\left(t\right) &\longrightarrow W_x\left(t, f - f_0\right) \qquad \text{（WDF）}
\end{aligned}
$$

### 3.3 伸縮（Dilation / Scaling）與面積守恆

[▶ 19:45](https://youtu.be/ffBmrTHgGpc?t=1185) 對訊號做時間縮放並乘上能量正規化常數 $\dfrac{1}{\sqrt{\left|a\right|}}$，得（`TFW8.pdf` p. 239）：

$$
\begin{aligned}
\frac{1}{\sqrt{\left|a\right|}} x\!\left(\frac{t}{a}\right) &\longrightarrow \approx S_x\!\left(\frac{t}{a}, af\right) \qquad \text{（STFT, Gabor）} \\
\frac{1}{\sqrt{\left|a\right|}} x\!\left(\frac{t}{a}\right) &\longrightarrow W_x\!\left(\frac{t}{a}, af\right) \qquad\;\;\; \text{（WDF）}
\end{aligned}
$$

【課堂討論】[▶ 20:34](https://youtu.be/ffBmrTHgGpc?t=1234) 投影片 `TFW8.pdf` p. 239 畫出一個原本為**圓形**的時頻分布，經過 dilation 後變成左圖「**又高又瘦**」的直橢圓，或右圖「**又矮又胖**」的橫橢圓。請問哪一個對應 $\left|a\right| > 1$、哪一個對應 $\left|a\right| < 1$？

逐步檢驗：
1. **看橫軸（時間軸 $t$）**：因為 $a$ 放在分母（$t/a$），原本發生在 $t = 1$ 的訊號值，縮放後出現在 $\dfrac{t}{a} = 1 \implies t = a$ 的位置。
   - 當 $\left|a\right| > 1$ 時，時間軸被拉長，訊號變化變緩慢，時頻圖沿橫軸**變寬為 $\left|a\right|$ 倍**。
   - 當 $0 < \left|a\right| < 1$ 時，時頻圖沿橫軸**變窄**。
2. **看縱軸（頻率軸 $f$）**：公式中縱軸變數為 $af$。當 $\left|a\right| > 1$ 時，頻率 $f$ 只要變動 $\dfrac{1}{a}$，乘積 $af$ 就相當於原本變動了 $1$，因此沿縱軸**壓扁變窄為 $\dfrac{1}{\left|a\right|}$ 倍**。
3. **結論**：
   - **右圖（又矮又胖）** $\longleftrightarrow$ **$\left|a\right| > 1$**；
   - **左圖（又高又瘦）** $\longleftrightarrow$ **$0 < \left|a\right| < 1$**。
4. **面積不變性（Area Conservation）**（[▶ 22:18](https://youtu.be/ffBmrTHgGpc?t=1338)）：一個軸放大 $\left|a\right|$ 倍、另一個軸同時縮小 $\dfrac{1}{\left|a\right|}$ 倍，相乘剛好抵消：
   $$
   \text{Area}' = \left(\left|a\right| \cdot \Delta T\right)\left(\frac{1}{\left|a\right|} \cdot \Delta F\right) = \Delta T \cdot \Delta F = \text{Area}
   $$
   這與第 1 集所證「時間縮放不改變時頻分布面積與所需取樣點數」完全呼應。

### 3.4 WDF 與 STFT／Gabor 數學性質比較

[▶ 22:51](https://youtu.be/ffBmrTHgGpc?t=1371) 老師特別提醒觀察上述三條定理中 STFT／Gabor 與 WDF 的細微差異：

- **水平位移**：STFT／Gabor 還會多出一個額外的相位因子 $e^{-j 2\pi f t_0}$，而 WDF 連這個相位因子都沒有，直接等於 $W_x\left(t - t_0, f\right)$。
- **伸縮（Dilation）**：STFT／Gabor 只能寫**近似符號（$\approx$）**（因為訊號被縮放了，但 STFT／Gabor 內建的窗函數寬度並未跟著縮放），而 WDF 直接成立**嚴格等號（$=$）**。

因此就純粹的數學變換性質而言，**WDF 比 STFT／Gabor 更為完美**。

---

## 4. 錯切（Shearing）：乘以 Chirp 與卷積 Chirp

[▶ 25:05](https://youtu.be/ffBmrTHgGpc?t=1505)

對應講義 `TFW8.pdf` p. 240 與筆跡檔 `TFW_Write4.pdf` p. 240。要將矩形時頻分布錯切為平行四邊形，有兩種對偶的方法：

1. **乘以 chirp 函數（Chirp Multiplication）**：$x\left(t\right) = e^{j\pi a t^2} y\left(t\right)$
2. **與 chirp 函數做卷積（Chirp Convolution）**：$x\left(t\right) = e^{j\pi \frac{t^2}{a}} * y\left(t\right)$

【課堂討論】[▶ 26:02](https://youtu.be/ffBmrTHgGpc?t=1562) 老師展示兩類平行四邊形——一類**左右兩邊維持垂直**（時間支撐範圍不變、上下邊變斜），另一類**上下兩邊維持水平**（頻率支撐範圍不變、左右邊變斜）——問同學哪一類是「乘上 chirp」、哪一類是「與 chirp 卷積」？老師給出關鍵提示：「**看振幅**」。

> ⚠️ 逐字稿缺字：[▶ 26:32](https://youtu.be/ffBmrTHgGpc?t=1592) 原字幕將「提示，看振幅」誤聽成「提示，看政府」。

> ⚠️ 待確認：[▶ 26:50](https://youtu.be/ffBmrTHgGpc?t=1610) 課堂上同學回答「右邊（是乘 chirp）」、老師接續確認「右邊是乘 chirp、左邊是卷積 chirp」，與現行新版講義 `TFW8.pdf` p. 240 的左右排列（左欄為乘 chirp $x\left(t\right)=e^{j\pi a t^2}y\left(t\right)$、右欄為卷積 chirp $x\left(t\right)=e^{j\pi t^2/a}*y\left(t\right)$）相反，推測當時黑板繪製或舊版投影片排列相反，可回看原影片畫面確認。

其本質幾何對應關係完全明確：
- **乘以 chirp（$e^{j\pi a t^2} y\left(t\right)$）** $\longleftrightarrow$ 時域振幅不變 $\implies$ **垂直錯切（左右兩邊維持垂直、上下邊傾斜）**；
- **卷積 chirp（$e^{j\pi \frac{t^2}{a}} * y\left(t\right)$）** $\longleftrightarrow$ 頻域振幅不變 $\implies$ **水平錯切（上下兩邊維持水平、左右邊傾斜）**。

### 4.1 垂直錯切：乘以 Chirp 函數

[▶ 27:32](https://youtu.be/ffBmrTHgGpc?t=1652) 考慮：

$$
x\left(t\right) = e^{j\pi a t^2} y\left(t\right)
$$

#### 物理直覺與推導

1. **為何時間範圍不變？**
   - 因子 $e^{j\pi a t^2}$ 的絕對值恆為 $\left|e^{j\pi a t^2}\right| = 1$，因此 $\left|x\left(t\right)\right| = \left|y\left(t\right)\right|$。
   - 若原本 $y\left(t\right)$ 僅在 $t \in \left[0, b\right]$ 上有非零值，乘上 chirp 後 $x\left(t\right)$ 仍然只在 $t \in \left[0, b\right]$ 有值，故沿橫軸（時間軸）的邊界完全不會改變。
2. **頻率方向為何線性傾斜？**（[▶ 29:25](https://youtu.be/ffBmrTHgGpc?t=1765)）
   - 計算 chirp 因子 $e^{j\pi a t^2}$ 的**瞬時頻率**：相位 $\phi\left(t\right) = \pi a t^2$ 對 $t$ 微分再除以 $2\pi$：
     $$
     f_{\text{inst}}\left(t\right) = \frac{\phi'\left(t\right)}{2\pi} = \frac{2\pi a t}{2\pi} = a t
     $$
   - 比較「一般垂直位移（調變）」與「垂直錯切」：
     - 乘上 $e^{j 2\pi f_0 t}$：瞬時頻率恆為常數 $f_0$ $\implies$ 所有時刻都垂直平移相同的高度 $f_0$。
     - 乘上 $e^{j\pi a t^2}$：瞬時頻率為 $at$（隨時間線性變化）$\implies$ 本質上就是「**調變量隨時間線性改變的調變**」：在 $t = 0$ 處頻率範圍與原本相同，隨著 $t$ 增大，頻率向上（$a > 0$）或向下（$a < 0$）偏移 $at$！
3. **時頻分布公式**（`TFW8.pdf` p. 240）：
   $$
   \begin{aligned}
   S_x\left(t, f\right) &\approx S_y\left(t, f - at\right) \qquad \text{（STFT, Gabor）} \\
   W_x\left(t, f\right) &= W_y\left(t, f - at\right) \qquad \text{（WDF）}
   \end{aligned}
   $$

#### 【課堂討論】如何判斷示意圖中 $a > 0$ 還是 $a < 0$？

[▶ 31:03](https://youtu.be/ffBmrTHgGpc?t=1863) 老師展示將原本位於第一象限 $t \in \left[0, b\right]$、$f \ge 0$ 的矩形 $S_y\left(t, f\right)$ 錯切為「向**右下方傾斜**」的平行四邊形（`TFW_Write4.pdf` p. 240 左欄上方圖），問同學這是 $a > 0$ 還是 $a < 0$？

老師傳授一個比對公式正負號的通用技巧——**代入特殊邊界點檢驗**：
1. 取原矩形 $S_y\left(t, f\right)$ 的右下角頂點 $\left(t, f\right) = \left(b, 0\right)$（其中 $b > 0$）。
2. 變換後 $S_x\left(t, f\right) \approx S_y\left(t, f - at\right)$，欲對應回原本的 $\left(b, 0\right)$，必須滿足：
   $$
   t = b \quad\text{且}\quad f - ab = 0 \implies f = ab
   $$
3. 觀察向右下傾斜的圖形：在 $t = b > 0$ 處，底邊頂點掉到水平軸下方，也就是 $f < 0$。
4. 因為 $b > 0$ 且 $f = ab < 0$，必得 **$a < 0$**！
5. 反之，若 **$a > 0$**，則 $t$ 越大頻率越往上抬升，圖形向**右上方傾斜**（對應 `TFW_Write4.pdf` p. 240 左欄下方圖）。

> 【講義補充】`TFW8.pdf` p. 241 另附 WDF 下 $W_x\left(t, f\right) = W_y\left(t, f - at\right)$ 的嚴格積分證明（展開 $e^{j\pi a\left(t+\tau/2\right)^2} e^{-j\pi a\left(t-\tau/2\right)^2} = e^{j 2\pi a t\tau}$ 與核函數 $e^{-j 2\pi \tau f}$ 合併），本集課堂未逐步推導。

### 4.2 水平錯切：與 Chirp 函數做卷積（Chirp 的傅立葉轉換推導）

[▶ 35:16](https://youtu.be/ffBmrTHgGpc?t=2116) 接著討論第二種錯切——在時域與 chirp 做卷積（convolution）：

$$
x\left(t\right) = e^{j\pi \frac{t^2}{a}} * y\left(t\right)
$$

核心觀念：**時域卷積（convolution）等同於頻域相乘（multiplication）**！因此只要算出 chirp 函數 $e^{j\pi \frac{t^2}{a}}$ 的傅立葉轉換，就能直接用與 4.1 節完全對偶的觀點理解水平錯切。

> ⚠️ 待確認：[▶ 36:18](https://youtu.be/ffBmrTHgGpc?t=2178)–[▶ 41:03](https://youtu.be/ffBmrTHgGpc?t=2463) 錄影於此約 4 分 45 秒期間音訊幾乎為連續靜音（whisper 觸發幻覺字幕「感謝觀看／法定人數不足／響鐘」），隨後於 `41:03` 從「高斯函數是傅立葉轉換的 eigenfunction」同一句話重新開始推導；若需確認該段是否為設備異常或黑板靜音板書，可回看原影片畫面。

#### Step 1：用「複數縮放的高斯函數」推導 Chirp 的傅立葉轉換

[▶ 41:03](https://youtu.be/ffBmrTHgGpc?t=2463) 老師利用先前學過的高斯函數（Gaussian function）性質（`TFW3.pdf` p. 88）：

1. 高斯函數是傅立葉轉換的特徵函數（eigenfunction）：
   $$
   g\left(t\right) = e^{-\pi t^2} \xrightarrow{\text{FT}} G\left(f\right) = e^{-\pi f^2}
   $$
2. 把 $e^{j\pi \frac{t^2}{a}}$ 改寫為高斯函數乘上**複數縮放（complex scaling）**係數的形式：
   $$
   e^{j\pi \frac{t^2}{a}} = \exp\!\left(-\pi \left(-\frac{j}{a}\right) t^2\right) = \exp\!\left(-\pi \left(\sqrt{-\frac{j}{a}}\, t\right)^2\right) = g\left(c t\right)
   $$
   其中縮放因子 $c = \sqrt{-\dfrac{j}{a}}$（滿足 $c^2 = -\dfrac{j}{a}$，故 $\dfrac{1}{c^2} = -\dfrac{a}{j} = j a$ 且 $\dfrac{1}{c} = \sqrt{ja}$）。
3. 套用傅立葉轉換的縮放性質 $g\left(ct\right) \xrightarrow{\text{FT}} \dfrac{1}{c} G\!\left(\dfrac{f}{c}\right)$：
   $$
   \mathcal{F}\!\left\{e^{j\pi \frac{t^2}{a}}\right\} = \frac{1}{c} \exp\!\left(-\pi \frac{f^2}{c^2}\right) = \sqrt{ja}\, \exp\!\left(-\pi \left(ja\right) f^2\right) = \sqrt{ja}\, e^{-j\pi a f^2}
   $$

> ⚠️ 逐字稿缺字：[▶ 41:33](https://youtu.be/ffBmrTHgGpc?t=2493)–[▶ 42:55](https://youtu.be/ffBmrTHgGpc?t=2575) 課堂於黑板推導複數縮放時，whisper 將「$-\pi t^2$」、「$-\dfrac{j}{a}$」、「$-\pi f^2$」等符號嚴重聽錯為「-J -I-T比方」、「負負責除也」、「負胎近平方」、「4分11次」；此處依高斯縮放推導與前後文還原完整步驟。

**關鍵結論**（[▶ 42:55](https://youtu.be/ffBmrTHgGpc?t=2575)）：**chirp 函數經過傅立葉轉換後，依然是一個 chirp 函數**，而且原本放在分母的參數 $a$，轉到頻域後會跑到分子上！

> **筆跡檔差異註記**：筆跡檔 `TFW_Write4.pdf` p. 240 另以 `TFW3.pdf` p. 88 的高斯積分公式 $\int_{-\infty}^{\infty} e^{-\left(A t^2 + B t\right)} dt = \sqrt{\frac{\pi}{A}}\, e^{B^2 / \left(4A\right)}$ 推導（令 $A = -\frac{j\pi}{a}$、$B = j 2\pi f$），惟筆跡中計算指數項時漏了 $B^2 = \left(j 2\pi f\right)^2 = -4\pi^2 f^2$ 的負號，誤寫為 $\sqrt{ja}\, e^{+j\pi a f^2}$。正確代入結果為：
> $$
> \frac{B^2}{4A} = \frac{-4\pi^2 f^2}{-4j\pi / a} = \frac{\pi a f^2}{j} = -j\pi a f^2 \implies \mathcal{F}\!\left\{e^{j\pi \frac{t^2}{a}}\right\} = \sqrt{ja}\, e^{-j\pi a f^2}
> $$
> 此負號與課堂口頭推導（[▶ 45:00](https://youtu.be/ffBmrTHgGpc?t=2700)）以及講義 `TFW8.pdf` p. 240 的位移結果 $t - af$ 完全吻合。

#### Step 2：從頻域相乘得到水平錯切公式

[▶ 43:25](https://youtu.be/ffBmrTHgGpc?t=2605) 時域卷積轉到頻域成為相乘：

$$
X\left(f\right) = \sqrt{ja}\, e^{-j\pi a f^2} Y\left(f\right)
$$

1. **為何頻率範圍不變？** 乘上純相位因子 $e^{-j\pi a f^2}$（扣除常數係數 $\sqrt{ja}$）不會改變頻譜的非零支撐區間，因此沿縱軸（頻率軸 $f$）的上下邊界維持水平不動。
2. **為何時間軸產生 $-af$ 的位移？**（[▶ 44:29](https://youtu.be/ffBmrTHgGpc?t=2669)）與時域相乘完全對偶：對頻域相位 $\Phi\left(f\right) = -\pi a f^2$ 微分再除以 $2\pi$：
   $$
   \frac{1}{2\pi} \frac{d}{df}\left(-\pi a f^2\right) = -af
   $$
   （回想傅立葉時移性質：$y\left(t - t_0\right) \xrightarrow{\text{FT}} e^{-j 2\pi t_0 f} Y\left(f\right)$，相位斜率為 $-2\pi t_0$ 對應時域右移 $t_0$；此處局部斜率為 $-2\pi \left(af\right)$，故在頻率 $f$ 處的成分在時間軸上右移 $af$，變數替換為 $t \to t - af$。）
   > ⚠️ 逐字稿缺字：[▶ 45:00](https://youtu.be/ffBmrTHgGpc?t=2700) 原字幕誤記「負 A2A3 ... 負 AT」，此處老師一開始口頭誤說成變數 $t$，旋即於 [▶ 45:34](https://youtu.be/ffBmrTHgGpc?t=2734) 自正「這裡我們應該是全部都改成 $f$ 啦」。
3. **時頻分布公式**（`TFW8.pdf` p. 240）：
   $$
   \begin{aligned}
   S_x\left(t, f\right) &\approx S_y\left(t - af, f\right) \qquad \text{（STFT, Gabor）} \\
   W_x\left(t, f\right) &= W_y\left(t - af, f\right) \qquad \text{（WDF）}
   \end{aligned}
   $$
   （註：講義公式聚焦於時頻幾何支撐的變形，省略了由 $\sqrt{ja}$ 帶來的常數振幅因子；若將卷積核正規化為 $\frac{1}{\sqrt{ja}} e^{j\pi \frac{t^2}{a}}$，則連振幅也嚴格相等。）

#### 【課堂討論】檢驗水平錯切中 $a > 0$ 與 $a < 0$ 的方向

[▶ 46:07](https://youtu.be/ffBmrTHgGpc?t=2767) 假設原矩形 $S_y\left(t, f\right)$ 的左上角頂點為 $\left(0, F\right)$（其中 $F > 0$），經過水平錯切後變成「向**右上方傾斜**」的平行四邊形（`TFW8.pdf` p. 240 最右欄下方圖）。這是 $a > 0$ 還是 $a < 0$？

同樣代入特殊頂點驗證：
1. 欲使 $S_x\left(t, f\right) \approx S_y\left(t - af, f\right)$ 對應回原頂點 $\left(0, F\right)$，必須滿足：
   $$
   f = F \quad\text{且}\quad t - aF = 0 \implies t = aF
   $$
   即原頂點 $\left(0, F\right)$ 移動到 $\left(aF, F\right)$。
2. 在向右傾斜的圖形中，頂點移往橫軸正向（$t = aF > 0$），又 $F > 0$，因此必得 **$a > 0$**（同學答對）。
3. 反之，向左傾斜（`TFW8.pdf` p. 240 最右欄上方圖）對應 **$a < 0$**。

> 【講義補充】筆跡檔 `TFW_Write4.pdf` p. 240 另註明：光學繞射中的**菲涅耳轉換（Fresnel transform）**形式為 $e^{j\pi \frac{t^2}{\lambda z}} * y\left(t\right)$，正是 $a = \lambda z$ 的水平錯切特例，本集課堂未講解。

---

## 5. 廣義錯切（Generalized Shearing）與訊號整形應用

[▶ 48:45](https://youtu.be/ffBmrTHgGpc?t=2925)

對應講義 `TFW8.pdf` p. 242 與筆跡檔 `TFW_Write4.pdf` pp. 240, 242。

### 5.1 微笑曲線例子：從二次相位推廣到高次多項式相位

[▶ 48:51](https://youtu.be/ffBmrTHgGpc?t=2931) 在 4.1 節中，乘上二次相位 $e^{j\pi a t^2}$ 能把水平的矩形邊界變成一條「有斜率的直線」。現在老師提出進一步的問題：

> 如果我們希望把原本矩形的時頻分布（橫軸範圍不變），變成上下兩條邊都是彎曲的**「微笑曲線（拋物線）」帶狀區域**，該乘上什麼樣的函數？

【課堂討論】[▶ 50:46](https://youtu.be/ffBmrTHgGpc?t=3046)
- 微笑曲線（拋物線）是一個**二次多項式**；
- 因為瞬時頻率是相位的導數，要讓瞬時頻率成為二次多項式，就應該乘上**三次多項式相位**！

具體推導（[▶ 51:52](https://youtu.be/ffBmrTHgGpc?t=3112)）：假設目標微笑曲線的下緣瞬時頻率為：

$$
f_{\text{inst}}\left(t\right) = c\left(t - t_0\right)^2
$$

正如第一次作業所練習的，已知瞬時頻率反推相位 $\phi\left(t\right)$，只需**對 $t$ 積分再乘以 $2\pi$**：

$$
\phi\left(t\right) = 2\pi \int c\left(t - t_0\right)^2 dt = \frac{2\pi c}{3}\left(t - t_0\right)^3
$$

因此令：

$$
x\left(t\right) = \exp\!\left(j\,\frac{2\pi c}{3}\left(t - t_0\right)^3\right) y\left(t\right)
$$

即可把矩形整形成上下邊平行彎曲的微笑曲線帶狀！依此類推，若乘上**四次多項式**相位，則可產生三次多項式形狀（S 型波浪）的帶狀分布。

### 5.2 一般化廣義錯切公式

[▶ 54:25](https://youtu.be/ffBmrTHgGpc?t=3265) 只要將相位推廣為任意 **$n$ 次多項式**，就能把矩形整形成「左右兩邊仍垂直、上下兩條邊雖非直線但仍維持平行曲線偏移」的任意帶狀形狀，這就是**廣義錯切（Generalized Shearing）**（`TFW8.pdf` p. 242、`TFW_Write4.pdf` p. 242）：

令：

$$
x\left(t\right) = e^{j\phi\left(t\right)} y\left(t\right), \qquad \phi\left(t\right) = \sum_{k=0}^{n} a_k t^k
$$

則相位的瞬時頻率為（常數項 $k = 0$ 微分後消失）：

$$
f_{\text{inst}}\left(t\right) = \frac{\phi'\left(t\right)}{2\pi} = \frac{1}{2\pi} \sum_{k=1}^{n} k a_k t^{k-1}
$$

由此得到 $x\left(t\right)$ 與 $y\left(t\right)$ 的時頻分布關係（`TFW_Write4.pdf` p. 242 填空解答）：

$$
\begin{aligned}
S_x\left(t, f\right) &\cong S_y\!\left(t,\; f - \frac{1}{2\pi} \sum_{k=1}^{n} k a_k t^{k-1}\right) \qquad \text{（STFT, Gabor）} \\
W_x\left(t, f\right) &\cong W_y\!\left(t,\; f - \frac{1}{2\pi} \sum_{k=1}^{n} k a_k t^{k-1}\right) \qquad \text{（WDF）}
\end{aligned}
$$

> 注意：相較於普通 shearing（$n = 2$）在 WDF 下嚴格成立等號，當 $n \ge 3$ 時連 WDF 也改為**近似等號（$\cong$）**（因為高次多項式相位在 WDF 核中展開 $\phi\left(t + \tau/2\right) - \phi\left(t - \tau/2\right)$ 會出現 $\tau^3$ 以上的高階殘項）。

### 5.3 反向拉直（Reshaping）與鯨魚叫聲的頻寬壓縮應用

[▶ 57:28](https://youtu.be/ffBmrTHgGpc?t=3448) 把矩形變成奇形怪狀的彎曲帶狀固然有趣，但它在工程上最大的威力其實在於**反過來做——把原本彎彎曲曲的帶狀訊號「拉直」成極窄的水平矩形**！

#### 實例：鯨魚叫聲（`TFW1.pdf` p. 27，課堂報舊版第 24 頁）

[▶ 58:00](https://youtu.be/ffBmrTHgGpc?t=3480)
- 回顧第一章的鯨魚叫聲時頻圖：它是一條**本身極其狹窄、但頻率隨時間上下大幅擺動（呈現 W 型彎曲）的細長帶狀（belt）**。
- 雖然它在每一個瞬間的頻寬都非常窄，但因為整條軌跡「彎來彎去」，若用傳統外接矩形包覆，總頻寬 $B_0$ 會被撐得非常寬。
- 經過**反向的廣義錯切**把這條彎曲的亮帶拉直（reshaping，老師比喻為「整形」）後，原本的寬頻帶立刻被壓縮成一個**高度極矮的窄矩形**，總頻寬大幅縮小！

#### 帶來的三大訊號處理優勢

[▶ 59:40](https://youtu.be/ffBmrTHgGpc?t=3580)
1. **取樣與資料壓縮（Sampling & Compression）**：由取樣定理 $\Delta_t \le \dfrac{1}{2B}$，頻寬 $B$ 大幅縮小 $\implies$ 取樣間隔 $\Delta_t$ 可大幅拉大 $\implies$ 所需的**取樣點數與儲存資料量大幅減少**！
2. **訊號傳輸（Transmission）**：佔用頻寬越窄，越容易在有限頻譜資源下傳輸。
3. **濾波器設計（Filter Design）**：後續章節會說明如何藉此把時變語音／音訊拉直後更精準地濾除雜訊（`TFW8.pdf` p. 242 列出丁建均教授團隊發表於 EUSIPCO 2012 與 APSIPA ASC 2013 之相關論文；【口頭】[▶ 1:02:18](https://youtu.be/ffBmrTHgGpc?t=3738) 老師提到這是實驗室前幾年才發現的新方法）。

#### 反向拉直的相位設計步驟

[▶ 1:01:16](https://youtu.be/ffBmrTHgGpc?t=3676) 給定一條彎曲帶狀訊號 $y\left(t\right)$：

1. **擬合下邊界（lower border）**：用一個多項式 $p\left(t\right)$ 描述這條帶狀分布的下緣軌跡 $f = p\left(t\right)$（筆跡檔 `TFW_Write4.pdf` p. 242 記為 $f = \phi\left(t\right)$；例如鯨魚訊號的 W 型曲線約可用 $4$ 次多項式逼近）。
2. **積分求相位函數**：
   $$
   \theta\left(t\right) = 2\pi \int p\left(t\right)\,dt
   $$
   （若 $p\left(t\right)$ 為 $4$ 次多項式，則 $\theta\left(t\right)$ 為 $5$ 次多項式。）
3. **關鍵步驟——加負號相乘！** 因為我們要把原本的彎曲趨勢「**扣掉（抵消）**」而不是繼續疊加，必須在指數加上負號：
   $$
   x\left(t\right) = e^{-j\theta\left(t\right)} y\left(t\right) = \exp\!\left(-j\,2\pi \int p\left(t\right)\,dt\right) y\left(t\right)
   $$
   代入廣義錯切公式得：
   $$
   S_x\left(t, f\right) \cong S_y\left(t,\; f + p\left(t\right)\right)
   $$
   檢驗邊界：原本位於下緣 $f_{\text{old}} = p\left(t\right)$ 的點，在 $S_x$ 中對應到 $f + p\left(t\right) = p\left(t\right) \implies f = 0$，亦即整條彎曲帶狀的下邊界被完全拉平貼齊 $f = 0$ 軸，成為一個極窄的水平矩形！

> 【講義補充】`TFW8.pdf` p. 243 另列出廣義錯切的頻域對偶版本（水平方向彎曲帶狀）：若 $x\left(t\right) = h\left(t\right) * y\left(t\right)$ 且 $h\left(t\right) = \mathrm{IFT}\!\left(\exp\!\left(j\sum_{k=0}^{n} a_k f^k\right)\right)$，則 $S_x\left(t, f\right) \cong S_y\!\left(t + \frac{1}{2\pi}\sum_{k=1}^{n} k a_k f^{k-1},\; f\right)$（WDF 亦同），本集課堂未講解。

[▶ 1:02:48](https://youtu.be/ffBmrTHgGpc?t=3768) 至此，二維時頻平面七種幾何運動的前五種（Horizontal Shifting、Vertical Shifting、Dilation、Shearing、Generalized Shearing）已全部講解完畢；剩下的最後兩種——**旋轉（Rotation）**與**扭曲（Twisting）**——老師宣布先下課休息 10 分鐘，於下一集（第 22 集）繼續介紹。

---

## 6. 一頁速查表

### 時頻平面五種幾何運動公式總表（`TFW8.pdf` pp. 238–242）

| 運動類型 | 時域操作 | STFT / Gabor 結果 | WDF 結果 | 關鍵推導／幾何直覺 |
|---|---|---|---|---|
| 水平位移 | $x\left(t - t_0\right)$ | $S_x\left(t - t_0, f\right) e^{-j 2\pi f t_0}$ | $W_x\left(t - t_0, f\right)$ | 沿時間軸右移 $t_0$；WDF 無額外相位項 |
| 垂直位移（調變） | $e^{j 2\pi f_0 t} x\left(t\right)$ | $S_x\left(t, f - f_0\right)$ | $W_x\left(t, f - f_0\right)$ | 瞬時頻率恆為 $f_0$，沿頻率軸上移 $f_0$ |
| 伸縮（Dilation） | $\dfrac{1}{\sqrt{\left|a\right|}} x\!\left(\dfrac{t}{a}\right)$ | $\approx S_x\!\left(\dfrac{t}{a}, af\right)$ | $W_x\!\left(\dfrac{t}{a}, af\right)$ | $\left|a\right| > 1$ 時域變寬、頻域變窄（矮胖）；面積守恆；WDF 為嚴格等號 |
| 垂直錯切（乘 Chirp） | $x\left(t\right) = e^{j\pi a t^2} y\left(t\right)$ | $\approx S_y\left(t, f - at\right)$ | $W_y\left(t, f - at\right)$ | 時域振幅不變 $\implies$ 左右邊維持垂直；$f_{\text{inst}} = at$（$a>0$ 向右上傾、$a<0$ 向右下傾） |
| 水平錯切（卷積 Chirp） | $x\left(t\right) = e^{j\pi \frac{t^2}{a}} * y\left(t\right)$ | $\approx S_y\left(t - af, f\right)$ | $W_y\left(t - af, f\right)$ | $\mathcal{F}\!\left\{e^{j\pi t^2/a}\right\} = \sqrt{ja}\, e^{-j\pi a f^2}$ $\implies$ 頻域相乘，上下邊維持水平（$a>0$ 向右傾、$a<0$ 向左傾） |
| 廣義錯切（乘高次相位） | $x\left(t\right) = e^{j\sum_{k=0}^{n} a_k t^k} y\left(t\right)$ | $\cong S_y\!\left(t, f - \dfrac{1}{2\pi}\sum_{k=1}^{n} k a_k t^{k-1}\right)$ | $\cong W_y\!\left(t, f - \dfrac{1}{2\pi}\sum_{k=1}^{n} k a_k t^{k-1}\right)$ | 瞬時頻率為 $n-1$ 次多項式；$n \ge 3$ 時連 WDF 亦為近似等號 |

### 兩大核心技巧速記

| 技巧 | 公式／步驟 | 用途 |
|---|---|---|
| **Chirp 的傅立葉轉換**（複數縮放高斯） | $e^{-\pi t^2} \xrightarrow{\text{FT}} e^{-\pi f^2}$ 令 $t \to \sqrt{-\frac{j}{a}}\, t \implies \mathcal{F}\!\left\{e^{j\pi t^2/a}\right\} = \sqrt{ja}\, e^{-j\pi a f^2}$ | 證明「時域卷積 chirp $=$ 頻域乘以 chirp」，參數 $a$ 從分母移至分子 |
| **反向拉直整形（Reshaping）** | 擬合下邊界 $f = p\left(t\right)$ $\implies \theta\left(t\right) = 2\pi \int p\left(t\right)\,dt \implies x\left(t\right) = e^{-j\theta\left(t\right)} y\left(t\right)$ | 加上**負號**抵消彎曲趨勢，將鯨魚叫聲等彎曲細帶拉平為極窄矩形，大幅縮減頻寬與取樣點數 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 七種時頻平面運動的剩餘兩種：Rotation 與 Twisting | 第 22–23 集（`TFW8.pdf` pp. 244–273）：傅立葉轉換（$90^\circ$ 旋轉）、分數傅立葉轉換（FRFT，任意角度旋轉）與線性正則轉換（LCT，任意 Twisting） |
| Chirp 乘法、Chirp 卷積與 Dilation 的組合 | 第 23 集（`TFW8.pdf` LCT 分解）：任意線性正則轉換（LCT）與 FRFT 皆可分解為「乘 chirp＋卷積 chirp（或 FT）＋dilation」的串聯實作 |
| 廣義錯切（整形拉直）縮減頻寬 | Ch. IX（`TFW9.pdf`）時頻濾波器設計（將傾斜或彎曲的訊號轉正／拉直後，用最簡單的低通濾波器即可精準濾噪）與 Ch. X（`TFW10.pdf`）高效率取樣、壓縮與廣義調變 |

---

## 附：本集一句話總結

> **在二維時頻平面上，除了位移與面積守恆的伸縮外，乘以 chirp 與卷積 chirp 能分別沿縱軸與橫軸將矩形錯切為平行四邊形，而推廣到高次多項式相位的「廣義錯切」更能反向把彎曲帶狀訊號拉直成極窄矩形，從根本上壓縮頻寬並提升取樣、傳輸與濾波效率。**

---

## ⚠️ 待確認清單

1. [▶ 26:50](https://youtu.be/ffBmrTHgGpc?t=1610) 課堂上老師確認「右邊為乘 chirp、左邊為卷積 chirp」，與現行新版講義 `TFW8.pdf` p. 240 的左右排列（左欄為乘 chirp、右欄為卷積 chirp）相反，推測為當時黑板繪製或舊版投影片排列相反，可回看原影片畫面確認。
2. [▶ 36:18](https://youtu.be/ffBmrTHgGpc?t=2178)–[▶ 41:03](https://youtu.be/ffBmrTHgGpc?t=2463) 錄影於此約 4 分 45 秒期間音訊幾乎為連續靜音（whisper 輸出幻覺字幕「感謝觀看／法定人數不足／響鐘」），隨後於 `41:03` 從「高斯函數是傅立葉轉換的 eigenfunction」同一句接續講解；若需確認該段是否為設備異常或黑板靜音板書，可回看原影片畫面。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/1-2 錄影逐字稿（whisper large-v3-turbo，1:03:21）與講義 `TFW8.pdf`、`TFW_Write4.pdf`（另參照 `TFW3.pdf`、`TFW1.pdf`）整理。*
