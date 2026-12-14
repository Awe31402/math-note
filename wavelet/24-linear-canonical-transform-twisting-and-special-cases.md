---
course: 時頻分析與小波轉換（臺大電機系，丁建均）
episode: 24
lecture: 11/8-2（第九週第二節）
date: 11/8
video: https://youtu.be/1TznJzJTdvU
notes: 講義 `TFW8.pdf`（VIII. Motions on the Time-Frequency Distribution）pp. 237, 264–273（筆跡檔 `TFW_Write4.pdf` pp. 264–272；本集實講 pp. 264–272，p. 273 未講）
---

# 第 24 集 · 11/8-2：線性完整轉換（LCT）的扭曲效應、特例與光學系統分析 [▶ 影片](https://youtu.be/1TznJzJTdvU)

← 上一集：[23](23-linear-canonical-transform-intro.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[25](25-filter-design-by-time-frequency-analysis.md) →

> **課程**：時頻分析與小波轉換（Time-Frequency Analysis and Wavelet Transform），臺大電機系 — 第 24 集
> **講者**：丁建均教授
> **來源**：YouTube 錄影逐字稿（44:12，whisper large-v3-turbo）＋ 講義 `TFW8.pdf` pp. 237, 264–273、`TFW_Write4.pdf` pp. 264–272
> **標記說明**：
> - `【口頭】` 講者口頭補充，講義沒有
> - `【課堂討論】` 講者提問、學生回答
> - `【講義補充】` 講義或筆跡檔有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「時頻分布／時頻分析」常聽成「視頻分析／士兵分布／時期分布／詞頻分布」，「傅立葉轉換」聽成「複裂轉換／副業轉換／負列轉換／負面轉換／復列轉換」，「線性完整轉換（LCT）」聽成「羅興T／LGD／L型／線性丸子轉換／信息完整轉化／線性化妝轉化／解析框枕」，「Wigner 分布」聽成「尾連輛特固」，「平行四邊形」聽成「練習式／比起四邊形／PC是變形／平行識別型」，「chirp function」聽成「秀的班群／球員環境／球」，「convolution」聽成「坎如群／唐烏虛／卡布奇／可能無群」，「shearing」聽成「虛擬／H」，「scaling」聽成「scanning／spending／10A名」，「rotation」聽成「Lotation／Location」，「Fresnel transform」聽成「粉面的成果／Permail存放／fination」，「free space」聽成「B-State／Espace／腐力space」，「透鏡（lens）」聽成「後進／後期／透氣／過氣」，「焦距（focal length）」聽成「飆距／交區／校區」，「光腦（optical computer）」聽成「彎腦／關鬧」，「光學」聽成「官學／關權」，「$\delta$ 函數」聽成「$\beta$ 番源／Beta 關係」，「rectangular / sinc function」聽成「Latengar班群／性格翻循」，「$\lambda$」聽成「耐達／氮磨／暗達／大」，「$z_1, z_2$」聽成「D1, D2／DY, EQ／E1, 尼瓦」，「$X_{\left(a,b,c,d\right)}$」聽成「大寫的 S 下標 ABCD」，「mapping」聽成「mating／Making」，「time reversal」聽成「tiny2次／它離二次」，「phase / intensity」聽成「配色／face／影片整理／entity／intentional」，「identity operation」聽成「癌症的一群／I等等兩個類型」。以下正文一律依講義與筆跡檔還原為正確術語，不再逐處標註。

> 本集承接第 23 集的**線性完整轉換（Linear Canonical Transform, LCT）**定義，完成第八章「時頻分布上的運動與變形」：先講解 LCT 在時頻平面上將中心在原點的矩形自由**扭曲（twisting）**成等面積平行四邊形的幾何效果，並以實例反求 $2\times 2$ 參數矩陣；接著總結第八章七大時頻變換，從定義式逐一推導 **FRFT、FT、IFT、Fresnel 轉換（與 chirp 卷積）、乘以 chirp、縮放（scaling）** 皆為 LCT 的特例；最後進入「附錄十一」，展示如何用 $2\times 2$ LCT 矩陣乘法統一分析**自由空間傳播、球面透鏡與透鏡成像系統**，以純線性代數優雅重現**光學傅立葉轉換、光腦構想、薄透鏡倒立成像與光學分數傅立葉轉換**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. LCT 的自由度與時頻平面上的扭曲（Twisting）效應](#1-lct-的自由度與時頻平面上的扭曲twisting效應)
  - [1.1 從四個參數到三個自由度](#11-從四個參數到三個自由度)
  - [1.2 韋格納分布（WDF）的 LCT 扭曲關係式](#12-韋格納分布wdf的-lct-扭曲關係式)
  - [1.3 例題：由矩形扭曲至平行四邊形——反求 ABCD 矩陣](#13-例題由矩形扭曲至平行四邊形反求-abcd-矩陣)
- [2. 時頻平面七大變換總回顧與「完整（Canonical）」的涵義](#2-時頻平面七大變換總回顧與完整canonical的涵義)
  - [2.1 第八章七種時頻分布運動總覽](#21-第八章七種時頻分布運動總覽)
  - [2.2 為何稱為 Linear「Canonical」Transform？](#22-為何稱為-linearcanonicaltransform)
- [3. LCT 的特例家族：從 FRFT、Fresnel 轉換到縮放與 Chirp 運算](#3-lct-的特例家族從-frftfresnel-轉換到縮放與-chirp-運算)
  - [3.1 分數傅立葉轉換（FRFT）、FT、IFT 與恆等運算](#31-分數傅立葉轉換frftftift-與恆等運算)
  - [3.2 與 Chirp 卷積（Fresnel Transform）的配方法推導](#32-與-chirp-卷積fresnel-transform的配方法推導)
  - [3.3 乘以 Chirp（Chirp Multiplication）與縮放（Scaling）](#33-乘以-chirpchirp-multiplication與縮放scaling)
- [4. 附錄十一：LCT 與光學系統的對應關係](#4-附錄十一lct-與光學系統的對應關係)
  - [4.1 自由空間傳播：Fresnel Transform 與距離／波長的散射物理意義](#41-自由空間傳播fresnel-transform-與距離波長的散射物理意義)
  - [4.2 球面透鏡（Spherical Lens）：乘以 Chirp 與純相位效應](#42-球面透鏡spherical-lens乘以-chirp-與純相位效應)
  - [4.3 典型光學系統（自由空間＋透鏡＋自由空間）的矩陣串接](#43-典型光學系統自由空間透鏡自由空間的矩陣串接)
- [5. 以 LCT 統一解釋經典光學現象與光腦構想](#5-以-lct-統一解釋經典光學現象與光腦構想)
  - [5.1 焦距配置（1f–1f 系統）：光學傅立葉轉換、繞射與光腦](#51-焦距配置1f1f-系統光學傅立葉轉換繞射與光腦)
  - [5.2 兩倍焦距配置（2f–2f 系統）：一般成像條件與倒立成像](#52-兩倍焦距配置2f2f-系統一般成像條件與倒立成像)
  - [5.3 等距配置（對稱透鏡系統）：光學分數傅立葉轉換與下章預告](#53-等距配置對稱透鏡系統光學分數傅立葉轉換與下章預告)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

> 註：錄影年份的舊版講義頁碼比現行新版 `TFW8.pdf` 少 $29$ 頁（課堂報的舊版 p. 235、238、239、240 對應新版 `TFW8.pdf` p. 264、267、268、269）。下表一律以現行講義頁碼標示。

| 主題 | 影片 | 講義 |
|---|---|---|
| LCT 自由度與時頻平面扭曲（Twisting）公式 | [▶ 00:00](https://youtu.be/1TznJzJTdvU?t=0) | `TFW8.pdf` pp. 264, 266–267 |
| 例題：矩形扭曲成平行四邊形，反求 $a, b, c, d$ | [▶ 03:42](https://youtu.be/1TznJzJTdvU?t=222) | `TFW8.pdf` p. 267；`TFW_Write4.pdf` p. 267 |
| 第八章七大時頻變換總回顧與 Canonical 意義 | [▶ 09:28](https://youtu.be/1TznJzJTdvU?t=568) | `TFW8.pdf` pp. 237–244, 255, 264 |
| LCT 的各項特例推導（FRFT、Fresnel、Chirp 乘法、Scaling） | [▶ 13:04](https://youtu.be/1TznJzJTdvU?t=784) | `TFW8.pdf` pp. 264, 268；`TFW_Write4.pdf` p. 268 |
| 附錄十一（1）：自由空間傳播（Fresnel Transform）與散射物理解釋 | [▶ 17:35](https://youtu.be/1TznJzJTdvU?t=1055) | `TFW8.pdf` p. 269；`TFW_Write4.pdf` p. 269 |
| 附錄十一（2）：球面透鏡（Chirp Multiplication）與純相位特性 | [▶ 24:56](https://youtu.be/1TznJzJTdvU?t=1496) | `TFW8.pdf` p. 270；`TFW_Write4.pdf` p. 270 |
| 附錄十一（3）：自由空間＋透鏡＋自由空間之矩陣串接 | [▶ 28:29](https://youtu.be/1TznJzJTdvU?t=1709) | `TFW8.pdf` pp. 265, 271 |
| 經典光學現象重現：$z_1 = z_2 = f$（光學 FT 與光腦）、$z_1 = z_2 = 2f$（倒立成像）、$z_1 = z_2$（光學 FRFT） | [▶ 30:33](https://youtu.be/1TznJzJTdvU?t=1833) | `TFW8.pdf` p. 272；`TFW_Write4.pdf` p. 272（p. 273 未講） |

---

## 1. LCT 的自由度與時頻平面上的扭曲（Twisting）效應

### 1.1 從四個參數到三個自由度

[▶ 00:00](https://youtu.be/1TznJzJTdvU?t=0)

承接第 23 集對**線性完整轉換（Linear Canonical Transform, LCT）**的定義（`TFW8.pdf` p. 264，課堂舊版 p. 235）：

$$
X_{\left(a,b,c,d\right)}\left(u\right) = \begin{cases}
\displaystyle \sqrt{\frac{1}{jb}}\, e^{j\pi \frac{d}{b} u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \frac{1}{b} ut}\, e^{j\pi \frac{a}{b} t^2} x\left(t\right)\, dt, & b \ne 0, \\[12pt]
\displaystyle \sqrt{d}\, e^{j\pi c d u^2} x\left(d u\right), & b = 0,
\end{cases}
$$

其中實數參數 $a, b, c, d$ 必須滿足行列式為 $1$ 的限制條件：

$$
ad - bc = 1
$$

與先前學過的**分數傅立葉轉換（Fractional Fourier Transform, FRFT）**相比：
- **FRFT** 只有 **$1$ 個**可調參數（旋轉角 $\phi$）；
- **LCT** 有 $4$ 個參數 $a, b, c, d$，扣除 $1$ 個限制條件 $ad - bc = 1$ 後，仍有 **$3$ 個自由度（degrees of freedom）**可以調整，因此在訊號分析上比 FRFT 更加一般化。

[▶ 00:30](https://youtu.be/1TznJzJTdvU?t=30) 在時頻平面上，FRFT 的幾何效果是**旋轉（rotation）**，而 LCT 的幾何效果是**扭曲（twisting）**（`TFW8.pdf` p. 267，課堂舊版 p. 238）：

> ⚠️ 逐字稿缺字：[▶ 00:30](https://youtu.be/1TznJzJTdvU?t=30) 原字幕誤記「我們就效能有 230% 以為」，實為老師口述舊版講義頁碼「我們就來看一下 238 頁」（對應現行新版 `TFW8.pdf` p. 267）。

> **LCT 的幾何意義（Twisting）**：我們可以自由地用 LCT 將時頻平面上一個**中心在原點 $\left(0, 0\right)$** 的矩形（或一般平行四邊形）區域，扭曲成另一個**面積相同、且中心仍在 $\left(0, 0\right)$** 的任意平行四邊形區域。

這兩個不變量對應於線性變換的代數性質：
1. **中心仍在原點 $\left(0, 0\right)$**：因為是齊次線性映射，原點 $\left(0, 0\right)$ 永遠映射到 $\left(0, 0\right)$。
2. **面積保持不變**：因為映射矩陣 $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ 的行列式 $\det = ad - bc = 1$。

---

### 1.2 韋格納分布（WDF）的 LCT 扭曲關係式

[▶ 02:37](https://youtu.be/1TznJzJTdvU?t=157)

以 $X_{\left(a,b,c,d\right)}\left(u\right)$ 表示原訊號 $x\left(t\right)$ 經過參數 $\left(a, b, c, d\right)$ 的 LCT 後的輸出，並以 $W_x\left(t, f\right)$ 與 $W_{X_{\left(a,b,c,d\right)}}\left(u, v\right)$ 分別表示輸入與輸出的**韋格納分布（Wigner Distribution Function, WDF）**，則兩者滿足以下兩條等價關係式（`TFW8.pdf` p. 266）：

$$
W_{X_{\left(a,b,c,d\right)}}\left(u, v\right) = W_x\left(du - bv,\; -cu + av\right)
$$

$$
W_{X_{\left(a,b,c,d\right)}}\left(au + bv,\; cu + dv\right) = W_x\left(u, v\right)
$$

**兩式等價性驗證**：令新座標與舊座標滿足線性變換

$$
\begin{bmatrix} u' \\ v' \end{bmatrix} = \begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} u \\ v \end{bmatrix} = \begin{bmatrix} au + bv \\ cu + dv \end{bmatrix}.
$$

因為限制條件 $ad - bc = 1$，其逆矩陣恰好為：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix} = \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}.
$$

故 $\begin{bmatrix} u \\ v \end{bmatrix} = \begin{bmatrix} du' - bv' \\ -cu' + av' \end{bmatrix}$，代回第一式即得第二式。第二式的幾何意義非常直覺：**原時頻分布 $W_x$ 上位置 $\left(u, v\right)$ 的數值，在 LCT 後會原封不動地搬移（mapping）到新位置 $\left(au + bv,\, cu + dv\right)$**。

> 【講義補充】`TFW8.pdf` p. 266 亦指出 **Cohen's class 分布**同樣具有 twisting 性質（本集未另行展開證明）。

---

### 1.3 例題：由矩形扭曲至平行四邊形——反求 ABCD 矩陣

[▶ 01:04](https://youtu.be/1TznJzJTdvU?t=64) 與 [▶ 03:42](https://youtu.be/1TznJzJTdvU?t=222)（對應 `TFW8.pdf` p. 267、`TFW_Write4.pdf` p. 267）

**題目**：已知原訊號的時頻分布 $W_x\left(t, f\right)$ 集中在一個中心在原點的矩形內，四個頂點為：

$$
\left(-1, 2\right),\quad \left(1, 2\right),\quad \left(1, -2\right),\quad \left(-1, -2\right).
$$

若希望透過 LCT 將其扭曲成右圖所示的平行四邊形，四個頂點為：

$$
\left(0, 1\right),\quad \left(4, 3\right),\quad \left(0, -1\right),\quad \left(-4, -3\right),
$$

請問 LCT 的參數矩陣 $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ 應為何？

#### Step 1：先檢驗中心與面積是否相符（存在性確認）

[▶ 01:04](https://youtu.be/1TznJzJTdvU?t=64)
1. **中心位置**：兩圖形頂點皆對稱於原點，中心均在 $\left(0, 0\right)$。
2. **面積比較**：
   - **左圖（矩形）**：寬度 $1 - \left(-1\right) = 2$，高度 $2 - \left(-2\right) = 4$，面積 $= 2 \times 4 = 8$。
   - **右圖（平行四邊形）**：沿縱軸切成左右兩個全等三角形。公共底邊落在縱軸上，由 $\left(0, -1\right)$ 至 $\left(0, 1\right)$，底長 $= 2$；右頂點 $\left(4, 3\right)$ 與左頂點 $\left(-4, -3\right)$ 到縱軸的高均為 $4$。每個三角形面積 $= \dfrac{2 \times 4}{2} = 4$，合起來總面積 $= 4 + 4 = 8$。

兩者中心皆在 $\left(0, 0\right)$ 且面積皆為 $8$，因此確實存在一組 LCT 參數能完成此扭曲！

#### Step 2：利用頂點對應關係列聯立方程式

[▶ 04:44](https://youtu.be/1TznJzJTdvU?t=284)

> ⚠️ 逐字稿缺字：[▶ 04:14](https://youtu.be/1TznJzJTdvU?t=254) 老師於板書書寫公式的無口白空檔，whisper 產生日文幻覺「以上で終わります」；該段板書推導已依 `TFW_Write4.pdf` p. 267 完整還原如下。

套用公式 $W_{X_{\left(a,b,c,d\right)}}\left(au + bv,\, cu + dv\right) = W_x\left(u, v\right)$，挑選左圖兩個線性獨立的頂點（另兩個頂點為其負號，線性映射會自動滿足）：

1. **頂點 $\left(-1, 2\right) \mapsto \left(0, 1\right)$**：即 $W_{X_{\left(a,b,c,d\right)}}\left(0, 1\right) = W_x\left(-1, 2\right)$。將 $\left(u, v\right) = \left(-1, 2\right)$ 代入 $\left(au + bv,\, cu + dv\right) = \left(0, 1\right)$：
   $$
   -a + 2b = 0, \qquad -c + 2d = 1
   $$
2. **頂點 $\left(1, 2\right) \mapsto \left(4, 3\right)$**：即 $W_{X_{\left(a,b,c,d\right)}}\left(4, 3\right) = W_x\left(1, 2\right)$。將 $\left(u, v\right) = \left(1, 2\right)$ 代入 $\left(au + bv,\, cu + dv\right) = \left(4, 3\right)$：
   $$
   a + 2b = 4, \qquad c + 2d = 3
   $$

#### Step 3：求解兩組二元一次聯立方程式

【課堂討論】[▶ 06:52](https://youtu.be/1TznJzJTdvU?t=412) – [▶ 08:24](https://youtu.be/1TznJzJTdvU?t=504) 老師請同學心算這兩組聯立方程式並記學號加分：

1. 解 $\left(a, b\right)$：
   $$
   \begin{cases}
   -a + 2b = 0 \\
   \phantom{-}a + 2b = 4
   \end{cases}
   \xrightarrow{\text{兩式相加}} 4b = 4 \implies b = 1,\quad a = 2b = 2
   $$
   > ⚠️ 逐字稿缺字：[▶ 07:22](https://youtu.be/1TznJzJTdvU?t=442) 原字幕先正確記錄「A 是 2」，隨後將老師複述誤聽為「A 就得 E，好 B 就得 E」；對照 `TFW_Write4.pdf` p. 267 紅字手寫與 [▶ 08:24](https://youtu.be/1TznJzJTdvU?t=504) 老師重唸「2、1、1、1」，確認為 $a = 2, b = 1$。
2. 解 $\left(c, d\right)$：
   $$
   \begin{cases}
   -c + 2d = 1 \\
   \phantom{-}c + 2d = 3
   \end{cases}
   \xrightarrow{\text{兩式相加}} 4d = 4 \implies d = 1,\quad c = 3 - 2d = 1
   $$

#### Step 4：結論與驗算

所求 LCT 參數矩陣為：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}
$$

檢驗面積守恆條件：

$$
ad - bc = 2 \times 1 - 1 \times 1 = 1 \quad \checkmark
$$

（另兩頂點 $\left(1, -2\right) \mapsto \left(0, -1\right)$ 與 $\left(-1, -2\right) \mapsto \left(-4, -3\right)$ 亦自動吻合。）

---

## 2. 時頻平面七大變換總回顧與「完整（Canonical）」的涵義

### 2.1 第八章七種時頻分布運動總覽

[▶ 09:28](https://youtu.be/1TznJzJTdvU?t=568)

老師在這裡完整複習了第八章（`TFW8.pdf` pp. 237–267）學過的所有 **7 種時頻平面變換（operations）**：

| 編號 | 變換名稱 | 訊號域操作 | 時頻平面上的幾何效果 | 是否為 LCT 特例？ |
|---|---|---|---|---|
| (1) | **水平位移（Horizontal shifting）** | 時間軸平移 $x\left(t - t_0\right)$ | 沿時間軸平行移動，不變形 | 否（移動了原點） |
| (2) | **垂直位移（Vertical shifting）** | 乘上一次相位複指數 $e^{j 2\pi f_0 t} x\left(t\right)$ | 沿頻率軸平行移動，不變形 | 否（移動了原點） |
| (3) | **縮放（Dilation / Scaling）** | 時間縮放 $\dfrac{1}{\sqrt{\left|a\right|}} x\!\left(\dfrac{t}{a}\right)$ | 一軸變窄、另一軸等比例變寬（面積不變） | **是** |
| (4) | **錯切（Shearing）** | 乘上二次相位 chirp $e^{j\pi a t^2} y\left(t\right)$，或與 chirp 卷積 | 矩形變平行四邊形（其中兩邊保持垂直或水平，另兩邊變斜） | **是** |
| (5) | **廣義錯切（Generalized shearing）** | 乘上高次多項式相位 $e^{j\phi\left(t\right)} y\left(t\right)$（$\phi$ 為 $n$ 次多項式） | 其中兩條邊界變為多項式曲線（非線性變形） | 否（非線性） |
| (6) | **旋轉（Rotation）** | 分數傅立葉轉換（FRFT，含 FT） | 繞原點順時針旋轉任意角度 $\phi$ | **是** |
| (7) | **扭曲（Twisting）** | 線性完整轉換（LCT） | 矩形扭曲為任意等面積、同中心之平行四邊形 | 本身 |

> ⚠️ 逐字稿缺字：[▶ 10:29](https://youtu.be/1TznJzJTdvU?t=629) 講述第 (5) 種廣義錯切時，原字幕後半句誤聽為「就可以變成是平行識別型的形態」，對照前半句「變成是這兩個邊都是一個多項式形態」及 `TFW8.pdf` p. 242，應為「多項式曲線形態」。

### 2.2 為何稱為 Linear「Canonical」Transform？

[▶ 11:00](https://youtu.be/1TznJzJTdvU?t=660) – [▶ 13:04](https://youtu.be/1TznJzJTdvU?t=784)

觀察幾何圖形就能發現強烈的包含關係：
- **錯切（4）**把矩形變成兩邊仍垂直（或水平）於座標軸的平行四邊形 $\implies$ 是扭曲（7）的特例；
- **縮放（3）**把矩形變成面積不變的新矩形（特殊的平行四邊形）$\implies$ 是扭曲（7）的特例；
- **旋轉（6，FRFT 與 FT）**把矩形轉成兩對邊仍互相垂直的平行四邊形 $\implies$ 也是扭曲（7）的特例！

因此，**(3) Scaling、(4) Shearing（chirp 乘法與 chirp 卷積）、(6) Rotation（FRFT 與 FT）全部都是 (7) LCT 的特例！**

英文 **Canonical** 翻成中文即「**完整**」（或正則），之所以稱為「線性完整轉換（Linear Canonical Transform）」，正是因為它將傅立葉轉換、分數傅立葉轉換、縮放、乘以 chirp、與 chirp 卷積等訊號處理中常見的線性運算全部統一涵蓋在同一個數學框架之下。

---

## 3. LCT 的特例家族：從 FRFT、Fresnel 轉換到縮放與 Chirp 運算

[▶ 13:04](https://youtu.be/1TznJzJTdvU?t=784) – [▶ 17:35](https://youtu.be/1TznJzJTdvU?t=1055)（對應 `TFW8.pdf` pp. 264, 268，課堂舊版 pp. 235, 239；`TFW_Write4.pdf` p. 268）

以下直接從 LCT 的兩條定義式出發，逐一驗證 `TFW8.pdf` p. 268 樹狀總表中的所有特例。

### 3.1 分數傅立葉轉換（FRFT）、FT、IFT 與恆等運算

[▶ 14:55](https://youtu.be/1TznJzJTdvU?t=895)

當 LCT 參數矩陣取為旋轉矩陣：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix}
$$

（滿足 $ad - bc = \cos^2\phi + \sin^2\phi = 1$），代入 LCT 定義即退化為**分數傅立葉轉換（FRFT）**（除開常數相位因子外與第 22 集定義一致）。再進一步代入特殊角度 $\phi$：

1. **$\phi = \dfrac{\pi}{2}$（$90^\circ$）$\implies$ 傅立葉轉換（FT）**：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
   $$
   代入 $b = 1 \ne 0$ 公式得 $X_{\left(0,1,-1,0\right)}\left(u\right) = \sqrt{\dfrac{1}{j}} \int_{-\infty}^{\infty} e^{-j 2\pi u t} x\left(t\right)\, dt$（除常數 $\sqrt{1/j}$ 外即標準 FT；`TFW_Write4.pdf` p. 268 紅字標註）。
2. **$\phi = 0$ $\implies$ 恆等運算（Identity operation）**：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
   $$
   代入 $b = 0$ 公式得 $X_{\left(1,0,0,1\right)}\left(u\right) = \sqrt{1}\, e^{0}\, x\left(1\cdot u\right) = x\left(u\right)$，什麼都沒做。
3. **$\phi = -\dfrac{\pi}{2}$（或 $\dfrac{3\pi}{2}$，$270^\circ$）$\implies$ 反傅立葉轉換（Inverse FT, IFT）**：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
   $$
   代入 $b = -1$ 公式得 $e^{-j 2\pi \left(-1\right) u t} = e^{+j 2\pi u t}$，即標準反傅立葉轉換（差一常數相位因子）。

---

### 3.2 與 Chirp 卷積（Fresnel Transform）的配方法推導

[▶ 13:35](https://youtu.be/1TznJzJTdvU?t=815) – [▶ 14:55](https://youtu.be/1TznJzJTdvU?t=895) 與 [▶ 16:04](https://youtu.be/1TznJzJTdvU?t=964)

令 $a = 1,\; d = 1$（且 $b \ne 0$），則由 $ad - bc = 1$ 必得 $c = 0$，參數矩陣為：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}
$$

將 $a = d = 1$ 代入 $b \ne 0$ 的 LCT 定義式，把 $u^2$ 項移入積分內並將指數配成完全平方：

$$
\begin{aligned}
X_{\left(1, b, 0, 1\right)}\left(u\right)
&= \sqrt{\frac{1}{jb}}\, e^{j\pi \frac{1}{b} u^2} \int_{-\infty}^{\infty} e^{-j 2\pi \frac{1}{b} u t}\, e^{j\pi \frac{1}{b} t^2} x\left(t\right)\, dt \\
&= \sqrt{\frac{1}{jb}} \int_{-\infty}^{\infty} e^{j\frac{\pi}{b}\left(u^2 - 2ut + t^2\right)} x\left(t\right)\, dt \\
&= \sqrt{\frac{1}{jb}} \int_{-\infty}^{\infty} e^{j\frac{\pi}{b}\left(u - t\right)^2} x\left(t\right)\, dt \\
&= \left(\sqrt{\frac{1}{jb}}\, e^{j\frac{\pi}{b} u^2}\right) * x\left(u\right)
\end{aligned}
$$

這正是輸入訊號 $x$ 與一個 chirp 函數做**卷積（convolution with a chirp）**！在訊號處理與光學領域，此特例有個專有名稱——**菲涅耳轉換（Fresnel transform）**，在光學中常記 $b = \lambda z$，即 $\begin{bmatrix} 1 & \lambda z \\ 0 & 1 \end{bmatrix}$。

---

### 3.3 乘以 Chirp（Chirp Multiplication）與縮放（Scaling）

[▶ 16:04](https://youtu.be/1TznJzJTdvU?t=964) – [▶ 17:35](https://youtu.be/1TznJzJTdvU?t=1055)

當 $b = 0$ 時，改套用 LCT 的第二條定義式 $X_{\left(a,0,c,d\right)}\left(u\right) = \sqrt{d}\, e^{j\pi c d u^2} x\left(d u\right)$（此時限制條件退化為 $ad = 1$）：

1. **乘以 Chirp（Chirp multiplication）**：
   取 $a = d = 1,\; b = 0,\; c = \tau$，即：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ \tau & 1 \end{bmatrix}
   \implies X_{\left(1,0,\tau,1\right)}\left(u\right) = e^{j\pi \tau u^2} x\left(u\right)
   $$
   因 $d = 1$ 沒有做縮放，純粹是將輸入訊號乘上一個二次相位 chirp 函數。

2. **縮放運算（Scaling）**：
   取 $b = c = 0,\; d = \sigma,\; a = \dfrac{1}{\sigma}$，即：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1/\sigma & 0 \\ 0 & \sigma \end{bmatrix}
   \implies X_{\left(1/\sigma, 0, 0, \sigma\right)}\left(u\right) = \sqrt{\sigma}\, x\left(\sigma u\right)
   $$
   因 $c = 0$ 使 chirp 相位項完全消失，純粹對輸入訊號做縮放（外加能量守恆係數 $\sqrt{\sigma}$）。

---

## 4. 附錄十一：LCT 與光學系統的對應關係

[▶ 17:35](https://youtu.be/1TznJzJTdvU?t=1055)

很多人可能是修了這門課才第一次聽過 chirp 函數，但其實 **chirp 卷積、chirp 乘法與 LCT 在電磁學與光學系統中扮演極其核心的物理角色**（`TFW8.pdf` 附錄十一 pp. 269–272）。

### 4.1 自由空間傳播：Fresnel Transform 與距離／波長的散射物理意義

[▶ 17:35](https://youtu.be/1TznJzJTdvU?t=1055) – [▶ 24:56](https://youtu.be/1TznJzJTdvU?t=1496)（`TFW8.pdf` p. 269，`TFW_Write4.pdf` p. 269）

當電磁波（包含光波）在無障礙物的空氣（**自由空間，free space**）中傳播距離 $z$ 時，發射端的二維場分布 $U_i\left(x_i, y_i\right)$ 與接收端的場分布 $U_o\left(x, y\right)$ 之間，由物理光學的 **Fresnel transform（菲涅耳繞射積分）**描述：

$$
U_o\left(x, y\right) = -\frac{i}{\lambda}\frac{e^{ikz}}{z} \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} e^{j\frac{k}{2z}\left[\left(x - x_i\right)^2 + \left(y - y_i\right)^2\right]} U_i\left(x_i, y_i\right)\, dx_i\, dy_i
$$

其中：
- $z$：傳播距離（distance of propagation）；
- $\lambda$：電磁波波長（wavelength）；
- $k = \dfrac{2\pi}{\lambda}$：波數（wave number）。

（註：講義公式中沿襲光學文獻將前置因子寫成 $i$、指數寫成 $j$，兩者皆代表虛數單位 $\sqrt{-1}$，且 $-\dfrac{i}{\lambda z} = \dfrac{1}{j\lambda z} = \sqrt{\dfrac{1}{j\lambda z}}\sqrt{\dfrac{1}{j\lambda z}}$。）

#### 拆解為兩個 1-D LCT 並求參數矩陣

將雙重積分的 $x$ 與 $y$ 變數分離，即可寫成**沿 $x$ 軸與沿 $y$ 軸各做一次 1-D LCT**：

$$
U_o\left(x, y\right) = e^{ikz} \sqrt{\frac{1}{j\lambda z}} \int_{-\infty}^{\infty} e^{j\frac{k}{2z}\left(y - y_i\right)^2} \left[\sqrt{\frac{1}{j\lambda z}} \int_{-\infty}^{\infty} e^{j\frac{k}{2z}\left(x - x_i\right)^2} U_i\left(x_i, y_i\right)\, dx_i\right] dy_i
$$

對照第 3.2 節的 1-D chirp 卷積公式，將波數 $k = \dfrac{2\pi}{\lambda}$ 代入指數係數（`TFW_Write4.pdf` p. 269 紅字推導）：

$$
\frac{k}{2z} = \frac{2\pi / \lambda}{2z} = \frac{\pi}{\lambda z}
$$

展開平方項得：

$$
e^{j\frac{k}{2z}\left(x - x_i\right)^2} = e^{j\frac{\pi}{\lambda z} x^2}\, e^{-j\frac{2\pi}{\lambda z} x x_i}\, e^{j\frac{\pi}{\lambda z} x_i^2}
$$

直接與 LCT 定義（`TFW8.pdf` p. 264）的係數 $\dfrac{d}{b}$、$\dfrac{1}{b}$、$\dfrac{a}{b}$ 比對：

$$
\frac{a}{b} = \frac{1}{\lambda z},\qquad \frac{1}{b} = \frac{1}{\lambda z},\qquad \frac{d}{b} = \frac{1}{\lambda z}
\implies b = \lambda z,\quad a = d = 1
$$

再由 $ad - bc = 1$ 得 $1 - \left(\lambda z\right) c = 1 \implies c = 0$。忽略與空間座標無關的常數相位因子 $e^{ikz}$，**自由空間傳播距離 $z$（Fresnel transform）相當於參數矩陣為**

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1 & \lambda z \\ 0 & 1 \end{bmatrix}
$$

**的 LCT**（即與 chirp 函數 $e^{j\frac{\pi}{\lambda z}x^2}$ 做卷積）。

#### 用 LCT 矩陣解釋兩大日常物理現象

[▶ 20:09](https://youtu.be/1TznJzJTdvU?t=1209) – [▶ 24:56](https://youtu.be/1TznJzJTdvU?t=1496)

將 $\begin{bmatrix} 1 & \lambda z \\ 0 & 1 \end{bmatrix}$ 與恆等運算（identity operation）$\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$ 比較，可以直觀解釋兩個熟知的物理現象：

1. **為何看越遠的物體越模糊？**【口頭】
   - 當傳播距離 $z \to 0$ 時，$\lambda z \to 0$，矩陣趨近於單位矩陣 $\begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}$，意即接收端 $U_o$ 與發射端 $U_i$ 一模一樣，這在物理上完全合理。
   - 當距離 $z$ 越大，非對角項 $\lambda z$ 越大，系統離恆等運算越來越遠（相當於經過更明顯的 chirp 卷積／繞射散開），因此遠方物體發出的電磁波傳到眼睛時會變得模糊。

2. **波長越長越容易散射，波長越短越不容易散射**：
   【課堂討論】[▶ 22:46](https://youtu.be/1TznJzJTdvU?t=1366) 老師提問：「電磁波是波長比較長還是比較短的容易散射？」同學回答：「長的容易散射。」
   - **醫學影像例子**【口頭】：拍醫學影像時使用 **X 光（X-ray）**，正是因為 X 光波長極短（頻率極高），行進路徑趨近直線、不易散射，才能得到清晰的透視成像。
   - **LCT 數學解釋**：在矩陣 $\begin{bmatrix} 1 & \lambda z \\ 0 & 1 \end{bmatrix}$ 中，決定偏離單位矩陣程度的是**乘積 $\lambda z$**。當傳播距離 $z$ 固定時：
     - 波長 $\lambda$ 越大 $\implies$ $\lambda z$ 越大 $\implies$ 散射越嚴重；
     - 波長 $\lambda$ 越小 $\implies$ $\lambda z$ 越趨近於 $0$ $\implies$ 越接近恆等運算，輸出與輸入越一致、成像越清晰。

---

### 4.2 球面透鏡（Spherical Lens）：乘以 Chirp 與純相位效應

[▶ 24:56](https://youtu.be/1TznJzJTdvU?t=1496) – [▶ 28:29](https://youtu.be/1TznJzJTdvU?t=1709)（`TFW8.pdf` p. 270，`TFW_Write4.pdf` p. 270）

光波在傳播途中常會遇見折射介質，例如凸透鏡、凹透鏡、眼鏡與人眼水晶體。考慮一個折射率（refractive index）為 $n$、厚度為 $\Delta$、**焦距（focal length）**為 $f$ 的**球面透鏡（spherical lens）**，光波緊貼透鏡前側 $U_i\left(x, y\right)$ 與穿過透鏡後側 $U_o\left(x, y\right)$ 的關係為：

$$
U_o\left(x, y\right) = e^{i k n \Delta}\, e^{-j\frac{k}{2f}\left(x^2 + y^2\right)} U_i\left(x, y\right)
$$

忽略常數相位因子 $e^{i k n \Delta}$，這正是對 $x$ 軸與 $y$ 軸各自**乘上一個 chirp 函數（chirp multiplication）**！

代入波數 $k = \dfrac{2\pi}{\lambda}$（`TFW_Write4.pdf` p. 270 紅字推導）：

$$
-\frac{k}{2f} = -\frac{2\pi / \lambda}{2f} = -\frac{\pi}{\lambda f}
$$

對照第 3.3 節（`TFW8.pdf` p. 268）的 chirp 乘法公式 $X_{\left(1,0,c,1\right)}\left(u\right) = e^{j\pi c u^2} x\left(u\right)$，直接讀出 $c = -\dfrac{1}{\lambda f}$。因此，**光波穿過焦距為 $f$ 的透鏡相當於參數矩陣為**

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -\dfrac{1}{\lambda f} & 1 \end{bmatrix}
$$

**的 LCT**。

> 【口頭】[▶ 27:59](https://youtu.be/1TznJzJTdvU?t=1679) **為何眼睛直接貼在透鏡上幾乎看不出放大或縮小效果？**
> 因為透鏡本身的運算只是乘上一個單位振幅的複指數 $e^{-j\frac{\pi}{\lambda f}\left(x^2+y^2\right)}$——它**完全不改變光波的振幅（intensity），只改變相位（phase）**！必須離開透鏡一段自由空間距離，讓後續的自由空間傳播把相位調製轉換成振幅變化，人眼才會看到明顯的放大、縮小或成像效果。

---

### 4.3 典型光學系統（自由空間＋透鏡＋自由空間）的矩陣串接

[▶ 28:29](https://youtu.be/1TznJzJTdvU?t=1709) – [▶ 30:33](https://youtu.be/1TznJzJTdvU?t=1833)（`TFW8.pdf` pp. 265, 271）

一個典型的光學系統是由**自由空間**與**透鏡**依序串接而成：

$$
\text{Input} \xrightarrow{\text{free space（長度 } z_1\text{）}} \text{球面透鏡（焦距 } f\text{）} \xrightarrow{\text{free space（長度 } z_2\text{）}} \text{Output}
$$

利用 LCT 的**可加性（additivity property，`TFW8.pdf` p. 265）**——連續套用多個 LCT 相當於將它們的 $2 \times 2$ 參數矩陣依作用順序**由右至左相乘**：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}
= \underbrace{\begin{bmatrix} 1 & \lambda z_2 \\ 0 & 1 \end{bmatrix}}_{\text{第二段自由空間 } z_2}
  \underbrace{\begin{bmatrix} 1 & 0 \\ -\dfrac{1}{\lambda f} & 1 \end{bmatrix}}_{\text{焦距 } f \text{ 的透鏡}}
  \underbrace{\begin{bmatrix} 1 & \lambda z_1 \\ 0 & 1 \end{bmatrix}}_{\text{第一段自由空間 } z_1}
$$

#### 一步步展開矩陣乘法

1. 先乘右側兩矩陣（自由空間 $z_1$ 後接透鏡）：
   $$
   \begin{bmatrix} 1 & 0 \\ -\dfrac{1}{\lambda f} & 1 \end{bmatrix}
   \begin{bmatrix} 1 & \lambda z_1 \\ 0 & 1 \end{bmatrix}
   = \begin{bmatrix} 1 & \lambda z_1 \\ -\dfrac{1}{\lambda f} & 1 - \dfrac{z_1}{f} \end{bmatrix}
   $$
2. 再左乘第二段自由空間 $z_2$：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix}
   = \begin{bmatrix} 1 & \lambda z_2 \\ 0 & 1 \end{bmatrix}
     \begin{bmatrix} 1 & \lambda z_1 \\ -\dfrac{1}{\lambda f} & 1 - \dfrac{z_1}{f} \end{bmatrix}
   = \begin{bmatrix}
     1 - \dfrac{z_2}{f} & \lambda\left(z_1 + z_2\right) - \dfrac{\lambda z_1 z_2}{f} \\[10pt]
     -\dfrac{1}{\lambda f} & 1 - \dfrac{z_1}{f}
     \end{bmatrix}
   $$

（可快速驗證行列式：$ad - bc = \left(1-\dfrac{z_2}{f}\right)\left(1-\dfrac{z_1}{f}\right) + \dfrac{1}{\lambda f}\left[\lambda\left(z_1+z_2\right) - \dfrac{\lambda z_1 z_2}{f}\right] = 1$。）

因此，任何由透鏡與自由空間組合而成的光學系統，其 Input 與 Output 之間的場分布關係都是一個單一的 LCT！只要把矩陣乘完得到 $a, b, c, d$，代入 LCT 公式就能直接算出輸出光場。

---

## 5. 以 LCT 統一解釋經典光學現象與光腦構想

[▶ 30:33](https://youtu.be/1TznJzJTdvU?t=1833) – [▶ 44:12](https://youtu.be/1TznJzJTdvU?t=2652)（對應 `TFW8.pdf` p. 272、`TFW_Write4.pdf` p. 272）

> 註：投影片 `TFW8.pdf` p. 272 排版順序為 $z_1 = z_2 = 2f$ → $z_1 = z_2 = f$ → $z_1 = z_2$；本集課堂依物理直覺先講 $z_1 = z_2 = f$，再講 $z_1 = z_2 = 2f$，最後講 $z_1 = z_2$，以下照課堂順序整理。

### 5.1 焦距配置（1f–1f 系統）：光學傅立葉轉換、繞射與光腦

[▶ 30:33](https://youtu.be/1TznJzJTdvU?t=1833) – [▶ 39:15](https://youtu.be/1TznJzJTdvU?t=2355)

設輸入與輸出面距離透鏡都剛好等於焦距，即 **$z_1 = z_2 = f$**：

1. **代入總矩陣**：
   - $a = 1 - \dfrac{f}{f} = 0$
   - $b = \lambda\left(f + f\right) - \dfrac{\lambda f^2}{f} = \lambda f$
   - $c = -\dfrac{1}{\lambda f}$
   - $d = 1 - \dfrac{f}{f} = 0$

   （老師先指出光是在 $z_1 = f$ 時，右下角的 $d$ 項就歸零了；當 $z_1 = z_2 = f$ 時，主對角線 $a$ 與 $d$ 同時歸零！）

2. **矩陣分解為「FT ＋ 縮放」**（`TFW_Write4.pdf` p. 272 紅字分解）：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix}
   = \begin{bmatrix} 0 & \lambda f \\ -\dfrac{1}{\lambda f} & 0 \end{bmatrix}
   = \underbrace{\begin{bmatrix} \lambda f & 0 \\ 0 & \dfrac{1}{\lambda f} \end{bmatrix}}_{\text{Scaling（}\sigma = \frac{1}{\lambda f}\text{）}}
     \underbrace{\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}}_{\text{Fourier Transform}}
   $$
   因此，**$z_1 = z_2 = f$ 的光學系統正好對輸入光場執行「傅立葉轉換加上座標縮放」**！

3. **瞬間解釋國高中物理的三大光學現象**（[▶ 34:12](https://youtu.be/1TznJzJTdvU?t=2052)）：
   - **焦點處的點光源 $\to$ 平行光**：點光源在數學上是脈衝函數 $\delta\left(x\right)$，其傅立葉轉換是常數 $\implies$ 對應空間均勻分布的平行光！
   - **平行光入射 $\to$ 聚焦於焦點**：平行光在數學上是常數，其傅立葉轉換是 $\delta$ 函數 $\implies$ 能量集中在焦點一點！
   - **矩形狹縫 $\to$ 亮暗相間繞射條紋**：矩形函數（rectangular function）經過傅立葉轉換變成 $\mathrm{sinc}$ 函數 $\implies$ 出現中心最亮、兩側亮暗交替的光學繞射條紋！

#### 【口頭】延伸討論：用光學系統做計算——「光腦（Optical Computer）」與量子電腦

[▶ 35:43](https://youtu.be/1TznJzJTdvU?t=2143) – [▶ 38:55](https://youtu.be/1TznJzJTdvU?t=2335)

這個結果說明：**做傅立葉轉換未必需要數位電腦與複雜演算法**——只要把輸入光場放在距離透鏡 $f$ 處，在另一側 $f$ 處自然就得出傅立葉轉換的結果！

- **速度優勢**：現代主流電腦基於電子學積體電路，但電子畢竟是有質量的粒子，移動速度再快也無法超越光速（$c \approx 3 \times 10^8\text{ m/s}$，每秒 $30$ 萬公里）。用光學透鏡做 FT 所需的運算時間僅為光走過 $2f$ 的時間 $\dfrac{2f}{3 \times 10^8}\text{ s}$，幾乎是瞬間完成。
- **取代傳統電腦的兩大方向**：約二十多年前學界就思考跳脫傳統電子積體電路，主要有兩條路線：
  1. **量子電腦（quantum computer）**：利用量子電路進行高速平行計算；
  2. **光腦（optical computer）**：利用光學元件直接以光速執行數學轉換。
- **光腦目前的工程瓶頸**：理論完全可行，世界上也已有團隊組裝出原型，但最大障礙是**體積（size）過大**——現代電子電晶體已微縮至奈米（nanometer）尺度，一台電腦放桌上即可；光腦要達成同等運算功能，受限於光學元件與光路空間，可能需要佔滿整間教室。如何將光學計算系統微縮化，仍是極具研究價值的課題。

---

### 5.2 兩倍焦距配置（2f–2f 系統）：一般成像條件與倒立成像

[▶ 39:15](https://youtu.be/1TznJzJTdvU?t=2355) – [▶ 43:25](https://youtu.be/1TznJzJTdvU?t=2605)

設輸入與輸出面距離透鏡皆為兩倍焦距，即 **$z_1 = z_2 = 2f$**：

1. **代入總矩陣**：
   - $a = 1 - \dfrac{2f}{f} = -1$
   - $b = \lambda\left(2f + 2f\right) - \dfrac{\lambda \left(2f\right)\left(2f\right)}{f} = 4\lambda f - 4\lambda f = 0$
   - $c = -\dfrac{1}{\lambda f}$
   - $d = 1 - \dfrac{2f}{f} = -1$

   因此參數矩陣為：
   $$
   \begin{bmatrix} a & b \\ c & d \end{bmatrix} = \begin{bmatrix} -1 & 0 \\ -\dfrac{1}{\lambda f} & -1 \end{bmatrix}
   $$

2. **為何 $b = 0$ 就是「成像條件」？**（[▶ 40:23](https://youtu.be/1TznJzJTdvU?t=2423)）
   一般而言，只要系統滿足 $b = 0$（注意 $\lambda\left(z_1 + z_2\right) - \dfrac{\lambda z_1 z_2}{f} = 0 \iff \dfrac{1}{z_1} + \dfrac{1}{z_2} = \dfrac{1}{f}$，正是高中物理的薄透鏡成像公式！），套用 LCT 在 $b = 0$ 的公式：
   $$
   X_{\left(a,0,c,d\right)}\left(u\right) = \sqrt{d}\, e^{j\pi c d u^2} x\left(d u\right)
   $$
   在光學觀測中，人眼或感光元件只能偵測光波的**強度／振幅（intensity / amplitude）**，無法偵測相位（phase）。兩邊取絕對值後，chirp 相位項 $e^{j\pi c d u^2}$ 消失：
   $$
   \left|X_{\left(a,0,c,d\right)}\left(u\right)\right| = \sqrt{\left|d\right|}\, \left|x\left(d u\right)\right|
   $$
   輸出影像的強度分布與輸入物體完全相同，只差一個由 $d$ 決定的放大／縮小比例（例如輸入是一根蠟燭或一輛車，輸出就成清晰的蠟燭或車的影像）。

3. **特化到 $z_1 = z_2 = 2f$：等大倒立實像**（[▶ 42:03](https://youtu.be/1TznJzJTdvU?t=2523)，`TFW_Write4.pdf` p. 272 紅字推導）：
   > ⚠️ 逐字稿缺字：[▶ 42:03](https://youtu.be/1TznJzJTdvU?t=2523) whisper 在推導 $d = 1 - \frac{2f}{f} = -1$ 處出現重複字亂碼（「織織織…」），以下依 `TFW_Write4.pdf` p. 272 紅字板書完整還原。

   將 $d = -1,\; c = -\dfrac{1}{\lambda f}$ 代入 $b = 0$ 的 LCT 公式（注意 $cd = \left(-\dfrac{1}{\lambda f}\right)\left(-1\right) = +\dfrac{1}{\lambda f}$）：
   $$
   X\left(u\right) = \sqrt{-1}\, e^{j\frac{\pi}{\lambda f} u^2} x\left(-u\right)
   \quad\Longrightarrow\quad
   \left|X\left(u\right)\right| = \left|x\left(-u\right)\right|
   $$
   輸出振幅等於輸入經過座標反轉（$u \mapsto -u$，類比訊號的 time reversal），因此形成高中物理熟知的**等大倒立成像**！

4. **直覺詮釋：做兩次傅立葉轉換**（[▶ 43:06](https://youtu.be/1TznJzJTdvU?t=2586)）：
   - 物距與像距為 $f$ 時 $\implies$ 做 **$1$ 次**傅立葉轉換；
   - 距離拉長到 $2f$ 時 $\implies$ 直覺上相當於做了 **$2$ 次**傅立葉轉換；
   - 由傅立葉轉換性質 $\mathrm{FT}\!\left\{\mathrm{FT}\!\left\{x\left(t\right)\right\}\right\} = x\left(-t\right)$（對時間／空間反轉），自然對應倒立成像！

---

### 5.3 等距配置（對稱透鏡系統）：光學分數傅立葉轉換與下章預告

[▶ 43:25](https://youtu.be/1TznJzJTdvU?t=2605) – [▶ 44:12](https://youtu.be/1TznJzJTdvU?t=2652)

如果輸入與輸出到透鏡的距離相等，即 **$z_1 = z_2$**（特別是落在 $f$ 與 $2f$ 之間），則相當於執行介於 $1$ 次與 $2$ 次之間的「非整數次傅立葉轉換」——也就是 **分數傅立葉轉換（FRFT）加上縮放（Scaling）**！

從矩陣代數亦可直接看出原因：令 $z_1 = z_2 = z$（$0 < z < 2f$），並定義角度 $\phi \in \left(0, \pi\right)$ 使 $\cos\phi = 1 - \dfrac{z}{f}$，則 $a = d = \cos\phi$、$c = -\dfrac{1}{\lambda f}$、$b = \lambda f\left(1 - \cos^2\phi\right) = \lambda f \sin^2\phi$。令縮放因子 $s = \lambda f \sin\phi$，總矩陣即可分解為：

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}
= \begin{bmatrix} \cos\phi & s\sin\phi \\ -\dfrac{\sin\phi}{s} & \cos\phi \end{bmatrix}
= \begin{bmatrix} \sqrt{s} & 0 \\ 0 & 1/\sqrt{s} \end{bmatrix}
  \begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix}
  \begin{bmatrix} 1/\sqrt{s} & 0 \\ 0 & \sqrt{s} \end{bmatrix}
$$

（當 $z = f$ 時 $\phi = \dfrac{\pi}{2}$，退化回 FT ＋ 縮放；當 $z \to 2f$ 時 $\phi \to \pi$，退化回倒立成像。）

> 【講義補充】`TFW8.pdf` p. 273 另總結用 LCT 分析光學系統的優點（只需 $2\times 2$ 矩陣乘法，避免複雜物理理論與積分）與適用限制（僅在**近軸區 paraxial region** 才準確），並附 Ozaktas & Mendlovic (1995) 與 Bernardo (1996) 兩篇參考文獻；本集課堂講至 p. 272 即結束第八章，p. 273 未講。

（[▶ 43:55](https://youtu.be/1TznJzJTdvU?t=2635) 第八章結束，老師預告下一個單元將進入第九章「時頻分析的應用」，本集結束。）

---

## 6. 一頁速查表

### LCT 定義與時頻扭曲核心公式（`TFW8.pdf` pp. 264–267）

| 概念 | 公式（限制條件 $ad - bc = 1$） | 關鍵一步／物理與幾何意義 |
|---|---|---|
| LCT 定義（$b \ne 0$） | $X_{\left(a,b,c,d\right)}\left(u\right) = \sqrt{\dfrac{1}{jb}}\, e^{j\pi \frac{d}{b} u^2} \displaystyle\int_{-\infty}^{\infty} e^{-j 2\pi \frac{1}{b} ut} e^{j\pi \frac{a}{b} t^2} x\left(t\right) dt$ | 4 參數扣 1 限制 $=$ **3 個自由度**；結構為「乘 chirp → 縮放 FT → 乘 chirp」 |
| LCT 定義（$b = 0$） | $X_{\left(a,0,c,d\right)}\left(u\right) = \sqrt{d}\, e^{j\pi c d u^2} x\left(d u\right)$ | 無積分，純縮放加 chirp 相位（取強度時為純縮放成像） |
| 可加性（Additivity） | $\mathcal{O}_F^{\left(a_2,b_2,c_2,d_2\right)}\!\left\{\mathcal{O}_F^{\left(a_1,b_1,c_1,d_1\right)}\!\left[x\right]\right\} = \mathcal{O}_F^{\left(a_3,b_3,c_3,d_3\right)}\!\left[x\right]$ | 串接順序為矩陣**由右至左相乘** $\mathbf{M}_3 = \mathbf{M}_2 \mathbf{M}_1$ |
| WDF 扭曲公式 | $W_{X_{\left(a,b,c,d\right)}}\left(au + bv,\, cu + dv\right) = W_x\left(u, v\right)$ | 原點固定、面積守恆（$\det = 1$）；點 $\left(u, v\right) \mapsto \left(au+bv, cu+dv\right)$，可將矩形扭曲成任意等面積平行四邊形 |

### LCT 特例總表（`TFW8.pdf` p. 268）

| 特例運算 | 參數矩陣 $\begin{bmatrix} a & b \\ c & d \end{bmatrix}$ | 輸出結果／推導關鍵一步 |
|---|---|---|
| 分數傅立葉轉換（FRFT） | $\begin{bmatrix} \cos\phi & \sin\phi \\ -\sin\phi & \cos\phi \end{bmatrix}$ | 時頻平面順時針旋轉 $\phi$（$\phi = \frac{\pi}{2}$：FT；$\phi = 0$：Identity；$\phi = -\frac{\pi}{2}$：IFT） |
| Fresnel 轉換（與 chirp 卷積） | $\begin{bmatrix} 1 & b \\ 0 & 1 \end{bmatrix}$（光學 $b = \lambda z$） | $a = d = 1$ 代入後指數配完全平方 $u^2 - 2ut + t^2 = \left(u-t\right)^2$，化為 $\sqrt{\frac{1}{jb}} e^{j\frac{\pi}{b}u^2} * x\left(u\right)$ |
| 乘以 chirp（Chirp multiplication） | $\begin{bmatrix} 1 & 0 \\ \tau & 1 \end{bmatrix}$ | 代入 $b = 0$ 式得 $e^{j\pi \tau u^2} x\left(u\right)$（不改振幅，只改相位） |
| 縮放（Scaling） | $\begin{bmatrix} 1/\sigma & 0 \\ 0 & \sigma \end{bmatrix}$ | 代入 $b = 0, c = 0$ 式得 $\sqrt{\sigma}\, x\left(\sigma u\right)$ |

### LCT 與光學系統對照表（`TFW8.pdf` pp. 269–272）

| 光學元件／系統 | ABCD 矩陣 | 關鍵物理現象與結論 |
|---|---|---|
| 自由空間傳播（距離 $z$） | $\begin{bmatrix} 1 & \lambda z \\ 0 & 1 \end{bmatrix}$ | Fresnel 繞射（chirp 卷積，$k/2z = \pi/\lambda z$）；距離 $z$ 越遠、波長 $\lambda$ 越長 $\implies \lambda z$ 越大、散射越明顯 |
| 球面透鏡（焦距 $f$） | $\begin{bmatrix} 1 & 0 \\ -\dfrac{1}{\lambda f} & 1 \end{bmatrix}$ | 乘以 chirp（$-k/2f = -\pi/\lambda f$）；純改相位不改振幅，眼睛緊貼透鏡看不出縮放 |
| 自由空間 $z_1$ ＋ 透鏡 $f$ ＋ 自由空間 $z_2$ | $\begin{bmatrix} 1 - \dfrac{z_2}{f} & \lambda\left(z_1 + z_2\right) - \dfrac{\lambda z_1 z_2}{f} \\ -\dfrac{1}{\lambda f} & 1 - \dfrac{z_1}{f} \end{bmatrix}$ | 三矩陣由右至左相乘；統一描述所有單透鏡系統 |
| 焦距配置（$z_1 = z_2 = f$） | $\begin{bmatrix} 0 & \lambda f \\ -\dfrac{1}{\lambda f} & 0 \end{bmatrix}$ | **FT ＋ Scaling**；點光源 $\leftrightarrow$ 平行光、狹縫 $\to$ $\mathrm{sinc}$ 條紋、光腦光速算 FT |
| 兩倍焦距（$z_1 = z_2 = 2f$） | $\begin{bmatrix} -1 & 0 \\ -\dfrac{1}{\lambda f} & -1 \end{bmatrix}$ | $b = 0 \implies$ 成像條件；$d = -1 \implies \left|X\left(u\right)\right| = \left|x\left(-u\right)\right|$ **等大倒立實像**（猶如兩次 FT） |
| 對稱配置（$z_1 = z_2$） | $a = d = 1 - \dfrac{z_1}{f}$ | **FRFT ＋ Scaling**（非整數次光學傅立葉轉換） |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| LCT 扭曲（twisting）與 FRFT 旋轉對時頻平面區域的變形能力 | Ch. IX（`TFW9.pdf`，第 25 集起）利用 FRFT／LCT 將時頻平面上斜向或交疊的訊號與雜訊轉正分離，設計時變／分數域濾波器 |
| 時頻平面上「面積不變」的線性變換與 chirp 運算 | Ch. X（`TFW10.pdf`）chirp 訊號分離、取樣率最佳化與調變／多工等時頻分析進階應用 |

---

## 附：本集一句話總結

> **線性完整轉換（LCT）以滿足 $ad - bc = 1$ 的 $2\times 2$ 矩陣把旋轉、縮放、乘以 chirp 與 Fresnel 卷積統合成時頻平面上的「等面積扭曲」，不僅成為第八章所有線性時頻變換的大一統框架，更讓自由空間繞射、光學傅立葉轉換與透鏡倒立成像都能化約為簡單的 $2\times 2$ 矩陣乘法。**

---

*筆記依據丁建均教授「時頻分析與小波轉換」11/8-2 錄影逐字稿（whisper large-v3-turbo，44:12）與講義 `TFW8.pdf`、`TFW_Write4.pdf` 整理。*
