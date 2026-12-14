---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 30
lecture: 12/13-1（第十四週第一節）
date: 12/13
video: https://youtu.be/SFhsEDI1e54
notes: 講義 `TFW12.pdf`（XII. Wavelet Transform）pp. 371, 373, 376–377（筆跡檔 `TFW_Write7.pdf` pp. 371–377）；回顧 `TFW1.pdf` pp. 38–41
---

# 第 30 集 · 12/13-1：小波轉換的精神、參考書與 Haar 轉換矩陣的建構 [▶ 影片](https://youtu.be/SFhsEDI1e54)

← 上一集：[29](29-emd-procedure-and-hht-practical-issues.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[31](31-haar-properties-and-continuous-wavelet-transform.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 30 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（24:21，whisper large-v3-turbo）＋ 講義 `TFW12.pdf` pp. 371, 373, 376–377、`TFW_Write7.pdf` pp. 371–377；回顧 `TFW1.pdf` pp. 38–41
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「小波轉換」聽成「小波爪化／小波爪饭／小國找范／小波炒饭／小博轉換」，「短時傅立葉轉換」聽成「修太弗典者／凶害福利／修泰夫妍存放」，「韋格納分布」聽成「過緯跟它的分布／伟格纳分部」，「傅立葉轉換」聽成「福利的成果／負利的轉換／复利液转换／附近轉換」，「Haar 轉換」聽成「哈岑凤／哈旋放／哈锤后／哈存缝／哈传父／哈绸缝／Hot-Code／Hart」，「row」聽成「肉／落／LOW／漏」，「element」聽成「ELEVATE」，「repeat」聽成「语拼／拟拟／律毕特」，「Kronecker product」聽成「Cornet-Pertet／Colent／Connect和Thurt／口蕾的合／头领」，「降取樣（downsampling）」聽成「养治它身体／安身体」，「影像處理」聽成「以下處理／以下主義」，「《Digital Image Processing》」聽成「Diger三寶資料」，「陳之藩」聽成「陳志凡／陳芝凡／沈志凡」，「《旅美小簡》」聽成「女美小姐／李北小姐」，「〈謝天〉」聽成「謝天真／謝田」，「宣統二年」聽成「宣统二连」，「五四運動」聽成「數化運動」。[▶ 20:11](https://youtu.be/SFhsEDI1e54?t=1211) 與 [▶ 21:11](https://youtu.be/SFhsEDI1e54?t=1271) 板書段出現 whisper 幻覺字幕（「優優獨播劇場」、「感謝觀看」）。

> 本集進入第十二章 **小波轉換（Wavelet Transform）**。錄影從老師比較時頻分析與小波轉換的段落中間開始：時頻分析對影像、視訊的輸出維度與計算量太大，小波轉換則**犧牲頻率分析的精細度**、只把訊號粗分成低頻與高頻，**換取計算時間與記憶體大幅減少**。接著老師推薦兩本參考書（Gonzalez & Woods 第 7 章、Mallat），談「小波」譯名與作家**陳之藩**也是研究小波的電機學者；最後介紹小波的前身——**1910 年**提出、為了在沒有電腦的年代減少傅立葉轉換計算量的 **Haar 轉換**，從 2 點（與 2 點 DFT 相同）推廣到 4 點、8 點，歸納出用 **Kronecker product** 遞迴產生 $2N$ 點 Haar 矩陣的規則。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 小波轉換的精神：犧牲頻率精細度，換取計算量](#1-小波轉換的精神犧牲頻率精細度換取計算量)
  - [1.1 時頻分析用在影像、視訊的問題](#11-時頻分析用在影像視訊的問題)
  - [1.2 一維與二維小波轉換的輸出](#12-一維與二維小波轉換的輸出)
  - [1.3 很多應用只需要高頻與低頻](#13-很多應用只需要高頻與低頻)
- [2. 參考書推薦](#2-參考書推薦)
- [3. 「小波」的譯名與陳之藩](#3-小波的譯名與陳之藩)
- [4. Haar 轉換的由來](#4-haar-轉換的由來)
- [5. Haar 轉換矩陣的建構](#5-haar-轉換矩陣的建構)
  - [5.1 2 點：和 2 點 DFT 一模一樣](#51-2-點和-2-點-dft-一模一樣)
  - [5.2 4 點與 8 點](#52-4-點與-8-點)
  - [5.3 一般規則：Kronecker product](#53-一般規則kronecker-product)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：本集錄影從老師講解的中段開始，[▶ 00:00](https://youtu.be/SFhsEDI1e54?t=0)–[▶ 04:25](https://youtu.be/SFhsEDI1e54?t=265) 這段比較時頻分析與小波轉換的內容，對應講義 `TFW12.pdf` p. 373 的「Time frequency analysis 共通的問題」與 `TFW1.pdf` pp. 38–41 的一維／二維小波架構；當時投影片實際停在哪一頁無法從逐字稿確定。

| 主題 | 影片 | 講義 |
|---|---|---|
| 時頻分析用於影像、視訊的計算量問題；小波的精神 | [▶ 00:00](https://youtu.be/SFhsEDI1e54?t=0) | `TFW12.pdf` p. 373；回顧 `TFW1.pdf` pp. 38–41 |
| 參考書推薦 | [▶ 04:25](https://youtu.be/SFhsEDI1e54?t=265) | `TFW12.pdf` p. 371 |
| 「小波」譯名、陳之藩 | [▶ 07:37](https://youtu.be/SFhsEDI1e54?t=457) | `TFW_Write7.pdf` p. 371 |
| Haar 轉換的由來（1910 年，減少計算量） | [▶ 10:42](https://youtu.be/SFhsEDI1e54?t=642) | `TFW12.pdf` pp. 374, 381 |
| 2 點 Haar ＝ 2 點 DFT；4 點、8 點建構 | [▶ 13:56](https://youtu.be/SFhsEDI1e54?t=836) | `TFW12.pdf` p. 376 |
| Kronecker product 一般規則 | [▶ 19:09](https://youtu.be/SFhsEDI1e54?t=1149) | `TFW12.pdf` p. 377 |

---

## 1. 小波轉換的精神：犧牲頻率精細度，換取計算量

### 1.1 時頻分析用在影像、視訊的問題

[▶ 00:00](https://youtu.be/SFhsEDI1e54?t=0) （錄影從句子中間開始。）時頻分析每多一個輸入維度，輸出就多兩個維度（時間＋頻率）：

| 輸入 | 輸入維度 | 時頻分析輸出維度 |
|---|---|---|
| 一維訊號 $x\left(t\right)$ | $1$ | $2$（$t, f$） |
| 影像 $x\left(m, n\right)$ | $2$ | $4$ |
| 視訊（影像＋時間） | $3$ | $6$ |

老師說：對視訊來說輸出就變成六維，計算量實在太龐大，所以**到目前為止還很少用 STFT 或 WDF 做影像處理或視訊處理**。

[▶ 00:46](https://youtu.be/SFhsEDI1e54?t=46) 結論：

- **一維訊號**：STFT 還是比較精準（或比 WDF 合適）的工具；
- **二維以上的訊號**（影像）：小波轉換相對是比較合適的選擇。

### 1.2 一維與二維小波轉換的輸出

[▶ 01:18](https://youtu.be/SFhsEDI1e54?t=78) 小波轉換**犧牲了頻率分析的精細度**：

- STFT 可以對頻率做很細的分析，例如從 $-1000$ Hz 到 $1000$ Hz 的每一個頻率都分析；
- 小波轉換只把訊號**粗略地分成兩個成分**：低頻成分和高頻成分。

**一維情形** [▶ 01:48](https://youtu.be/SFhsEDI1e54?t=108)（回顧 `TFW1.pdf` p. 38）：訊號分別經過一個 lowpass filter $g\left[n\right]$ 和一個 highpass filter $h\left[n\right]$，再各自**降取樣（downsampling）2 倍**：

$$x_{1,L}\left[n\right] = \sum_k x\left[2n - k\right] g\left[k\right], \qquad x_{1,H}\left[n\right] = \sum_k x\left[2n - k\right] h\left[k\right]$$

- 輸出只有兩組；
- 每組長度約為原本的**一半**；
- 合起來長度跟原本差不多。

**二維情形** [▶ 02:21](https://youtu.be/SFhsEDI1e54?t=141)（回顧 `TFW1.pdf` p. 40）：

1. 先沿著一個軸（講義是沿 $n$）做 lowpass 和 highpass，各自降取樣；
2. 對 lowpass 的輸出，再沿另一個軸（$m$）做 lowpass 和 highpass；
3. 對 highpass 的輸出，也沿 $m$ 做 lowpass 和 highpass。

總共得到**四個成分**：

| 成分 | $m$ 方向 | $n$ 方向 |
|---|---|---|
| $x_{1,L}$ | 低頻 | 低頻 |
| $x_{1,H1}$ | 高頻 | 低頻 |
| $x_{1,H2}$ | 低頻 | 高頻 |
| $x_{1,H3}$ | 高頻 | 高頻 |

[▶ 02:51](https://youtu.be/SFhsEDI1e54?t=171) 每個成分經過兩次降取樣，大小都約為原本的 $\frac{1}{4}$，合起來跟原本差不多。

[▶ 03:21](https://youtu.be/SFhsEDI1e54?t=201) 看 `TFW1.pdf` p. 41 的例子（peppers 影像）：

- 兩個方向都是低頻的部分，幾乎就是原影像的**縮圖**——原影像大部分的能量都集中在這裡；
- 其他三個高頻部分，顯示的是原影像的**邊緣**、**紋理**或**雜訊**。

### 1.3 很多應用只需要高頻與低頻

[▶ 03:54](https://youtu.be/SFhsEDI1e54?t=234) 很多應用其實不需要把頻率分得那麼細，只要分出高頻和低頻：

- **邊緣偵測**：高頻就是邊緣，低頻是其他部分；
- **除雜訊**：高頻是雜訊，低頻是訊號。

[▶ 04:25](https://youtu.be/SFhsEDI1e54?t=265) 所以小波轉換的精神就是：

> **犧牲頻率分析的精細度，換取計算時間與記憶體容量的大幅減少。**

---

## 2. 參考書推薦

[▶ 04:25](https://youtu.be/SFhsEDI1e54?t=265) 【口頭】老師說，幾年前開這門課時他找了一大堆小波轉換的教科書來實際測試，**沒有一本覺得好懂**。

[▶ 04:58](https://youtu.be/SFhsEDI1e54?t=298) 【口頭】他的看法：老師或寫書的人應該扮演「**翻譯官**」的角色，把複雜的數學理論翻譯成人人都能懂的理論。[▶ 05:29](https://youtu.be/SFhsEDI1e54?t=329) 很多小波的書寫得不錯，但恐怕只適合教授看，不適合基礎還不夠的大學部或碩士班同學。

講義 p. 371 的兩本主要參考書：

| 書 | 老師的評語 |
|---|---|
| [1] R. C. Gonzalez and R. E. Woods, *Digital Image Processing*, **Chap. 7**, 4th ed., 2017 | [▶ 06:02](https://youtu.be/SFhsEDI1e54?t=362) 影像處理最著名的教科書，很多人看過。**第 7 章**講小波，是大部分同學都看得懂的。講義註：適合初學者。 |
| [2] S. Mallat, *A Wavelet Tour of Signal Processing*, 3rd ed., 2009 | [▶ 06:34](https://youtu.be/SFhsEDI1e54?t=394) 比較難懂，但比起其他參考資料，碩士生比較有機會看得懂。適合覺得上課內容不夠、對自己數學能力有信心、修完本課已有時頻分析基礎的同學挑戰。講義註：可以從 Chapter 4 開始讀。 |

【講義補充】p. 372 另列 Daubechies、Mallat 等經典論文與其他參考書，以及 Kirsanov 的影片 "Wavelets: A mathematical microscope"，課堂沒講。

---

## 3. 「小波」的譯名與陳之藩

[▶ 07:37](https://youtu.be/SFhsEDI1e54?t=457) 【課堂討論】為什麼翻成「小波」？英文 wave**let** 的 "-let" 就是「小」的意思，所以照字面翻成「小波」。

[▶ 08:07](https://youtu.be/SFhsEDI1e54?t=487) 比較早期的文獻也有其他譯名（`TFW_Write7.pdf` p. 371 紅字）：**小波、碎波、漣漪**。老師說「漣漪」是非常文學性的翻譯。

【口頭】[▶ 08:07](https://youtu.be/SFhsEDI1e54?t=487)–[▶ 10:42](https://youtu.be/SFhsEDI1e54?t=642) 老師順便提到作家**陳之藩**：

- 他是《旅美小簡》的作者，前陣子才過世；國中課本的〈謝天〉也是他寫的（「要感謝的人太多了，就謝天罷」）。
- [▶ 08:40](https://youtu.be/SFhsEDI1e54?t=520) 老師分享：跟智慧型手機語音助理道謝時，它回答「要謝的人太多了，那就謝天吧」，這句話就出自陳之藩的〈謝天〉。
- [▶ 09:10](https://youtu.be/SFhsEDI1e54?t=550) 很多人不知道，陳之藩其實是**電機領域**的教授，專業不是文學；他的研究也包括**小波轉換**。小波是 1980 年代的產物，他也是早期研究小波理論的學者之一。
- [▶ 10:12](https://youtu.be/SFhsEDI1e54?t=612) 據說他看論文只看摘要，其餘自己推導；他很自豪地說：如果推導和作者一樣，作者就對了；如果不一樣，往往是作者錯了。

> ⚠️ 待確認：[▶ 09:42](https://youtu.be/SFhsEDI1e54?t=582) 逐字稿說《旅美小簡》「差不多也是在 1970 年出版」，年份聽寫可能有誤，講義沒有資料可對照。

---

## 4. Haar 轉換的由來

[▶ 10:42](https://youtu.be/SFhsEDI1e54?t=642) 和訊號處理的其他領域相比，小波轉換發展得比較晚（**1980 年代**才提出）。但它的前身——**Haar 轉換（Haar transform）**——提出得非常早。Haar 轉換是小波理論的基礎，所以先講它。

[▶ 11:52](https://youtu.be/SFhsEDI1e54?t=712) Haar 轉換在**西元 1910 年**提出（講義 p. 381：A. Haar, *Math. Annal.*, vol. 69, 1910）。

【口頭】[▶ 12:22](https://youtu.be/SFhsEDI1e54?t=742) 1910 年距錄影時已 108 年，是清朝宣統二年，五四運動都還沒發生；不但沒有電腦，連電子計算機都還沒出現。現在大家用傅立葉轉換用得很開心，但在那個年代，**算傅立葉轉換是很費功夫的事**。

[▶ 12:54](https://youtu.be/SFhsEDI1e54?t=774) 所以有人想：傅立葉轉換很 powerful，能有效分析訊號的頻率，但運算麻煩。**有沒有一種轉換，功能跟傅立葉轉換很像，但運算量可以大幅減少？** Haar 轉換就是在這樣的時代背景下產生的。

---

## 5. Haar 轉換矩陣的建構

### 5.1 2 點：和 2 點 DFT 一模一樣

[▶ 13:56](https://youtu.be/SFhsEDI1e54?t=836) 傅立葉轉換最主要的功能是分析訊號的**高頻和低頻成分**。如果訊號只有兩個點 $x_1, x_2$：

- **低頻成分**：兩點相加（平均）$x_1 + x_2$；
- **高頻成分**：兩點相減 $x_1 - x_2$。

寫成矩陣：

$$\mathbf{H}_2 = \begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$$

第一個輸出是兩點相加，第二個是兩點相減。

[▶ 14:57](https://youtu.be/SFhsEDI1e54?t=897) **2 點 Haar 和 2 點 DFT 一模一樣**。驗證：$N = 2$ 的 DFT 是

$$X\left[m\right] = \sum_{n=0}^{1} e^{-j\frac{2\pi mn}{2}} x\left[n\right] = \sum_{n=0}^{1} e^{-j\pi mn} x\left[n\right] = \sum_{n=0}^{1} \left(-1\right)^{mn} x\left[n\right]$$

因為 $e^{-j\pi} = -1$（相位 $180^\circ$）：

- $m$、$n$ 其中一個為 $0$：$\left(-1\right)^0 = 1$；
- $m = n = 1$：$\left(-1\right)^1 = -1$。

所以 2 點 DFT 矩陣就是 $\begin{bmatrix} 1 & 1 \\ 1 & -1 \end{bmatrix}$，和 $\mathbf{H}_2$ 相同（`TFW1.pdf` p. 39 也有同樣的比較）。

[▶ 15:29](https://youtu.be/SFhsEDI1e54?t=929) 但點數增加到 $3$ 點、$4$ 點以上，DFT 就會出現**複數**，甚至**無理數**：

$$e^{-j\frac{2\pi}{N}} = \cos\frac{2\pi}{N} - j\sin\frac{2\pi}{N}$$

例如 $N = 3$ 時 $e^{-j\frac{2\pi}{3}} = -\frac{1}{2} - j\frac{\sqrt{3}}{2}$。

[▶ 16:02](https://youtu.be/SFhsEDI1e54?t=962) 既然 $\left[1, 1\right]$ 代表低頻、$\left[1, -1\right]$ 代表高頻，有人就提出：**點數增加時，仍然維持這種只有 $1$、$-1$（和 $0$）的形態**。

### 5.2 4 點與 8 點

[▶ 16:33](https://youtu.be/SFhsEDI1e54?t=993) 從 2 點變 4 點（講義 p. 376）：

$$\mathbf{H}_4 = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 1 & -1 & -1 \\ 1 & -1 & 0 & 0 \\ 0 & 0 & 1 & -1 \end{bmatrix}$$

- 第 1 個 row：原本 $\left[1, 1\right]$ 變成四個 $1$；
- 第 2 個 row：原本 $\left[1, -1\right]$ 變成前兩點 $1$、後兩點 $-1$；
- 第 3、4 個 row：只有兩個非零元素，$\left[1, -1\right]$ 依序往右放，其餘為 $0$。

[▶ 17:04](https://youtu.be/SFhsEDI1e54?t=1024) 觀察：除了第一個 row 全是 $1$，其他 row 的非零部分都是**一半 $1$、一半 $-1$**。差別在第 2 個 row 四個值都非零，第 3、4 個 row 只有兩個非零。

[▶ 17:34](https://youtu.be/SFhsEDI1e54?t=1054) 從 4 點變 8 點：

$$\mathbf{H}_8 = \begin{bmatrix} 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\ 1 & 1 & 1 & 1 & -1 & -1 & -1 & -1 \\ 1 & 1 & -1 & -1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & 1 & -1 & -1 \\ 1 & -1 & 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & -1 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 & 1 & -1 & 0 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 & 1 & -1 \end{bmatrix}$$

- **前 4 個 row**：把 $\mathbf{H}_4$ 的**每個元素重複兩次**。例如 $\mathbf{H}_4$ 第 4 個 row $\left[0, 0, 1, -1\right]$ → $\left[0, 0, 0, 0, 1, 1, -1, -1\right]$。
- [▶ 18:05](https://youtu.be/SFhsEDI1e54?t=1085) **後 4 個 row**：每個 row 只有兩個非零元素 $\left[1, -1\right]$，沿對角往右下排，其他全為 $0$。

[▶ 18:38](https://youtu.be/SFhsEDI1e54?t=1118) 同理，8 點變 16 點：前 8 個 row 把 $\mathbf{H}_8$ 每個元素重複兩次，後 8 個 row 是 $\left[1, -1\right]$ 沿對角排。依此可推出所有 $2^k$ 點（2、4、8、16、32、64…）的 Haar 轉換。

### 5.3 一般規則：Kronecker product

[▶ 19:09](https://youtu.be/SFhsEDI1e54?t=1149) 講義 p. 377 的一般式：

$$\mathbf{H}_{2N} = \begin{bmatrix} \mathbf{H}_N \otimes \left[1, 1\right] \\ \mathbf{I}_N \otimes \left[1, -1\right] \end{bmatrix}$$

其中 $\mathbf{I}_N$ 是 $N\times N$ 單位矩陣（對角線為 $1$、其餘為 $0$），$\otimes$ 是 **Kronecker product**。

**Kronecker product 的定義** [▶ 19:41](https://youtu.be/SFhsEDI1e54?t=1181)：若 $\mathbf{A}$ 是 $M\times N$ 矩陣，

$$\mathbf{A}\otimes\mathbf{B} = \begin{bmatrix} a_{1,1}\mathbf{B} & a_{1,2}\mathbf{B} & \cdots & a_{1,N}\mathbf{B} \\ a_{2,1}\mathbf{B} & a_{2,2}\mathbf{B} & \cdots & a_{2,N}\mathbf{B} \\ \vdots & \vdots & \ddots & \vdots \\ a_{M,1}\mathbf{B} & a_{M,2}\mathbf{B} & \cdots & a_{M,N}\mathbf{B} \end{bmatrix}$$

即把 $\mathbf{A}$ 的每個元素換成「該元素乘上整個 $\mathbf{B}$」。

（[▶ 20:11](https://youtu.be/SFhsEDI1e54?t=1211)–[▶ 21:41](https://youtu.be/SFhsEDI1e54?t=1301) 老師在黑板舉 $\mathbf{A}\otimes\mathbf{B}$ 的例子，被幻覺字幕蓋掉。）

**為什麼兩部分分別是「重複兩次」和「對角 $\left[1,-1\right]$」？** [▶ 22:12](https://youtu.be/SFhsEDI1e54?t=1332)

- **前 $N$ 個 row**：$\mathbf{H}_N\otimes\left[1, 1\right]$ 把 $\mathbf{H}_N$ 的每個元素 $a$ 換成 $\left[a, a\right]$，就是**每個元素重複兩次**。
- [▶ 23:14](https://youtu.be/SFhsEDI1e54?t=1394) **後 $N$ 個 row**：$\mathbf{I}_N\otimes\left[1, -1\right]$ 把 $\mathbf{I}_N$ 的對角線 $1$ 換成 $\left[1, -1\right]$、其他 $0$ 換成 $\left[0, 0\right]$，結果就是 $\left[1, -1\right]$ 沿對角排列，其餘為 $0$。

**驗證 $\mathbf{H}_4$**（$N = 2$）：

$$\mathbf{H}_2\otimes\left[1, 1\right] = \begin{bmatrix} 1\cdot\left[1,1\right] & 1\cdot\left[1,1\right] \\ 1\cdot\left[1,1\right] & -1\cdot\left[1,1\right] \end{bmatrix} = \begin{bmatrix} 1 & 1 & 1 & 1 \\ 1 & 1 & -1 & -1 \end{bmatrix}$$

$$\mathbf{I}_2\otimes\left[1, -1\right] = \begin{bmatrix} 1\cdot\left[1,-1\right] & 0\cdot\left[1,-1\right] \\ 0\cdot\left[1,-1\right] & 1\cdot\left[1,-1\right] \end{bmatrix} = \begin{bmatrix} 1 & -1 & 0 & 0 \\ 0 & 0 & 1 & -1 \end{bmatrix}$$

上下疊起來正是 $\mathbf{H}_4$。

[▶ 23:45](https://youtu.be/SFhsEDI1e54?t=1425) Haar 轉換除了節省計算量之外，還有什麼物理意義？為什麼說小波理論是從 Haar 轉換衍生的？休息 10 分鐘後繼續。

【講義補充】pp. 374–375 用 8 點 Haar 寫出 $y_1 = x_1 + \cdots + x_8$（低頻）與 $y_2 \sim y_8$（高頻）；p. 378 給第 $2^p + q$ 個 row $h_{p,q}\left[n\right]$ 的封閉式；p. 379 給反轉換 $\mathbf{H}^{-1} = \mathbf{H}^T\mathbf{D}$；p. 382 是小波轉換的發展史。本集沒講到這些頁。

---

## 6. 一頁速查表

### 小波轉換的精神

| | 時頻分析（STFT 等） | 小波轉換 |
|---|---|---|
| 頻率解析 | 很細（每個頻率） | 只分低頻、高頻 |
| 輸出維度 | 輸入維度 $\times 2$（影像 → 4-D，視訊 → 6-D） | 與輸入相同 |
| 輸出大小 | 很大 | 一維：兩組各約 $\frac{1}{2}$；二維：四組各約 $\frac{1}{4}$；合計約等於原本 |
| 適合 | 一維訊號 | 影像等二維以上訊號 |

一維 DWT：$x_{1,L}\left[n\right] = \sum_k x\left[2n-k\right]g\left[k\right]$，$x_{1,H}\left[n\right] = \sum_k x\left[2n-k\right]h\left[k\right]$（$g$ lowpass、$h$ highpass，再降取樣 2 倍）。

### Haar 轉換

| 項目 | 內容 |
|---|---|
| 提出 | 1910 年，A. Haar；目的：像傅立葉轉換一樣分析高低頻，但計算量少 |
| 2 點 | $\mathbf{H}_2 = \begin{bmatrix}1&1\\1&-1\end{bmatrix}$ ＝ 2 點 DFT（$e^{-j\pi mn} = \left(-1\right)^{mn}$） |
| 遞迴 | $\mathbf{H}_{2N} = \begin{bmatrix}\mathbf{H}_N\otimes\left[1,1\right]\\ \mathbf{I}_N\otimes\left[1,-1\right]\end{bmatrix}$ |
| 前 $N$ row | $\mathbf{H}_N$ 每個元素重複兩次 |
| 後 $N$ row | $\left[1,-1\right]$ 沿對角排列 |
| Kronecker | $\mathbf{A}\otimes\mathbf{B}$：把 $a_{i,j}$ 換成 $a_{i,j}\mathbf{B}$ |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Haar 轉換矩陣的建構規則 | 下一集：用規則猜 16 點、32 點 Haar 的特定 row（作業倒數第二題）；Haar 的特性與物理意義（`TFW12.pdf` pp. 378–381） |
| 一維／二維 lowpass + highpass + 降取樣 | 第十四章 Discrete Wavelet Transform（`TFW14.pdf`） |
| 「Haar 是小波的前身」 | 下一集：從 Haar 推廣到小波轉換 |

---

## 附：本集一句話總結

> **小波轉換犧牲頻率分析的精細度、只粗分高低頻，換取計算量與記憶體的大幅減少，因此比時頻分析更適合影像；它的前身是 1910 年為了在沒有電腦的時代簡化傅立葉轉換而提出的 Haar 轉換——2 點時與 DFT 相同，並以 $\mathbf{H}_{2N} = \left[\mathbf{H}_N\otimes\left[1,1\right];\ \mathbf{I}_N\otimes\left[1,-1\right]\right]$ 遞迴產生任意 $2^k$ 點的矩陣。**

---

## ⚠️ 待確認清單

1. [▶ 00:00](https://youtu.be/SFhsEDI1e54?t=0) 錄影從句子中間開始，老師當時投影片停在哪一頁、前面講了什麼，逐字稿無法確定（推定對應 `TFW12.pdf` p. 373 與 `TFW1.pdf` pp. 38–41）。
2. [▶ 09:42](https://youtu.be/SFhsEDI1e54?t=582) 《旅美小簡》出版年份「差不多 1970 年」是逐字稿原話，聽寫可能有誤。

---

*筆記依據丁建均教授「時頻分析與小波轉換」12/13-1 錄影逐字稿（whisper large-v3-turbo，24:21）與講義 `TFW12.pdf`、`TFW_Write7.pdf`、`TFW1.pdf` 整理。*
