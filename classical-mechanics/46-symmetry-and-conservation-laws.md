---
course: 理論力學（一）（中興大學物理系，林立）
episode: 46
lecture: 15-3（對稱性與守恆律）
date: —
video: https://youtu.be/nCACgwZaFg0
notes: 課本 `Thornton & Marion` Ch. 7 §7.9 (pp. 260–264)
---

# 第 46 集 · 15-3：對稱性與守恆律 [▶ 影片](https://youtu.be/nCACgwZaFg0)

← 上一集：[45](45-poisson-brackets.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[47](47-two-body-central-force-problem.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 46 集（上學期最後一集）
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（38:50，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§7.9, pp. 260–264
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「對稱性與守恆律」聽成「對稱性與 uce 橫率」、「不變性」聽成「吳 Miranda 性」、「守恆」聽成「手騰／受騰／受恨／受渴」、「空間轉動」聽成「空間短動」、「角動量」聽成「腳動量／角度量」、「動量」聽成「重量」、「顯函數」聽成「顯悍數」、「被動觀點」聽成「對動觀點／內動觀點」、「坐標系」聽成「左胶系」、「打擾」聽成「打攪／打找／打造」、「等價」聽成「增加／增長／等降／等下」、「第 $\alpha$ 個粒子」聽成「dα 的例子」、「剛體」聽成「鋼體」、「果凍」聽成「裹凍」、「凍結」聽成「冲结／重結」、「外積」聽成「外齊」、「單位向量」聽成「單類向量」、「慣性系」聽成「冠性系」、「電荷守恆」聽成「電荷受恆」等。23:05–29:46 是寫黑板的空檔，字幕為雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 上學期的最後一課。**每一種對稱性，都帶來一個守恆律**：時間平移對稱帶來能量守恆，空間平移對稱帶來動量守恆，空間轉動對稱帶來角動量守恆。這集用拉氏力學證明這三個。證明不長，最容易出錯的是「平移」和「轉動」的意思：它們是**虛擬的操作**，不是真的運動。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 時間平移對稱：能量守恆](#1-時間平移對稱能量守恆)
- [2. 什麼是空間平移](#2-什麼是空間平移)
  - [2.1 虛擬的操作](#21-虛擬的操作)
  - [2.2 主動觀點和被動觀點](#22-主動觀點和被動觀點)
  - [2.3 哪些量會變](#23-哪些量會變)
- [3. 空間平移對稱：動量守恆](#3-空間平移對稱動量守恆)
- [4. 空間轉動對稱：角動量守恆](#4-空間轉動對稱角動量守恆)
  - [4.1 無限小轉動下，向量怎麼變](#41-無限小轉動下向量怎麼變)
  - [4.2 證明](#42-證明)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 步驟 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 時間平移對稱：能量守恆 | [▶ 00:00](https://youtu.be/nCACgwZaFg0?t=0) | §7.9, Eqs. (7.124)–(7.130) (pp. 260–261) |
| 什麼是空間平移 | [▶ 01:36](https://youtu.be/nCACgwZaFg0?t=96) | 【口頭】 |
| 空間平移對稱：動量守恆 | [▶ 14:29](https://youtu.be/nCACgwZaFg0?t=869) | Eqs. (7.131)–(7.137) (pp. 261–262) |
| 空間轉動對稱：角動量守恆 | [▶ 29:46](https://youtu.be/nCACgwZaFg0?t=1786) | Eqs. (7.138)–(7.149) (pp. 262–264) |

「**對稱性（symmetry）**」又叫「**不變性（invariance）**」，兩個詞是同一件事。

黑板右側列了課本第 7 章的習題：7.28、7.30、7.38、7.41。

---

## 1. 時間平移對稱：能量守恆

[▶ 00:35](https://youtu.be/nCACgwZaFg0?t=35)

**時間平移對稱**的意思是：$L$ 不顯含時間，或者說 $H$ 不顯含時間。[第 42 集](42-hamiltonian-mechanics.md#3-哈密頓量何時守恆)已經證明過，

$$
\frac{\partial H}{\partial t} = -\frac{\partial L}{\partial t} = 0 \quad\Longrightarrow\quad \frac{dH}{dt} = 0 \quad\Longrightarrow\quad \text{能量守恆}
$$

（這裡的 $H$ 就是總能量，也就是第 42 集說的「一般的系統」。）

---

## 2. 什麼是空間平移

### 2.1 虛擬的操作

[▶ 01:36](https://youtu.be/nCACgwZaFg0?t=96)

【口頭】**空間平移不是粒子在運動**，兩者不要搞混：

| | 真的運動 | 空間平移 |
|---|---|---|
| 發生在哪裡 | 真實世界 | 腦袋裡的想像，是**虛擬**的 |
| 時間 | 一直往前走 | **凍結**在某一刻 $t = t_0$，哪一刻都可以 |

### 2.2 主動觀點和被動觀點

[▶ 03:08](https://youtu.be/nCACgwZaFg0?t=188)

同一個平移，有兩種想法：

- **主動觀點**：平移**系統**，不碰坐標系。把整個系統當成一個**剛體**，整塊搬過去。
- **被動觀點**：平移**坐標系**，不碰系統。

兩種觀點**等價**，只要平移的大小相同、**方向相反**，得到的結論就一樣。

【口頭】有人說主動觀點比較不好，因為搬動系統會干擾它的狀態。老師說**這是錯的**：平移只是想像，沒有真的碰系統，所以兩種觀點都不會干擾它。

### 2.3 哪些量會變

[▶ 10:51](https://youtu.be/nCACgwZaFg0?t=651)

- **位置向量會變**，而且每個粒子的改變量 $\delta\vec{r}$ 都**一樣**，所以 $\delta\vec{r}$ 沒有粒子的下標 $\alpha$：

$$
\vec{r}_\alpha \to \vec{r}_\alpha{}' = \vec{r}_\alpha + \delta\vec{r}
$$

- **速度向量不變**：$\dot{\vec{r}}_\alpha \to \dot{\vec{r}}_\alpha$。

【口頭】用被動觀點最容易看出速度不變：只是移動坐標軸，速度的箭頭根本沒動。用主動觀點，就想像整個系統被**果凍**裹住，連速度的箭頭一起搬走，大小和方向都不變。

---

## 3. 空間平移對稱：動量守恆

[▶ 14:29](https://youtu.be/nCACgwZaFg0?t=869)

系統有 $N$ 個粒子，$L = L\left(\vec{r}_\alpha, \dot{\vec{r}}_\alpha\right)$，顯不顯含 $t$ 都沒關係。廣義坐標就用直角坐標 $x_{\alpha i}$：第 $\alpha$ 個粒子的第 $i$ 個分量，$i = 1, 2, 3$。

**第 1 步：$L$ 的變化量**。速度不變，所以

$$
\delta L = L\left(\vec{r}_\alpha + \delta\vec{r}, \dot{\vec{r}}_\alpha\right) - L\left(\vec{r}_\alpha, \dot{\vec{r}}_\alpha\right)
$$

**第 2 步：取無限小的平移**。只留一次方項：

$$
\delta L = \sum_{\alpha=1}^{N}\sum_{i=1}^{3}\frac{\partial L}{\partial x_{\alpha i}}\delta r_i
$$

**第 3 步：用 EL 方程**。$\frac{\partial L}{\partial x_{\alpha i}} = \frac{d}{dt}\frac{\partial L}{\partial\dot x_{\alpha i}} = \dot p_{\alpha i}$，所以

$$
\delta L = \sum_\alpha\sum_i\dot p_{\alpha i}\,\delta r_i = \sum_i\left(\sum_\alpha\dot p_{\alpha i}\right)\delta r_i
$$

**第 4 步：空間平移不變**，就是 $\delta L = 0$。因為 $\delta\vec{r}$ 的方向**可以任意選**，可以只讓 $\delta r_1 \ne 0$，也可以只讓 $\delta r_2 \ne 0$ 或只讓 $\delta r_3 \ne 0$。所以三個係數要分別等於零：

$$
\frac{d}{dt}\sum_\alpha p_{\alpha i} = 0, \qquad i = 1, 2, 3
$$

合起來就是**總動量守恆**：

$$
\boxed{\vec{P} = \sum_{\alpha=1}^{N}\vec{p}_\alpha = \text{常數}}
$$

> 【課本補充】課本 p. 262 指出，只要 $L$ 對**某一個方向**的平移不變，**那個方向**的動量就守恆，系統不必完全孤立。

> 以下**不是逐字稿內容**，是依課本這句話舉的例子：[第 41 集](41-lagrangian-examples-rolling-disk-and-wedge.md)的可動楔形物放在光滑地面上。整個系統水平移動時 $L$ 不變，所以水平動量守恆；鉛直方向有重力位能，所以鉛直動量不守恆。

---

## 4. 空間轉動對稱：角動量守恆

[▶ 29:46](https://youtu.be/nCACgwZaFg0?t=1786)

轉動也是**虛擬操作**，時間一樣凍結。主動觀點轉系統，被動觀點轉坐標軸；轉軸相同、角度大小相同、**轉向相反**時，兩者等價。

### 4.1 無限小轉動下，向量怎麼變

[▶ 30:48](https://youtu.be/nCACgwZaFg0?t=1848)

和平移不同，轉動時**所有的向量都會變**：位置、速度、加速度都一樣處理。

設轉軸方向是單位向量 $\vec{n}$，轉的角度是無限小的 $\delta\theta$。任何向量 $\vec{V}$ 的改變量是

$$
\boxed{\delta\vec{V} = \delta\theta\,\vec{n}\times\vec{V}}
$$

**為什麼**：設 $\vec{V}$ 和轉軸的夾角是 $\alpha$（這個 $\alpha$ 是角度，不是粒子編號）。
- **大小**：$\vec{V}$ 的尖端繞著轉軸走一小段圓弧，半徑是 $\lvert\vec{V}\rvert\sin\alpha$。角度無限小時，弧長就是 $\lvert\delta\vec{V}\rvert$，所以 $\lvert\delta\vec{V}\rvert = \lvert\vec{V}\rvert\sin\alpha\,\delta\theta$，和外積的大小相同。
- **方向**：用右手定則檢查，也和 $\vec{n}\times\vec{V}$ 相同。

套用到位置和速度：

$$
\delta\vec{r}_\alpha = \delta\theta\,\vec{n}\times\vec{r}_\alpha, \qquad \delta\dot{\vec{r}}_\alpha = \delta\theta\,\vec{n}\times\dot{\vec{r}}_\alpha
$$

### 4.2 證明

[▶ 34:58](https://youtu.be/nCACgwZaFg0?t=2098)

**第 1 步：$L$ 的變化量**。這次位置和速度都變，所以有兩項：

$$
\delta L = \delta\theta\sum_\alpha\sum_i\left[\frac{\partial L}{\partial x_{\alpha i}}\left(\vec{n}\times\vec{r}_\alpha\right)_i + \frac{\partial L}{\partial\dot x_{\alpha i}}\left(\vec{n}\times\dot{\vec{r}}_\alpha\right)_i\right]
$$

**第 2 步：換成動量**。第一項用 EL 方程，$\frac{\partial L}{\partial x_{\alpha i}} = \dot p_{\alpha i}$；第二項直接用定義，$\frac{\partial L}{\partial\dot x_{\alpha i}} = p_{\alpha i}$：

$$
\delta L = \delta\theta\sum_\alpha\sum_i\left[\dot p_{\alpha i}\left(\vec{n}\times\vec{r}_\alpha\right)_i + p_{\alpha i}\left(\vec{n}\times\dot{\vec{r}}_\alpha\right)_i\right]
$$

**第 3 步：合併成全微分**。轉軸 $\vec{n}$ 和時間無關，所以兩項剛好是乘積的微分：

$$
\delta L = \delta\theta\,\frac{d}{dt}\sum_\alpha\vec{p}_\alpha\cdot\left(\vec{n}\times\vec{r}_\alpha\right)
$$

**第 4 步：純量三重積可以循環**，$\vec{p}_\alpha\cdot\left(\vec{n}\times\vec{r}_\alpha\right) = \vec{n}\cdot\left(\vec{r}_\alpha\times\vec{p}_\alpha\right)$。$\vec{n}$ 沒有下標 $\alpha$，提到外面：

$$
\delta L = \delta\theta\,\vec{n}\cdot\frac{d}{dt}\sum_\alpha\vec{r}_\alpha\times\vec{p}_\alpha = \delta\theta\,\vec{n}\cdot\frac{d\vec{L}_{\text{總}}}{dt}
$$

其中 $\vec{L}_{\text{總}} = \sum_\alpha\vec{r}_\alpha\times\vec{p}_\alpha$ 是相對於慣性系原點的總角動量（下標是筆記加的，避免和拉氏量 $L$ 搞混）。

**第 5 步：空間轉動不變**，就是 $\delta L = 0$。$\vec{n}$ 的方向可以任意選，所以

$$
\boxed{\frac{d\vec{L}_{\text{總}}}{dt} = 0, \qquad \text{總角動量守恆}}
$$

> 【課本補充】課本 p. 264：如果 $L$ 只對**某一根軸**的轉動不變，就只有繞**那根軸**的角動量守恆。例如 Example 7.4 的倒置圓錐，鉛直軸是對稱軸，所以繞鉛直軸的角動量守恆。這就是[第 37 集](37-lagrangian-example-inverted-cone.md)和[第 38 集](38-lagrangian-examples-cone-and-spherical-pendulum.md)的第一個守恆量。
>
> 課本也說，這些結果一般歸功於諾特（Emmy Noether），稱為**諾特定理**。

---

## 5. 一頁速查表

| 對稱性 | 守恆量 | 證明的關鍵一步 |
|---|---|---|
| 時間平移 | 能量 | $\frac{dH}{dt} = -\frac{\partial L}{\partial t} = 0$ |
| 空間平移 | 總動量 $\sum_\alpha\vec{p}_\alpha$ | $\delta L = \sum_i\left(\sum_\alpha\dot p_{\alpha i}\right)\delta r_i = 0$，$\delta\vec{r}$ 任意 |
| 空間轉動 | 總角動量 $\sum_\alpha\vec{r}_\alpha\times\vec{p}_\alpha$ | $\delta L = \delta\theta\,\vec{n}\cdot\frac{d}{dt}\sum_\alpha\vec{r}_\alpha\times\vec{p}_\alpha = 0$，$\vec{n}$ 任意 |
| 規範變換 | 電荷 | 【口頭】電磁學的內容，這門課不講 |

| 操作 | 位置向量 | 速度向量 |
|---|---|---|
| 空間平移 | $\delta\vec{r}_\alpha = \delta\vec{r}$，每個粒子都一樣 | 不變 |
| 空間轉動 | $\delta\theta\,\vec{n}\times\vec{r}_\alpha$ | $\delta\theta\,\vec{n}\times\dot{\vec{r}}_\alpha$ |

---

## 6. 與後續集數的連結

這是理論力學（一）的最後一集。

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 動量守恆、角動量守恆 | 理論力學（二）的第 8 章，聯心力運動（第 47 集起） |

---

## 附：本集一句話總結

> **對稱就會守恆：時間平移對稱給能量，空間平移對稱給動量，空間轉動對稱給角動量；而平移和轉動都是把時間凍結後，在腦袋裡做的虛擬操作。**

---

*筆記依據林立教授「理論力學（一）」15-3 錄影逐字稿（whisper large-v3-turbo，38:50）、黑板影格與 `Thornton & Marion`（5th ed.）§7.9 整理。*
