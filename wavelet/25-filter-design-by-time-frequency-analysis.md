---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 25
lecture: 11/8-3（第九週第三節）
date: 11/8
video: https://youtu.be/qH6zYaol2DM
notes: 講義 `TFW9.pdf`（IX. Applications of Time-Frequency Analysis for Filter Design，9-1）pp. 274–291（筆跡檔 `TFW_Write5.pdf` pp. 274–291；本集實講 pp. 274–278, 280–290 與 p. 291 Q1，pp. 279, 291 Q2, 292 未展開講）
---

# 第 25 集 · 11/8-3：以時頻分析與分數傅立葉轉換進行濾波器設計 [▶ 影片](https://youtu.be/qH6zYaol2DM)

← 上一集：[24](24-linear-canonical-transform-twisting-and-special-cases.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[26](26-tfa-applications-sampling-and-overview.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 25 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（52:34，whisper large-v3-turbo）＋ 講義 `TFW9.pdf` pp. 274–291、`TFW_Write5.pdf` pp. 274–291
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分析／時頻分布」常聽成「視頻分析／士兵正希／直平分布／食品關係」，「傅立葉轉換」聽成「複裂轉換／副業轉換／負列轉化／伏列存放」，「分數傅立葉轉換（FRFT）」聽成「分速復裂轉換／分出負列純碰／腐血的腐烈純風／飛鳥龍伏列存放」，「cutoff line」聽成「可懂不耐／磕頭不賴／顆頭不賴／殼桶帶／坑頭無賴／科統奈」，「time domain / frequency domain」聽成「開抖面／台頭被／胎頭內／態度里／福沛／浮沛」，「passband / stopband」聽成「PACEP／PlaceBag／40%／StartBag／40大倍」，「chirp function」聽成「chip function／秀和團区／巧合翻群／請問班軍」，「triangular signal」聽成「揣AVR Singer／彩英格」，「Wigner distribution」聽成「維個拉分布／每個納特誤／偉格納」，「Gabor transform」聽成「Gavern存貨／Gable存分／GAPER存貨」，「cross-term」聽成「Costent／CoseTown／護士特」，「$\arctan$ / $\operatorname{arccot}$」聽成「unpaging／contention」，「$\phi$」聽成「Fighter／掰／翻／五百／拜／拜登」，「$\theta$」聽成「系塔／棄塔／西他」，「$u_0$」聽成「幽靈／伏頂／unin」，「1-D / 2-D」聽成「完膽培許／三代分析／塗膽培許／圖亂筆群／主代分析」，「overlap」聽成「不類合／OvenLap」，「校慶放假」聽成「孝顺犯家」。以下正文一律依講義與筆跡檔還原為正確術語，關鍵數值誤聽另於內文標註。

> 本集正式進入第九章「時頻分析在濾波器設計上的應用（Applications of Time-Frequency Analysis for Filter Design）」第 9-1 節：先從**時頻平面截止線（cutoff line）**的幾何觀點重新詮釋傳統時域（垂直線）與頻域（水平線）濾波器，指出當訊號與雜訊在時域、頻域同時重疊時兩者皆會失效；接著利用第八章學過的**分數傅立葉轉換（Fractional Fourier Transform, FRFT）順時針旋轉時頻平面**的特性，建構出能放置**任意角度斜線截止線**的 FRFT 濾波器，完整推導旋轉角度 $\phi$、帶正負號原點距離 $u_0$ 與步階遮罩 $H\left(u\right)$ 的幾何設計流程；並透過**三角波＋Chirp**、**高斯餘弦＋三條 Chirp** 與**三次相位微笑曲線雜訊**三道實戰範例，說明為何應搭配無交叉項的 **Gabor / Gabor-Wigner 轉換**、如何合併平行截止線以減少 FRFT 次數，最後歸納出「FT 限 1-D 頻域分離、FRFT 擴展至 2-D 時頻平面分離」的核心理論與高維度展望。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 訊號分解、濾波器與傳統時域／頻域截止線（9-1）](#1-訊號分解濾波器與傳統時域頻域截止線9-1)
  - [1.1 時域分解與頻域分解（傳統濾波器）](#11-時域分解與頻域分解傳統濾波器)
  - [1.2 時頻觀點：時域＝垂直截止線、頻域＝水平截止線](#12-時頻觀點時域垂直截止線頻域水平截止線)
- [2. 傳統水平與垂直截止線的局限：三角波＋線性 Chirp 雜訊](#2-傳統水平與垂直截止線的局限三角波線性-chirp-雜訊)
- [3. 以分數傅立葉轉換（FRFT）實現任意角度的斜線截止線](#3-以分數傅立葉轉換frft實現任意角度的斜線截止線)
  - [3.1 FRFT 濾波器的三步驟幾何機制與數學定義](#31-frft-濾波器的三步驟幾何機制與數學定義)
  - [3.2 旋轉角度 φ 與截止線方向向量的特例對照](#32-旋轉角度-φ-與截止線方向向量的特例對照)
- [4. FRFT 濾波器設計參數的幾何求法：φ、u₀ 與 H(u)](#4-frft-濾波器設計參數的幾何求法φu-與-hu)
  - [4.1 由截距求旋轉角度 φ（逆時針夾角）](#41-由截距求旋轉角度-φ逆時針夾角)
  - [4.2 步階遮罩 H(u) 與帶正負號的原點距離 u₀](#42-步階遮罩-hu-與帶正負號的原點距離-u)
  - [4.3 雙截止線串聯濾波範例](#43-雙截止線串聯濾波範例)
- [5. 實戰驗證：三角波＋Chirp 雜訊的參數計算與重建](#5-實戰驗證三角波chirp-雜訊的參數計算與重建)
- [6. 濾波器設計應選哪種時頻分布？Gabor vs. Wigner vs. GWT](#6-濾波器設計應選哪種時頻分布gabor-vs-wigner-vs-gwt)
- [7. 進階實戰例題](#7-進階實戰例題)
  - [7.1 例題一（Example I）：高斯調變餘弦訊號＋三個 Chirp 雜訊（4 條截止線 → 3 次 FRFT）](#71-例題一example-i高斯調變餘弦訊號三個-chirp-雜訊4-條截止線--3-次-frft)
  - [7.2 例題二（Example II）：三次相位多項式雜訊（微笑曲線，5 條截止線 → 3 次轉換）](#72-例題二example-ii三次相位多項式雜訊微笑曲線5-條截止線--3-次轉換)
- [8. 理論總結：FT 與 FRFT 濾波器的適用範圍、限制與高維度展望](#8-理論總結ft-與-frft-濾波器的適用範圍限制與高維度展望)
  - [8.1 一階線性相位（FT）vs. 高階多項式相位（FRFT）](#81-一階線性相位ftvs-高階多項式相位frft)
  - [8.2 重要定理：1D 頻域分離 vs. 2D 時頻平面分離](#82-重要定理1d-頻域分離-vs-2d-時頻平面分離)
  - [8.3 FRFT 的極限與往更高維度（3D+）延伸的展望](#83-frft-的極限與往更高維度3d延伸的展望)
- [9. 一頁速查表](#9-一頁速查表)
- [10. 與後續集數的連結](#10-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW9.pdf` 少 $29\text{–}30$ 頁（課堂報的舊版 p. 245、249、250、254、258 分別對應新版 `TFW9.pdf` p. 274、278、280、283、287）。此外，課堂先介紹基礎範例（pp. 277–278）再推導 FRFT 參數設計（pp. 280–283），最後回到範例算角度並接著講兩個進階實戰例題（pp. 285–289）與理論歸納（pp. 284, 290）。本筆記依**影片實際順序**編排，下表一律標示現行 `TFW9.pdf` 頁碼。

| 主題 | 影片 | 講義 |
|---|---|---|
| 9-1 訊號分解、濾波器與傳統時域／頻域截止線 | [▶ 00:00](https://youtu.be/qH6zYaol2DM?t=0) | `TFW9.pdf` pp. 274–276；`TFW_Write5.pdf` p. 275（p. 279 未展開講） |
| 水平與垂直截止線失效範例：三角波＋線性 Chirp 雜訊 | [▶ 05:39](https://youtu.be/qH6zYaol2DM?t=339) | `TFW9.pdf` pp. 277–278；`TFW_Write5.pdf` p. 278 |
| FRFT 濾波器原理、數學定義與方向向量特例 | [▶ 10:37](https://youtu.be/qH6zYaol2DM?t=637) | `TFW9.pdf` pp. 280, 282；`TFW_Write5.pdf` p. 280 |
| FRFT 濾波器參數 $\phi$、$u_0$、$H\left(u\right)$ 幾何設計與雙截止線推導 | [▶ 16:23](https://youtu.be/qH6zYaol2DM?t=983) | `TFW9.pdf` pp. 281, 283；`TFW_Write5.pdf` pp. 281, 283 |
| 三角波＋Chirp 實戰：求瞬時頻率、最佳 $\phi$ 與訊號重建 | [▶ 23:44](https://youtu.be/qH6zYaol2DM?t=1424) | `TFW9.pdf` pp. 277–278；`TFW_Write5.pdf` pp. 277–278 |
| 濾波器設計應選 Gabor Transform 還是 WDF？（交叉項問題） | [▶ 30:34](https://youtu.be/qH6zYaol2DM?t=1834) | `TFW9.pdf` p. 291 Q1（Q2 未講） |
| 例題一（Example I）：高斯餘弦訊號＋三個 Chirp 雜訊 | [▶ 32:08](https://youtu.be/qH6zYaol2DM?t=1928) | `TFW9.pdf` pp. 285–288；`TFW_Write5.pdf` pp. 285–288 |
| 例題二（Example II）：三次相位微笑曲線雜訊 | [▶ 39:57](https://youtu.be/qH6zYaol2DM?t=2397) | `TFW9.pdf` p. 289；`TFW_Write5.pdf` p. 289 |
| 理論總結：FT vs. FRFT 適用範圍、1D vs. 2D 分離與高維展望 | [▶ 44:09](https://youtu.be/qH6zYaol2DM?t=2649) | `TFW9.pdf` pp. 284, 290；`TFW_Write5.pdf` pp. 284, 290 |

---

## 1. 訊號分解、濾波器與傳統時域／頻域截止線（9-1）

### 1.1 時域分解與頻域分解（傳統濾波器）

[▶ 00:00](https://youtu.be/qH6zYaol2DM?t=0) 進入第九章第 9-1 節（`TFW9.pdf` pp. 274–275，課堂舊版 p. 245），先釐清兩個基本定義：

- **訊號分解（signal decomposition）**：把一個複合訊號拆解成數個成分（components）。
- **濾波器（filter）**：保留想要的訊號成分，去除不要的成分（雜訊）。

傳統訊號處理去除雜訊的方式大致分為兩大類：

1. **時域分解（decomposing in the time domain，不需要任何轉換）**（`TFW9.pdf` p. 274）
   - 若訊號（Component 1）與雜訊（Component 2）發生在**不同的時間區段**，只需在時間軸上選一個分界點（criterion）$t = t_0$ 直接截斷即可。
   - 【口頭】[▶ 00:30](https://youtu.be/qH6zYaol2DM?t=30) 生活比喻：一段錄音前 $10$ 分鐘都在講正經事，過了 $10$ 分鐘後開始閒聊無關的話，只要以 $t_0 = 10\text{ min} = 600\text{ s}$ 為界，保留 $t < t_0$、裁掉 $t > t_0$ 即可。
   - **局限**：實務上往往無法在時間上直接切開——例如前 $10$ 分鐘講正經事的同時，背景就夾雜冷氣聲、電風扇聲或外面車聲。

2. **頻域分解（decomposing in the frequency domain，傳統傅立葉濾波器）**（[▶ 01:32](https://youtu.be/qH6zYaol2DM?t=92)，`TFW9.pdf` p. 275）
   - 若訊號與雜訊同時發生，但事前知道它們佔據**不同的頻率範圍**，就可以透過傅立葉轉換（Fourier transform, FT）在頻域切割。
   - 【口頭】例如假設人聲都在 $1000\text{ Hz}$ 以下、機器干擾都在 $1000\text{ Hz}$ 以上，就可設計一個低通濾波器（low-pass filter），保留 $1000\text{ Hz}$ 以下、濾除 $1000\text{ Hz}$ 以上。
   - **講義範例**（[▶ 02:32](https://youtu.be/qH6zYaol2DM?t=152)，`TFW9.pdf` p. 275）：
     $$
     x\left(t\right) = \sin\!\left(4\pi t\right) + \cos\!\left(10\pi t\right)
     $$
     其中 $\sin\!\left(4\pi t\right)$ 對應頻率 $f = \pm 2\text{ Hz}$（假設為訊號），$\cos\!\left(10\pi t\right)$ 對應頻率 $f = \pm 5\text{ Hz}$（假設為雜訊）。做 FT 後在 $2$ 與 $5$ 之間取截止頻率 $\pm f_0$（筆跡檔 `TFW_Write5.pdf` p. 275 取 $f_0 = 3.5$，課堂後面口頭亦舉 $f_0 = 3\text{ Hz}$ 為例），設通帶（passband）$\left|f\right| < f_0$ 時 $H\left(f\right) = 1$、阻帶（stopband）$\left|f\right| > f_0$ 時 $H\left(f\right) = 0$，即得傳統頻域濾波器公式：
     $$
     x_o\left(t\right) = \mathrm{IFT}\!\left[\mathrm{FT}\!\left(x_i\left(t\right)\right) H\left(f\right)\right]
     $$

### 1.2 時頻觀點：時域＝垂直截止線、頻域＝水平截止線

[▶ 03:34](https://youtu.be/qH6zYaol2DM?t=214) 把這兩種傳統做法畫在二維**時頻平面（$t\text{-}f$ plane）**上（`TFW9.pdf` p. 276），會發現極為簡潔的幾何詮釋：

| 傳統濾波方式 | 操作域 | 在時頻平面上的等效幾何 |
|---|---|---|
| 時域直接切割（如 $t_0 = 600\text{ s}$） | 時間軸 $t$ | **垂直方向**的截止線（cutoff line perpendicular to $t$-axis） |
| 傳統 FT 頻域濾波（如 $f_0 = 3\text{ Hz}$） | 頻率軸 $f$ | **水平方向**的截止線（cutoff line perpendicular to $f$-axis） |

[▶ 05:06](https://youtu.be/qH6zYaol2DM?t=306) **關鍵發問**：既然時域切割對應垂直截止線、頻域切割對應水平截止線，那麼我們有沒有辦法做出**其他任意角度**（例如 $45^\circ$、$30^\circ$）的**斜線截止線**，把更複雜的訊號與雜訊分開？這正是接下來整集的核心主題。

（【口頭】[▶ 05:39](https://youtu.be/qH6zYaol2DM?t=339) 老師宣布休息 $10$ 分鐘，影片剪接後直接繼續下一節課。）

> 【講義補充】`TFW9.pdf` p. 279 另以 Wigner 分布 $W_x\left(t, f\right)$ 的支撐集說明：若 $x\left(t\right) = 0$（$t < T_1$ 或 $t > T_2$）則 $W_x\left(t, f\right) = 0$（垂直截止線）；若 $X\left(f\right) = 0$（$f < F_1$ 或 $f > F_2$）則 $W_x\left(t, f\right) = 0$（水平截止線）；並指出其他方向的截止線可藉 **FRFT、LCT 或 Fresnel transform** 實現（本集僅展開 FRFT）。

---

## 2. 傳統水平與垂直截止線的局限：三角波＋線性 Chirp 雜訊

[▶ 05:39](https://youtu.be/qH6zYaol2DM?t=339) 回到教室後，老師先快速複習垂直與水平截止線，接著反問：有沒有什麼情況是**無論水平或垂直截止線都切不乾淨的**？例如在前 $10$ 分鐘且 $1000\text{ Hz}$ 以下的區域內，同時混入了雜訊成分。

[▶ 07:10](https://youtu.be/qH6zYaol2DM?t=430) 考慮講義 `TFW9.pdf` pp. 277–278（課堂舊版 p. 249）的典型例子：

$$
x\left(t\right) = \text{triangular signal} + 0.3\exp\!\left[j\,0.5\left(t - 4.4\right)^2\right]
$$

1. **訊號部分（三角波，triangular signal）**：
   - 【課堂討論】老師問：三角波跟方波（rectangular signal）有什麼關係？學生答：**三角波就是方波自己和自己做卷積（convolution）的結果**。
   - 推論：方波與三角波都是集中在 $t = 0$ 附近且偏低頻的訊號，因此三角波的時頻分布（`TFW9.pdf` p. 278 白色亮團）也集中在原點 $\left(t, f\right) = \left(0, 0\right)$ 附近。
2. **雜訊部分（線性調頻函數，chirp function）**（[▶ 08:30](https://youtu.be/qH6zYaol2DM?t=510)）：
   - 相位為二次多項式 $\Phi\left(t\right) = 0.5\left(t - 4.4\right)^2$，故其瞬時頻率為時間的一次線性函數，在時頻圖上呈現一條由左下往右上延伸的**斜向亮帶**。
3. **為何垂直與水平截止線雙雙失效？**（[▶ 09:01](https://youtu.be/qH6zYaol2DM?t=541)–[▶ 10:04](https://youtu.be/qH6zYaol2DM?t=604)）
   - **垂直切割（時域）**：在 $t \in \left[-2, 2\right]$ 區間內，訊號與 chirp 雜訊同時存在，垂直切無法分離。
   - **水平切割（頻域）**：在 $f \in \left[-0.5, 0.5\right]\text{ Hz}$ 頻帶內，訊號與 chirp 雜訊同樣同時存在，水平切也無法分離。
   - **唯一解方**：在兩者之間的空隙畫一條**斜線方向的 cutoff line**（`TFW_Write5.pdf` p. 278 紅線），才有機會將訊號與雜訊完美分開！

---

## 3. 以分數傅立葉轉換（FRFT）實現任意角度的斜線截止線

### 3.1 FRFT 濾波器的三步驟幾何機制與數學定義

[▶ 10:37](https://youtu.be/qH6zYaol2DM?t=637) 如何做出斜線方向的 cutoff line？這時第八章介紹的**分數傅立葉轉換（Fractional Fourier Transform, FRFT）**就派上用場了（`TFW9.pdf` p. 280，課堂舊版 p. 250）。

回顧第 22 集：角度為 $\phi$ 的 FRFT（記為 $O_F^\phi$）在時頻平面上的幾何效應，就是將整個時頻分布**順時針旋轉（clockwise rotation）角度 $\phi$**。

[▶ 11:42](https://youtu.be/qH6zYaol2DM?t=702) 因此，只要把原本無法用水平／垂直線分開的訊號與雜訊，依照以下**三步驟**處理（對應 `TFW_Write5.pdf` p. 280 流程圖）：

1. **順時針旋轉 $\phi$（做 $O_F^\phi$）**：將原本斜向的分界空隙旋轉至**垂直方向**（平行於縱軸）；
2. **垂直切割（乘上遮罩 $H\left(u\right)$）**：在旋轉後的分數域 $u$ 上直接沿垂直線 $u = u_0$ 切一刀（保留訊號側、濾除雜訊側）；
3. **逆時針轉回原時域（做反轉換 $O_F^{-\phi}$）**：因為 $O_F^{-\phi}$ 與 $O_F^{\phi}$ 互為反轉換（轉 $\phi$ 再轉 $-\phi$ 回到原狀），原本在 $u$ 域的垂直切割線轉回原 $\left(t, f\right)$ 平面後，就變成一條**與縱軸（$f$ 軸）成逆時針夾角 $\phi$ 的斜線 cutoff line**！

[▶ 12:45](https://youtu.be/qH6zYaol2DM?t=765) 將傳統 FT 濾波器與 FRFT 濾波器的數學式並列對比（`TFW9.pdf` p. 280）：

- **傳統 FT 濾波器**：
  $$
  x_o\left(t\right) = \mathrm{IFT}\!\left[\mathrm{FT}\!\left(x_i\left(t\right)\right) H\left(f\right)\right]
  $$
- **FRFT 濾波器**（以 $O_F^\phi$ 與 $O_F^{-\phi}$ 取代 $\mathrm{FT}$ 與 $\mathrm{IFT}$）：
  $$
  x_o\left(t\right) = O_F^{-\phi}\!\left\{O_F^{\phi}\!\left[x_i\left(t\right)\right] H\left(u\right)\right\}
  $$

其中分數傅立葉轉換 $O_F^\phi$ 的積分定義為：

$$
O_F^\phi\!\left(x\left(t\right)\right) = \sqrt{1 - j\cot\phi}\, e^{j\pi\cot\phi \cdot u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \csc\phi \cdot u t}\, e^{j\pi\cot\phi \cdot t^2}\, x\left(t\right)\,\mathrm{d}t
$$

### 3.2 旋轉角度 $\phi$ 與截止線方向向量的特例對照

[▶ 14:46](https://youtu.be/qH6zYaol2DM?t=886) 在旋轉座標系中，順時針旋轉 $\phi$ 後的新橫軸座標為 $u = t\cos\phi + f\sin\phi$，因此分數域的垂直線 $u = u_0$ 在原時頻平面上的直線方程式為：

$$
t\cos\phi + f\sin\phi = u_0
$$

其方向向量正交於法向量 $\left(\cos\phi, \sin\phi\right)$，即為 $\left(-\sin\phi, \cos\phi\right)$（從 $+f$ 軸逆時針偏轉 $\phi$，`TFW9.pdf` p. 282）：

| 旋轉角度 $\phi$ | 截止線方向向量 $\left(-\sin\phi, \cos\phi\right)$ | 幾何與等效濾波器 |
|---|---|---|
| $\phi = 0$ | $\left(0, 1\right)$（垂直） | 不旋轉，直接在**時域**切割 |
| $\phi = 0.15\pi$ | $\left(-\sin 0.15\pi, \cos 0.15\pi\right)$ | 與 $f$ 軸逆時針夾 $27^\circ$ 的斜線 |
| $\phi = 0.35\pi$ | $\left(-\sin 0.35\pi, \cos 0.35\pi\right)$ | 與 $f$ 軸逆時針夾 $63^\circ$ 的斜線 |
| $\phi = 0.5\pi$（$90^\circ$） | $\left(-1, 0\right)$（水平） | 先轉 $90^\circ$（FT）垂直切再轉 $-90^\circ$（IFT），即**傳統頻域濾波器** |

因此，時域切割（$\phi = 0$）與傳統傅立葉濾波器（$\phi = 0.5\pi$）都只是 FRFT 濾波器的兩個特例，透過調整 $\phi$ 就能獲得平面上任意斜角的截止線。

---

## 4. FRFT 濾波器設計參數的幾何求法：$\phi$、$u_0$ 與 $H\left(u\right)$

[▶ 16:23](https://youtu.be/qH6zYaol2DM?t=983) 知道原理之後，實作上要如何從時頻圖上的 cutoff line 算出具體參數 $\phi$ 與 $u_0$？以下對照講義 `TFW9.pdf` pp. 281, 283（課堂舊版 p. 254）與筆跡檔 `TFW_Write5.pdf` pp. 281, 283 的範例推導。

考慮圖中中央藍色的「desired part（訊號）」與右上、左下兩塊灰色的「undesired part（雜訊）」，我們先在時頻圖上（如透過影像處理或目視）畫出兩條斜線 cutoff line：
- **第一條（右上）**：分別與 $t$ 軸、$f$ 軸交於 $\left(t_1, 0\right)$ 與 $\left(0, f_1\right)$（$t_1, f_1 > 0$）；
- **第二條（左下）**：分別與 $t$ 軸、$f$ 軸交於 $\left(-t_0, 0\right)$ 與 $\left(0, -f_0\right)$（$t_0, f_0 > 0$）。

### 4.1 由截距求旋轉角度 $\phi$（逆時針夾角）

[▶ 16:53](https://youtu.be/qH6zYaol2DM?t=1013) **規則（1）**：角度 $\phi$ 由 **cutoff line 與 $f$ 軸之間沿逆時針方向（counter-clockwise）的夾角**決定（`TFW_Write5.pdf` p. 281 紅字標註 `counter-clockwise`）。

【課堂討論】[▶ 17:23](https://youtu.be/qH6zYaol2DM?t=1043) 老師提問：已知右上 cutoff line 通過 $\left(t_1, 0\right)$ 與 $\left(0, f_1\right)$，其與 $f$ 軸的逆時針夾角 $\phi_1$ 該用什麼三角函數表示？學生答：用 $\arctan$！

由第一象限的直角三角形（以夾角 $\phi_1$ 觀之，對邊為橫軸截距 $t_1$、鄰邊為縱軸截距 $f_1$）：

$$
\tan\phi_1 = \frac{t_1}{f_1} \implies \phi_1 = \arctan\!\left(\frac{t_1}{f_1}\right)
$$

同理，左下第二條 cutoff line 通過 $\left(-t_0, 0\right)$ 與 $\left(0, -f_0\right)$，與 $f$ 軸的逆時針夾角為：

$$
\phi_2 = \arctan\!\left(\frac{t_0}{f_0}\right)
$$

### 4.2 步階遮罩 $H\left(u\right)$ 與帶正負號的原點距離 $u_0$

[▶ 18:50](https://youtu.be/qH6zYaol2DM?t=1130) 決定 $\phi$ 後，對訊號做 $O_F^\phi$，再乘上以**單位步階函數（unit step function）**$S\left(u\right)$（$u > 0$ 時為 $1$、$u < 0$ 時為 $0$）定義的濾波遮罩 $H\left(u\right)$（`TFW9.pdf` p. 281）：

- **保留左側（$u < u_0$）、濾除右側（$u > u_0$）**：
  $$
  H\left(u\right) = S\left(-u + u_0\right) = \begin{cases} 1, & u < u_0, \\ 0, & u > u_0. \end{cases}
  $$
  （老師口頭補充，在 $u \ne u_0$ 處亦可等價寫為 $1 - S\left(u - u_0\right)$。）
- **保留右側（$u > u_0$）、濾除左側（$u < u_0$）**：
  $$
  H\left(u\right) = S\left(u - u_0\right) = \begin{cases} 1, & u > u_0, \\ 0, & u < u_0. \end{cases}
  $$

[▶ 20:31](https://youtu.be/qH6zYaol2DM?t=1231) 那麼切割位置 $u_0$ 怎麼求？

【課堂討論】老師問：$u_0$ 由 cutoff line 的哪個幾何量決定？學生答：**到原點的距離**！

**規則（2）**：$u_0$ 等於 **cutoff line 距離原點的距離（注意正負號！）**（`TFW9.pdf` p. 281）。

**幾何推導（直角三角形面積相等）**（[▶ 21:03](https://youtu.be/qH6zYaol2DM?t=1263)，`TFW_Write5.pdf` p. 283）：
- 對第一條通過 $\left(t_1, 0\right)$ 與 $\left(0, f_1\right)$ 的 cutoff line，它與兩座標軸圍成一個兩股長分別為 $t_1, f_1$ 的直角三角形，斜邊長為 $\sqrt{t_1^2 + f_1^2}$。
- 原點到這條直線的垂直距離 $u_1$ 正是斜邊上的高。由兩種面積算法相等：
  $$
  \frac{t_1 f_1}{2} = \frac{u_1 \sqrt{t_1^2 + f_1^2}}{2} \implies u_1 = \frac{t_1 f_1}{\sqrt{t_1^2 + f_1^2}}
  $$
- **正負號判別**（[▶ 22:40](https://youtu.be/qH6zYaol2DM?t=1360)）：將平面順時針旋轉 $\phi$ 後，第一象限的直線 $L_1$ 落在正 $u$ 軸上，故 $u_1 > 0$；而第三象限的第二條直線 $L_2$ 通過 $\left(-t_0, 0\right)$ 與 $\left(0, -f_0\right)$，順時針旋轉 $\phi_2$ 後落在**負 $u$ 軸**上（原點左側），故必須取負號：
  $$
  u_2 = -\frac{t_0 f_0}{\sqrt{t_0^2 + f_0^2}}
  $$
  （從直線方程式 $t\cos\phi + f\sin\phi = u_0$ 驗證亦可直接確認：$L_2$ 代入 $\left(-t_0, 0\right)$ 得 $u_2 = -t_0 \cos\phi_2 < 0$。）

### 4.3 雙截止線串聯濾波範例

[▶ 22:40](https://youtu.be/qH6zYaol2DM?t=1360) 針對 `TFW9.pdf` p. 283 這個需要兩條 cutoff line 的例子，只要將兩次 FRFT 濾波器**串聯**起來（`TFW_Write5.pdf` p. 283 紅字）：

1. **第一次 FRFT 濾波器**（切掉右上雜訊，保留 $u < u_1$）：
   $$
   x_1\left(t\right) = O_F^{-\phi_1}\!\left\{O_F^{\phi_1}\!\left[x\left(t\right)\right] H_1\left(u\right)\right\}, \qquad H_1\left(u\right) = S\left(-u + u_1\right)
   $$
2. **第二次 FRFT 濾波器**（切掉左下雜訊，保留 $u > u_2$）：
   $$
   y\left(t\right) = O_F^{-\phi_2}\!\left\{O_F^{\phi_2}\!\left[x_1\left(t\right)\right] H_2\left(u\right)\right\}, \qquad H_2\left(u\right) = S\left(u - u_2\right)
   $$

總結：$\phi$ 決定直線的**斜率（方向）**，$u_0$（含正負號）決定直線離原點的**距離與方位**；有了 $\left(\phi, u_0\right)$，時頻平面上任意一條直線截止線都可以用 FRFT 濾波器精準實現。

---

## 5. 實戰驗證：三角波＋Chirp 雜訊的參數計算與重建

[▶ 23:44](https://youtu.be/qH6zYaol2DM?t=1424) 現在回到第 2 節的範例（`TFW9.pdf` pp. 277–278），把剛才學的參數設計流程實際算一遍：

$$
x\left(t\right) = \text{triangular signal} + 0.3\exp\!\left[j\,0.5\left(t - 4.4\right)^2\right]
$$

在時域（p. 277 左上）與頻域（p. 277 右上）中，三角波與 chirp 雜訊都在 $0$ 附近重疊，無法分離。但在時頻圖（p. 278）上可以沿著 chirp 雜訊的斜率畫出一條斜線 cutoff line：

### Step 1：計算 Chirp 雜訊的瞬時頻率

【課堂討論】[▶ 24:46](https://youtu.be/qH6zYaol2DM?t=1486) 老師請同學計算這個 chirp 雜訊的瞬時頻率。依「相位微分除以 $2\pi$」：

- 相位：$\Phi\left(t\right) = 0.5\left(t - 4.4\right)^2$
- 導數：$\Phi'\left(t\right) = t - 4.4$
- 瞬時頻率：
  $$
  f_{\text{inst}}\left(t\right) = \frac{\Phi'\left(t\right)}{2\pi} = \frac{1}{2\pi}\left(t - 4.4\right) \approx 0.16\left(t - 4.4\right)
  $$

（因為 $\dfrac{1}{2\pi} = \dfrac{0.5}{\pi} \approx 0.159 \approx 0.16$。）這條直線在 $t = 4.4$ 處穿過 $f = 0$，以平緩的正斜率 $m = \dfrac{1}{2\pi}$ 往右上緩慢上升。

### Step 2：由斜率求最佳 FRFT 角度 $\phi$

[▶ 26:53](https://youtu.be/qH6zYaol2DM?t=1613) 令 cutoff line 平行於這條 chirp 軌跡（斜率 $m = \dfrac{1}{2\pi}$）：

1. 先設這條斜線與正 $f$ 軸的**順時針**夾角為 $\theta$，則它與正 $t$ 軸的夾角為 $\dfrac{\pi}{2} - \theta$。
2. 由斜率定義（[▶ 28:02](https://youtu.be/qH6zYaol2DM?t=1682)）：
   $$
   \tan\!\left(\frac{\pi}{2} - \theta\right) = \cot\theta = \frac{1}{2\pi} \implies \theta = \operatorname{arccot}\!\left(\frac{1}{2\pi}\right)
   $$
3. **關鍵負號修正**（[▶ 28:32](https://youtu.be/qH6zYaol2DM?t=1712)）：FRFT 濾波器的參數 $\phi$ 定義為 cutoff line 與 $f$ 軸的**逆時針**夾角，但這裡的 $\theta$ 是**順時針**夾角，因此必須加上負號：
   $$
   \phi = -\theta = -\operatorname{arccot}\!\left(\frac{1}{2\pi}\right)
   $$

> 【講義補充】筆跡檔 `TFW_Write5.pdf` p. 277 另註明 $\phi = -\operatorname{arccot}\!\left(\dfrac{1}{2\pi}\right) \equiv \pi - \operatorname{arccot}\!\left(\dfrac{1}{2\pi}\right)\ (\mathrm{mod}\ \pi)$，兩者對應同一條直線斜率（相差 $\pi$ 僅使旋轉後座標反號）。

### Step 3：分數域切割與重建結果

[▶ 29:03](https://youtu.be/qH6zYaol2DM?t=1743) 對混合訊號做角度為 $\phi = -\operatorname{arccot}\!\left(\dfrac{1}{2\pi}\right)$ 的 FRFT（`TFW9.pdf` p. 277 左下圖）：
- 原本在時域與頻域都鋪滿全區的 chirp 雜訊，因為其斜向軌跡剛好被旋轉成垂直線，能量瞬間集中成一個極窄的尖峰（位於 $u > u_0$ 處）；
- 三角波訊號則集中在 $u = 0$ 附近（$u < u_0$），兩者完全分開！
- 在紅虛線 $u_0$ 處設濾波遮罩（保留 $u < u_0$、令 $u > u_0$ 為 $0$），再做 $O_F^{-\phi}$ 轉回時域，得到的重建訊號（p. 277 右下圖）幾乎與原始理想三角波完全一致，僅有肉眼難以察覺的微小誤差。

---

## 6. 濾波器設計應選哪種時頻分布？Gabor vs. Wigner vs. GWT

[▶ 30:34](https://youtu.be/qH6zYaol2DM?t=1834) 在進入更複雜的例題之前，老師先提出講義 `TFW9.pdf` p. 291 的思考題 Q1：

> **問題**：時頻分析有兩大家族——**Gabor Transform（GT）**與 **Wigner Distribution Function（WDF）**，在**濾波器設計**這個應用上，比較適合用哪一種？原因為何？

【課堂討論】學生回答並由老師總結：
1. **濾波器問題天生就是多成分（multi-component）問題**：只要有「訊號＋雜訊」，就至少已經有兩個成分；更何況訊號本身（如 $\cos$ 含正負頻率）或雜訊本身還可能包含多個成分。
2. **WDF 的致命缺點**：成分之間（訊號內部各成分、訊號與雜訊、雜訊與雜訊）會產生劇烈的**交叉項（cross-term）**，把時頻圖填滿假訊號，根本無從判斷哪裡是訊號、哪裡是雜訊，也就無法設計適當的 cutoff line。
3. **結論**：在濾波器設計與訊號分解應用上，**較適合使用沒有交叉項的 Gabor Transform**（或其他無交叉項的時頻分布）；若同時想兼顧高清晰度，則可用 **Gabor-Wigner Transform（GWT）**（將 GT 與 WDF 相乘，既壓抑交叉項又保留 WDF 的高解析度）。

---

## 7. 進階實戰例題

### 7.1 例題一（Example I）：高斯調變餘弦訊號＋三個 Chirp 雜訊（4 條截止線 → 3 次 FRFT）

[▶ 32:08](https://youtu.be/qH6zYaol2DM?t=1928) 對應講義 `TFW9.pdf` pp. 285–288（課堂舊版 p. 258 對應新版 p. 287）與筆跡檔 `TFW_Write5.pdf` pp. 285–288。本題時頻圖的橫軸為時間 $t$、縱軸為角頻率 $\omega = 2\pi f$。

#### 題目設定（`TFW9.pdf` p. 285）
- **原始訊號**：
  $$
  s\left(t\right) = 2\cos\!\left(5t\right)\exp\!\left(-\frac{t^2}{10}\right)
  $$
  因為 $\cos\!\left(5t\right) = \dfrac{1}{2}\left(e^{j5t} + e^{-j5t}\right)$，**訊號本身就已經包含兩個成分**（位於 $\omega = +5$ 與 $\omega = -5$）。光看純訊號的 WDF（圖 (c)），在 $\omega = 0$ 處就已經出現明顯的震盪交叉項！
- **雜訊（三個線性 Chirp 成分）**：
  $$
  n\left(t\right) = 0.5 e^{j\,0.23 t^2} + 0.5 e^{j\,0.3 t^2 + j\,8.5 t} + 0.5 e^{j\,0.46 t^2 - j\,9.6 t}
  $$
  > ⚠️ 逐字稿缺字：[▶ 33:12](https://youtu.be/qH6zYaol2DM?t=1992) 原字幕誤記第二項為「$0.3t^2 + 0.5t$」、第三項為「$0.4t^2$ 減掉 $9.6t$」，依講義 `TFW9.pdf` p. 285 正確式應為 $0.3t^2 + 8.5t$ 與 $0.46t^2 - 9.6t$。
- **觀測訊號**：$f\left(t\right) = s\left(t\right) + n\left(t\right)$（筆跡亦記作 $x\left(t\right) = s\left(t\right) + n\left(t\right)$）。

#### 時頻分布比較（`TFW9.pdf` pp. 286–287）
1. **WDF of $f\left(t\right)$（圖 (d)）**：[▶ 33:43](https://youtu.be/qH6zYaol2DM?t=2023) 兩成分訊號加上三成分雜訊共五個成分，交叉項密密麻麻佈滿整張圖，完全無法分辨訊號與雜訊。
2. **Gabor Transform of $f\left(t\right)$（圖 (e)、(f)）**：[▶ 34:13](https://youtu.be/qH6zYaol2DM?t=2053) 雖然條帶較粗、清晰度稍低，但毫無交叉項——可以一眼辨識出中央兩團橢圓訊號（$\omega = \pm 5$）與三條斜向 chirp 雜訊，而且訊號與雜訊之間**沒有重疊**。
3. **Gabor-Wigner Transform（GWT，圖 (g)）**：[▶ 34:44](https://youtu.be/qH6zYaol2DM?t=2084) 將 GT 與 WDF 相乘，同時消除交叉項並大幅提高清晰度。
4. **設計截止線（圖 (h)、(i)）**：在 GT 或 GWT 上共畫出 **4 條斜線 cutoff lines**（$L_1, L_2, L_3, L_4$），其中 $L_1, L_2$ 夾住穿過中間的第一條 chirp 雜訊，$L_3$ 隔開左上方的第二條雜訊，$L_4$ 隔開右下方的第三條雜訊。

#### 為何 4 條截止線只需要做 3 次 FRFT 濾波器？

【課堂討論】[▶ 35:47](https://youtu.be/qH6zYaol2DM?t=2147) 老師問：剛才兩條截止線要做兩次 FRFT，這裡有 **4 條截止線（$L_1, L_2, L_3, L_4$）**，卻只需要做 **3 次** FRFT 濾波器，哪一次可以省掉？為什麼？

學生答：**因為 $L_1$ 與 $L_2$ 互相平行（斜率相同）！**（`TFW_Write5.pdf` p. 287 紅字：`4 cutoff lines, 3 FrFT filters, ∵ L1 and L2 has the same gradient`。）

[▶ 36:47](https://youtu.be/qH6zYaol2DM?t=2207) **具體做法（`TFW9.pdf` p. 288，`TFW_Write5.pdf` p. 288）**：
1. **第 1 次 FRFT（同時處理平行的 $L_1$ 與 $L_2$）**：
   - 因 $L_1, L_2$ 斜率相同，與縱軸的夾角 $\phi$ 也完全相同。
   - 做一次 $O_F^\phi$ 後（圖 (j)），$L_1$ 與 $L_2$ 同時轉成垂直線 $u = u_1$ 與 $u = u_2$，夾在中間的第一條 chirp 雜訊濃縮成一條集中在 $u = 0$ 附近的垂直窄帶。
   - 在分數域乘上帶阻（講義圖 (k) 標記為 High pass filter，因濾除 $u = 0$ 附近成分）遮罩：
     $$
     H\left(u\right) = \begin{cases} 0, & u_1 < u < u_2 \quad\text{（stopband，濾除 } L_1, L_2 \text{ 之間的雜訊）}, \\ 1, & \text{otherwise} \quad\text{（passband，保留兩側訊號與其餘部分）}. \end{cases}
     $$
     > ⚠️ 逐字稿缺字：[▶ 37:53](https://youtu.be/qH6zYaol2DM?t=2273) 原字幕誤記「我們在 $u_1$ 和 $u_2$ 它中間增益為一，然後在其他的地方它的增益為一」，依講義筆跡檔 `TFW_Write5.pdf` p. 288 與緊接下文 [▶ 38:53](https://youtu.be/qH6zYaol2DM?t=2333)（「中間設成 stopband、其他地方設成 passband」），應為 $u_1 < u < u_2$ 處增益為 **$0$**、其餘為 **$1$**。
   - 做 $O_F^{-\phi}$ 轉回（圖 (l)），中央雜訊即完全消除！
2. **第 2 次 FRFT（處理 $L_3$）**：依 $L_3$ 的斜率與到原點距離設計第 2 個 FRFT 濾波器，切掉左上雜訊。
3. **第 3 次 FRFT（處理 $L_4$）**：依 $L_4$ 的斜率與到原點距離設計第 3 個 FRFT 濾波器，切掉右下雜訊。

#### 重建結果（[▶ 39:24](https://youtu.be/qH6zYaol2DM?t=2364)，`TFW9.pdf` p. 288 圖 (m)、(n)）
三次 FRFT 濾波後的重建訊號（綠線）與原始訊號（藍線）幾乎完美重合，**均方誤差（mean square error, MSE）僅 $0.1128\%$**（課堂口頭約稱 $0.1\%$）。

---

### 7.2 例題二（Example II）：三次相位多項式雜訊（微笑曲線，5 條截止線 → 3 次轉換）

[▶ 39:57](https://youtu.be/qH6zYaol2DM?t=2397) 對應講義 `TFW9.pdf` p. 289 與筆跡檔 `TFW_Write5.pdf` p. 289。此例中，原點附近的高斯狀實訊號受到一個**三次相位**複指數雜訊干擾：

$$
x\left(t\right) = \text{Signal} + 0.7\exp\!\left(j\,0.032 t^3 - j\,3.4 t\right)
$$

#### 計算雜訊的瞬時頻率（微笑曲線）
【課堂討論】[▶ 40:30](https://youtu.be/qH6zYaol2DM?t=2430) 老師請同學計算雜訊的瞬時頻率（注意老師開場口誤說了一次「瞬時頻率是三階多項式」，隨即更正為「相位是三階多項式」）：
- 相位：$\Phi\left(t\right) = 0.032 t^3 - 3.4 t$（三次多項式）
- 瞬時角頻率：$\omega_{\text{inst}}\left(t\right) = \Phi'\left(t\right) = 0.096 t^2 - 3.4$（二次多項式）
- 瞬時頻率（以 Hz 計）：
  $$
  f_{\text{inst}}\left(t\right) = \frac{0.096 t^2 - 3.4}{2\pi}
  $$
- **幾何形狀**：這是一條開口向上的二次拋物線（「微笑曲線」），最低點出現在 $t = 0$ 處（$\omega = -3.4$，即 $f = -\dfrac{3.4}{2\pi}$）。

#### 時頻分布與 5 條截止線的精簡策略
1. **WDF（圖 (c)）**（[▶ 41:01](https://youtu.be/qH6zYaol2DM?t=2461)）：三次以上相位的訊號在 WDF 內部會產生強烈的自交叉項（鬼影），徹底遮蔽中央的訊號。
2. **GT（圖 (d)）與 GWT（圖 (e)）**：清楚呈現中央訊號與下方彎曲的微笑曲線雜訊，兩者互不重疊。
3. **5 條直線截止線包圍訊號**（[▶ 42:06](https://youtu.be/qH6zYaol2DM?t=2526)，圖 (e) 藍色虛線）：
   - $2$ 條垂直線（$t = t_1$ 與 $t = t_2$）；
   - $1$ 條水平線；
   - $2$ 條斜線（一左傾、一右傾，在下方交成 V 字形貼合微笑曲線底部）。

【課堂討論】[▶ 42:06](https://youtu.be/qH6zYaol2DM?t=2526)–[▶ 43:39](https://youtu.be/qH6zYaol2DM?t=2619) 老師提問：這 **5 條 cutoff lines** 需要做幾次 FRFT（或 FT）濾波器？
- 同學先回答 $4$ 次（因為兩條垂直線平行，可合併成一次）。
- 老師再引導：還能更少嗎？關鍵在於**這兩條垂直線可以直接在時域切割，根本不需要做轉換**（`TFW_Write5.pdf` p. 289 紅字）：
  $$
  x_1\left(t\right) = \begin{cases} x\left(t\right), & t_1 < t < t_2, \\ 0, & \text{otherwise}. \end{cases}
  $$
- 因此實際上只需要做 **3 次轉換濾波器**（`TFW_Write5.pdf` p. 289 紅字：`5 cutoff lines, 3 times of FrFT filters`）：
  1. **水平截止線**：$\phi = \dfrac{\pi}{2}$（即一般 FT 濾波器）；
  2. **第一條斜線**：$\phi > 0$ 的 FRFT 濾波器；
  3. **第二條斜線**：$\phi < 0$ 的 FRFT 濾波器。
  > ⚠️ 逐字稿缺字：[▶ 43:07](https://youtu.be/qH6zYaol2DM?t=2587) 原字幕將「一個 $\phi$ 是正的，另外一個 $\phi$ 是負的」兩度誤聽為「呆失症的」，此處依圖 (e) 兩條對稱斜線（一負斜率對應 $\phi > 0$、一正斜率對應 $\phi < 0$）還原。

#### 重建結果（[▶ 44:09](https://youtu.be/qH6zYaol2DM?t=2649)，`TFW9.pdf` p. 289 圖 (f)）
經過「時域截斷＋$3$ 次 FRFT／FT 濾波」後，還原訊號與原訊號幾乎無異，**MSE 僅 $0.3013\%$**（課堂口頭約稱 $0.3\%$）。

---

## 8. 理論總結：FT 與 FRFT 濾波器的適用範圍、限制與高維度展望

### 8.1 一階線性相位（FT）vs. 高階多項式相位（FRFT）

[▶ 44:39](https://youtu.be/qH6zYaol2DM?t=2679) 歸納講義 `TFW9.pdf` p. 284（筆跡檔 `TFW_Write5.pdf` p. 284）：

- **傳統傅立葉轉換（FT）最適合濾除的雜訊**：正弦／複指數函數的線性組合 $\exp\!\left(j n_1 t\right)$。
  - 相位為一次多項式 $n_1 t \implies$ 瞬時頻率 $f = \dfrac{n_1}{2\pi}$ 為**常數**，在時頻平面上是一條**水平線**，因此用水平 cutoff line（FT）即可完美分離。
- **分數傅立葉轉換（FRFT）適合濾除的雜訊**：高階多項式相位複指數函數的組合：
  $$
  \exp\!\left[j\left(n_k t^k + n_{k-1} t^{k-1} + n_{k-2} t^{k-2} + \cdots + n_2 t^2 + n_1 t\right)\right]
  $$
  - 相位為 $k$ 階多項式 $\implies$ 瞬時頻率為 $k - 1$ 階多項式（例如 $k = 2$ 的 chirp 函數 $\exp\!\left(j n_2 t^2\right)$ 對應斜直線；$k = 3$ 對應拋物線／微笑曲線；更高階對應彎彎曲曲的曲線）。
  - 只要瞬時頻率隨時間變化而不再是水平直線，水平切割便經常失效，此時就必須借助 FRFT 的多角度斜線 cutoff line 才能將訊號與雜訊分離。

### 8.2 重要定理：1D 頻域分離 vs. 2D 時頻平面分離

[▶ 47:50](https://youtu.be/qH6zYaol2DM?t=2870) 講到這裡，老師拋出一個反思問題：**FRFT 濾波器是萬能的嗎？有沒有連斜線截止線也無能為力的時候？**

【課堂討論】學生答：**當訊號與雜訊在二維時頻平面上直接重疊（overlap）的時候！**

由此導出本節最重要的核心定理（`TFW9.pdf` p. 290、`TFW_Write5.pdf` p. 290）：

> **重要理論（Important Theory）**：
> 1. **傅立葉轉換（FT）**只能濾除在**一維頻域（1-D frequency domain）**中不與訊號重疊的雜訊。
> 2. **分數傅立葉轉換（FRFT）**可以濾除在**二維時頻平面（2-D time-frequency plane）**中不與訊號重疊的雜訊。
> 3. **限制**：若訊號與雜訊在二維 $t\text{-}f$ 平面上**依然重疊**，則無法以 FRFT 將雜訊濾除（`TFW_Write5.pdf` p. 290：「*If the signal and noise parts are overlapped in the $t\text{-}f$ plane, we cannot use the FrFT to remove the noise.*」）。

**直覺比較**（[▶ 49:59](https://youtu.be/qH6zYaol2DM?t=2999)）：兩個物件在二維平面上不重疊的機率，遠高於把它們壓扁投影到一維頻率軸上還不重疊的機率。這就是為什麼把濾波器從傳統 FT 升級到時頻分析＋FRFT，能處理的雜訊類型會大幅增加。

### 8.3 FRFT 的極限與往更高維度（3D+）延伸的展望

【口頭】[▶ 51:10](https://youtu.be/qH6zYaol2DM?t=3070) 順著「1D 頻域 → 2D 時頻平面」的升維思路，老師進一步拋出開放研究方向：

- 既然升到 2D 可以讓更多在 1D 重疊的訊號與雜訊分離，未來有沒有辦法把訊號展開到 **3D 甚至更高維度**來做分離？
- 例如近年興起的壓縮感知（compressive sensing）或三參數、四參數方法（如在時間與頻率之外加入尺度、chirp rate 等參數的原子，參考 `TFW9.pdf` pp. 306–307 年表中的 four-parameter atom / chirplet 與 compressive sensing），本質上就是在比「時間＋頻率」更高的參數維度中對訊號進行分解，藉此更有效分離雜訊——這留待同學們未來發揮創意探索。

> ⚠️ 待確認：[▶ 51:34](https://youtu.be/qH6zYaol2DM?t=3094) whisper 此段將關鍵術語轉錄為「壓縮壇值」與「三個參數或是視頻參數的 matter」，依語境及講義 `TFW9.pdf` pp. 306–307 推斷原話應為「壓縮感知（compressive sensing）」及「三個參數或四個參數的 method（或 atom）」，待回聽原音確認老師口頭確切用詞。

【口頭】[▶ 52:04](https://youtu.be/qH6zYaol2DM?t=3124) 下課提醒：下週為臺大校慶放假停課一次，下下週（11/22）繼續講解時頻分析與 FRFT 的其他應用。

> 【講義補充】
> - `TFW9.pdf` p. 291 思考題 Q2（筆跡檔 `TFW_Write5.pdf` p. 291）：「Cutoff lines 有可能是非直線的嗎？」筆跡檔示範可利用第八章的**廣義錯切（generalized shearing）** $x_1\left(t\right) = e^{j\theta\left(t\right)} x\left(t\right)$（其中 $\theta\left(t\right) = -2\pi\int\phi\left(t\right)\,\mathrm{d}t$），將曲線邊界 $f = \phi\left(t\right)$ 拉直成水平線，再以 FT 濾波後乘回 $e^{-j\theta\left(t\right)}$，本集課堂未講。
> - `TFW9.pdf` p. 292 列出 FRFT／LCT 最佳濾波器相關參考文獻（Zalevsky & Mendlovic 1996、Kutay et al. 1997、Barshan et al. 1997、Ozaktas et al. 2000、Pei & Ding 2007），pp. 293–308 為 9-2 隨機過程與附錄十二時頻分析年表，本集未講。

---

## 9. 一頁速查表

### FRFT 濾波器核心公式與幾何設計

| 概念 | 公式／規則 | 關鍵推導／物理意義 |
|---|---|---|
| 傳統 FT 濾波器（`TFW9.pdf` p. 275） | $x_o\left(t\right) = \mathrm{IFT}\!\left[\mathrm{FT}\!\left(x_i\left(t\right)\right) H\left(f\right)\right]$ | 時頻平面上的**水平**截止線（$\phi = 0.5\pi$）；時域直接切割為**垂直**截止線（$\phi = 0$） |
| FRFT 濾波器（`TFW9.pdf` p. 280） | $x_o\left(t\right) = O_F^{-\phi}\!\left\{O_F^{\phi}\!\left[x_i\left(t\right)\right] H\left(u\right)\right\}$ | $O_F^\phi$ 順時針轉 $\phi \to$ 垂直切 $u = u_0 \to O_F^{-\phi}$ 轉回 $\implies$ 放置方向 $\left(-\sin\phi, \cos\phi\right)$ 的斜線 cutoff line |
| 角度參數 $\phi$（`TFW9.pdf` pp. 281, 283） | 過 $\left(t_1, 0\right), \left(0, f_1\right)$：$\phi = \arctan\!\left(\dfrac{t_1}{f_1}\right)$；斜率 $m > 0$：$\phi = -\operatorname{arccot}\!\left(m\right)$ | $\phi$ 為 cutoff line 與 $f$ 軸之**逆時針**夾角；順時針夾角 $\theta$ 需加負號 $\phi = -\theta$ |
| 距離參數 $u_0$（`TFW9.pdf` pp. 281, 283） | $u_1 = \dfrac{t_1 f_1}{\sqrt{t_1^2 + f_1^2}}$（第一象限）；$u_2 = -\dfrac{t_0 f_0}{\sqrt{t_0^2 + f_0^2}}$（第三象限） | 由直角三角形面積 $\frac{1}{2} t_1 f_1 = \frac{1}{2} u_1 \sqrt{t_1^2 + f_1^2}$ 得原點到直線距離；落於負 $u$ 軸須取負號 |
| 步階濾波遮罩（`TFW9.pdf` p. 281） | 保留 $u < u_0$：$H\left(u\right) = S\left(-u + u_0\right)$；保留 $u > u_0$：$H\left(u\right) = S\left(u - u_0\right)$ | 若兩條 cutoff line **平行**，同一組 $\phi$ 即可在分數域用帶阻／帶通遮罩（如 $u_1 < u < u_2$ 設 $0$）一次處理 |
| 時頻分布選擇（`TFW9.pdf` p. 291 Q1） | 選 **Gabor Transform（GT）** 或 **GWT**，避免 WDF | 訊號＋雜訊天生為多成分，WDF 會產生交叉項干擾 cutoff line 設計 |
| 分離能力理論（`TFW9.pdf` pp. 284, 290） | FT：1-D 頻域不重疊（$\exp\left(j n_1 t\right)$）；FRFT：2-D 時頻平面不重疊（高階相位 $\exp\left(j\sum n_m t^m\right)$） | 2D 不重疊機率遠高於 1D；但若 2D 時頻平面上仍重疊，FRFT 亦無法分離 |

### 本集三道實戰範例對照

| 範例 | 訊號與雜訊 | 截止線配置 | 實際轉換次數 | 重建誤差 |
|---|---|---|---|---|
| 三角波＋Chirp（pp. 277–278） | 三角波 $+ 0.3 e^{j\,0.5\left(t - 4.4\right)^2}$ | $1$ 條斜線（斜率 $m = \frac{1}{2\pi}$，$\phi = -\operatorname{arccot}\!\left(\frac{1}{2\pi}\right)$） | $1$ 次 FRFT | 幾近無誤差 |
| Example I（pp. 285–288） | $2\cos\!\left(5t\right) e^{-t^2/10} + 3$ 個 Chirp 雜訊 | $4$ 條斜線（$L_1 \parallel L_2$，$L_3$，$L_4$） | **$3$ 次** FRFT（平行線 $L_1, L_2$ 合併） | $\text{MSE} = 0.1128\%$ |
| Example II（p. 289） | 高斯狀訊號 $+ 0.7 e^{j\,0.032 t^3 - j\,3.4 t}$（微笑曲線） | $5$ 條線（$2$ 垂直 $+ 1$ 水平 $+ 2$ 斜線） | **$3$ 次**（$2$ 垂直直接時域截斷；$1$ FT $+ 2$ FRFT） | $\text{MSE} = 0.3013\%$ |

---

## 10. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 時頻平面截止線、2D 分離與白雜訊濾波 | `TFW9.pdf` 第 9-2 節（pp. 293–301，隨機過程與白雜訊 SNR＝$10\log_{10}\!\left(E_{\text{signal}} / \sigma A\right)$ 的時頻濾波器分析） |
| FRFT 與時頻分析的工程應用延伸 | 第 26 集（`TFW10.pdf` Ch. X：時頻分析於取樣定理推廣、調變多工、訊號辨識與通訊系統等其他應用） |
| 多參數分解與高維展開（chirplet / compressive sensing） | 後續課程與進階訊號處理研究（如小波轉換與稀疏表示，參考 `TFW9.pdf` 附錄十二 pp. 306–308） |

---

## 附：本集一句話總結

> **把傳統時域（垂直線）與頻域（水平線）濾波器放進二維時頻平面後，藉助 FRFT 順時針旋轉 $\phi$、於分數域切割 $u_0$ 再逆時針轉回 $-\phi$，就能以任意斜角截止線濾除高階相位雜訊，將可分離條件從 1-D 頻域全面升級至 2-D 時頻平面。**

---

## ⚠️ 待確認清單

1. [▶ 51:34](https://youtu.be/qH6zYaol2DM?t=3094) whisper 此段將口述術語聽成「壓縮壇值」與「三個參數或是視頻參數的 matter」，依前後文與講義年表（`TFW9.pdf` pp. 306–307）推斷原話應為「壓縮感知（compressive sensing）」及「三個參數或四個參數的 method（或 atom）」，待回聽原影片音軌確認確切用詞。

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/8-3 錄影逐字稿（whisper large-v3-turbo，52:34）與講義 `TFW9.pdf`、`TFW_Write5.pdf` 整理。*
