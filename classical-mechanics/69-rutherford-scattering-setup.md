---
course: 理論力學（二）（中興大學物理系，林立）
episode: 69
lecture: 8-1（拉塞福散射）
date: —
video: https://youtu.be/m9e5gdRugj0
notes: 課本 `Thornton & Marion` Ch. 9 §§9.9–9.10 (pp. 364–366, 369)
---

# 第 69 集 · 8-1：拉塞福散射 [▶ 影片](https://youtu.be/m9e5gdRugj0)

← 上一集：[68](68-computing-differential-cross-section-continued.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[70](70-rutherford-scattering-continued.md) →

> **課程**：理論力學（二）（Classical Mechanics II），國立中興大學物理系 — 第 69 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（59:46，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§§9.9–9.10, pp. 364–366, 369
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「拉塞福散射」聽成「拉塞浦／拉瑟弗／拉瑟斧／拉塞浮散射」、「散射截面」聽成「散射界面／散射節面／散射減面」、「質心系」聽成「直心系／直星系／執行系／直行系」、「折合質量系」聽成「哲合質量系」、「聯心力」聽成「連心力／連性力」、「$\psi$」聽成「普斯尼／Pussy」、「$\theta'$」聽成「θπ／DETA prime」、「$\Theta$、$\Theta_0$」聽成「大θ、θ0」、「$K_0'$」聽成「K0π／KEI」、「軸對稱」聽成「軸對層」、「古典折返點」聽成「古典折翻點」、「勞倫茲變換」聽成「羅倫茲變換」、「伽利略變換」聽成「伽利略變幻」、「守恆量」聽成「手棚量／手弓量」、「庫侖靜電力」聽成「庫倫靜電力」等。13:15–16:08、20:15–24:55、33:30–35:40、40:45–43:55、48:35–51:10、53:45–55:55、58:00–59:25 為擦寫黑板空檔，字幕出現雜訊，略過。以下正文依黑板影格還原，不再逐處標註。

> 本集先把前幾集建立的微分散射截面「迂迴戰術」完整串起來（並確認撞擊參數在實驗室系與折合質量系相等：$b = b'$），再以物理史上極為著名的**拉塞福散射（Rutherford scattering）**為例，示範如何在折合質量系中把聯心力軌道方程與撞擊參數 $b$ 聯繫起來：釐清散射角 $\theta'$ 與球座標極角 $\Theta$ 的區別、利用軌跡前後對稱找出最近點極角 $\Theta_0 = \frac{\pi + \theta'}{2}$ 與積分符號選擇，並以 $l = b\sqrt{2\mu K_0'}$ 將 $b$ 引入微分方程，替下一集正式積出拉塞福散射公式備齊全部零件。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 總整理：迂迴計算微分散射截面的完整藍圖](#1-總整理迂迴計算微分散射截面的完整藍圖)
  - [1.1 三參考系關係與撞擊參數不變性](#11-三參考系關係與撞擊參數不變性)
  - [1.2 折合質量系的計算流程](#12-折合質量系的計算流程)
- [2. 釐清符號：散射角與球座標極角](#2-釐清符號散射角與球座標極角)
- [3. 折合質量系中由軌道方程聯繫撞擊參數與散射角](#3-折合質量系中由軌道方程聯繫撞擊參數與散射角)
  - [3.1 排斥型聯心力的前後半段對稱與正負號選擇](#31-排斥型聯心力的前後半段對稱與正負號選擇)
  - [3.2 角動量守恆引入撞擊參數](#32-角動量守恆引入撞擊參數)
  - [3.3 決定前半段終點的極角](#33-決定前半段終點的極角)
- [4. 正式引入拉塞福散射模型](#4-正式引入拉塞福散射模型)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 階段 | 影片時間 | 核心內容 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|---|
| 複習散射截面計算藍圖 | [▶ 00:00](https://youtu.be/m9e5gdRugj0?t=0) | 回顧三參考系等價性、$b = b'$ 與折合質量系公式 $\sigma'\left(\theta'\right) = \frac{b}{\sin\theta'}\left\lvert\frac{db}{d\theta'}\right\rvert$ | §9.9 Eqs. (9.120), (9.124) (pp. 364, 366) |
| 釐清 $\theta'$ 與 $\Theta$ | [▶ 16:08](https://youtu.be/m9e5gdRugj0?t=968) | 訂正先前用詞：$\theta'$ 是散射角，$\Theta$ 才是球座標極角（$t \to +\infty$ 時 $\Theta \to \theta'$） | §9.9 Fig. 9-22 (p. 365) |
| 軌道方程、對稱性與 $l = b\sqrt{2\mu K_0'}$ | [▶ 24:55](https://youtu.be/m9e5gdRugj0?t=1495) | 排斥型 $U\left(r\right) = \frac{k}{r}$ 前後半段對稱、前半段取正號、代入 $l = b\sqrt{2\mu K_0'}$ | §9.9 Eqs. (9.121)–(9.123) (pp. 364–365) |
| 最近點極角 $\Theta_0$ 與拉塞福模型 | [▶ 51:12](https://youtu.be/m9e5gdRugj0?t=3072) | 由對稱得 $\Theta_0 = \frac{\pi + \theta'}{2}$；定義排斥型庫侖散射 $U\left(r\right) = \frac{k}{r}$，$k = \frac{q_1 q_2}{4\pi\varepsilon_0} > 0$ | §9.10 Eq. (9.136) (p. 369) |

> **符號整理**：沿用[第 66 集](66-cross-sections-in-reduced-mass-and-cm-frames.md)起的一撇 `'` 代表**折合質量系**；本集新增大寫 **$\Theta$** 代表折合質量系中子彈的**球座標極角**（以與散射角 $\theta'$ 區分），**$\Theta_0$** 為最近點 $r = r_{\min}$ 處的極角，**$K_0'$** 為子彈在折合質量系中的初始動能（等於折合質量系的守恆總動能）。

---

## 1. 總整理：迂迴計算微分散射截面的完整藍圖

### 1.1 三參考系關係與撞擊參數不變性

[▶ 00:00](https://youtu.be/m9e5gdRugj0?t=0)

先總結前兩集（[第 67 集](67-computing-differential-cross-section.md)–[第 68 集](68-computing-differential-cross-section-continued.md)）的核心結果：
- 三個參考系的微分散射截面元素與總截面完全相等：
  $$
  d\sigma\left(\psi, \phi\right) = d\sigma'\left(\theta', \phi'\right) = d\sigma_{CM}\left(\theta_{CM}, \phi_{CM}\right), \qquad \sigma_{\text{tot}} = \sigma'_{\text{tot}} = \sigma_{CM,\text{tot}}
  $$
- 方位角三者皆同（$\phi = \phi' = \phi_{CM}$），且質心系與折合質量系的散射角也相同（$\theta' = \theta_{CM} \implies d\Omega' = d\Omega_{CM} \implies \sigma' = \sigma_{CM}$），但實驗室角 $\psi \neq \theta'$ 導致 $d\Omega \neq d\Omega'$，故 $\sigma\left(\psi, \phi\right) \neq \sigma'\left(\theta', \phi'\right)$。
- 當散射力為**聯心力**時具軸對稱，與 $\phi$ 無關。在實驗室系裡，對排斥型聯心力（$db > 0 \implies d\psi < 0$，取絕對值或加負號保正）：
  $$
  \sigma\left(\psi\right) = \frac{b}{\sin\psi}\left\lvert\frac{db}{d\psi}\right\rvert
  $$

**補上關鍵一環：撞擊參數在參考系間不變（$b = b'$）**[▶ 07:12](https://youtu.be/m9e5gdRugj0?t=432)

在古典力學（伽利略變換）下長度尺度絕對不變，故實驗室系撞擊參數 $b$ 與折合質量系撞擊參數 $b'$ 相等；即使推廣到狹義相對論（勞倫茲變換），撞擊參數是**垂直於相對運動方向**的橫向長度，同樣不發生長度收縮，因此恆有

$$
\boxed{b = b'}
$$

---

### 1.2 折合質量系的計算流程

[▶ 09:14](https://youtu.be/m9e5gdRugj0?t=554)

因為直接在實驗室系求 $b\left(\psi\right)$ 非常困難（「不要傻乎乎地去撞牆」），我們採**迂迴前進**三步驟：

1. **在折合質量系中求 $b\left(\theta'\right)$**（靶 $m_2$ 永遠固定在原點，直接用第八章單體聯心力軌道方程！）。
2. **算出折合質量系微分散射截面**（同樣由圓環粒子數守恆，$I\cdot 2\pi b\,db = I\cdot\sigma'\left(\theta'\right)2\pi\sin\theta'\,\lvert d\theta'\rvert$）：
   $$
   \boxed{\sigma'\left(\theta'\right) = \frac{b}{\sin\theta'}\left\lvert\frac{db}{d\theta'}\right\rvert}
   $$
   （若只需要**總散射截面** $\sigma_{\text{tot}}$，因三參考系相等，直接在這一步對 $\sigma'\left(\theta'\right)d\Omega'$ 積分即可，不必轉回實驗室系！）
3. **利用[第 68 集](68-computing-differential-cross-section-continued.md)的轉換公式轉回實驗室系**，即得目標 $\sigma\left(\psi\right)$：
   $$
   \sigma\left(\psi\right) = \sigma'\left(\theta'\right)\frac{\left(x\cos\psi + \sqrt{1 - x^2\sin^2\psi}\right)^2}{\sqrt{1 - x^2\sin^2\psi}}, \qquad \theta' = \psi + \sin^{-1}\left(x\sin\psi\right), \qquad x \equiv \frac{m_1}{m_2}
   $$

---

## 2. 釐清符號：散射角與球座標極角

[▶ 16:08](https://youtu.be/m9e5gdRugj0?t=968)

在正式計算前，老師特別訂正先前口頭上的用詞不嚴謹處：**散射角 $\theta'$ 並不等於球座標系的第一個角（極角）**！

在折合質量系中，把原點固定在靶粒子 $m_2$ 身上，取入射方向為 $+z$ 軸：
- **極角 $\Theta$**（大寫希臘字母 Theta）：運動過程中任一時刻，從原點 $m_2$ 指向子彈 $m_1$ 的位置向量 $\vec r$ 與 $+z$ 軸的夾角。
  - 在 $t \to -\infty$ 時（子彈在入射線遙遠左方），$\vec r$ 指向 $-z$ 方向，故 **$\Theta = \pi$**（$r = +\infty$）。
  - 隨著子彈靠近再被排斥散射出去，$\Theta$ 一路單調遞減。
- **散射角 $\theta'$**：出射漸近直線（$t \to +\infty$）與入射直線（$+z$ 軸）的夾角。只有當 $t \to +\infty$（$r \to +\infty$）時，極角 $\Theta$ 才會趨近於散射角 $\theta'$：
  $$
  \lim_{t \to +\infty}\Theta\left(t\right) = \theta'
  $$

因為是聯心力問題，整個軌跡落在單一碰撞平面內，方位角 $\phi'$ 不影響計算。

---

## 3. 折合質量系中由軌道方程聯繫撞擊參數與散射角

### 3.1 排斥型聯心力的前後半段對稱與正負號選擇

[▶ 24:55](https://youtu.be/m9e5gdRugj0?t=1495)

回顧[第 50 集](50-solving-two-body-central-force.md)（第八章）由能量守恆與角動量守恆推出的聯心力軌道微分方程（適用於 $l \neq 0$，此處以 $\Theta$ 取代小寫 $\theta$，折合質量 $\mu \equiv \frac{m_1 m_2}{m_1 + m_2}$；對應課本 §9.9 Eq. (9.121), p. 364）：

$$
\frac{dr}{d\Theta} = \pm\frac{r^2}{l}\sqrt{2\mu\left[E - U\left(r\right) - \frac{l^2}{2\mu r^2}\right]}
\quad\Longrightarrow\quad
\boxed{d\Theta = \frac{\pm\dfrac{l}{r^2}\,dr}{\sqrt{2\mu\left[E - U\left(r\right) - \dfrac{l^2}{2\mu r^2}\right]}}}
$$

現在考慮排斥型反平方位能 $U\left(r\right) = \dfrac{k}{r}$（$k > 0$，無負號；注意影片 46:55 老師口頭一時說成「吸引性」，隨即於 47:13 與黑板文字明確為「排斥型」）：
- 有效位能 $U_{\text{eff}}\left(r\right) = \dfrac{k}{r} + \dfrac{l^2}{2\mu r^2}$ 恆正且隨 $r$ 單調遞減，故總能量必滿足 $E > 0$，且**只有一個古典折返點 $r_1 = r_{\min}$**（最接近靶的距離），軌道為開放的雙曲線。

將子彈從 $t \to -\infty$ 到 $t \to +\infty$ 的整個散射歷程，以最近點 $r = r_{\min}$ 所在射線為對稱軸，切分成**左右對稱的前半段與後半段**[▶ 27:59](https://youtu.be/m9e5gdRugj0?t=1679)：

| 階段 | 距離 $r$ 的變化 | 極角 $\Theta$ 的變化 | $\dfrac{dr}{d\Theta}$ 的正負 | 公式取號 |
|---|---|---|---|---|
| **前半段**（靠近靶） | $+\infty \to r_{\min}$（減小） | $\pi \to \Theta_0$（減小） | $\dfrac{dr}{d\Theta} > 0$ | **取正號（$+$）** |
| **後半段**（遠離靶） | $r_{\min} \to +\infty$（增大） | $\Theta_0 \to \theta'$（減小） | $\dfrac{dr}{d\Theta} < 0$ | **取負號（$-$）** |

因為前後半段完全鏡像對稱，接下來我們**只需對前半段積分**（取正號 $+$）即可！

---

### 3.2 角動量守恆引入撞擊參數

[▶ 37:13](https://youtu.be/m9e5gdRugj0?t=2233)

撞擊參數 $b$ 怎麼跑進軌道方程裡？靠的是**第一個守恆量——角動量 $l$**！

因為 $l$ 全程守恆，它的值就等於 $t \to -\infty$ 的初始值：此時子彈在折合質量系中（帶有折合質量 $\mu$）是沿入射直線運動的自由粒子，到原點 $m_2$ 的垂直力臂正是**撞擊參數 $b$**，因此

$$
l = b\cdot p_{1i}' = b\cdot\mu v_{1i}' = \boxed{b\sqrt{2\mu K_0'}}
$$

其中 $K_0' \equiv \dfrac{1}{2}\mu\left(v_{1i}'\right)^2$ 是子彈在折合質量系中的初始動能（因折合質量系中靶 $m_2$ 永遠靜止、且彈性碰撞動能守恆，$K_0'$ 即系統在折合質量系中的守恆總動能；又因 $r \to \infty$ 時 $U\left(\infty\right) = 0$，亦等於系統總能量 $E = K_0'$）。

將 $l = b\sqrt{2\mu K_0'}$ 代入前半段（取正號）的 $d\Theta$ 微分式（對應課本 Eq. (9.123), p. 365）[▶ 43:56](https://youtu.be/m9e5gdRugj0?t=2636)：

$$
\boxed{d\Theta = \frac{\dfrac{b\sqrt{2\mu K_0'}}{r^2}\,dr}{\sqrt{2\mu\left[E - U\left(r\right) - \dfrac{l^2}{2\mu r^2}\right]}}}
$$

（注意到分子分母同除以 $\sqrt{2\mu K_0'}$ 且取 $E = K_0'$，即化成課本 Eq. (9.123) 的無因次形式 $\dfrac{\left(b/r^2\right)dr}{\sqrt{1 - b^2/r^2 - U\left(r\right)/K_0'}}$！）

---

### 3.3 決定前半段終點的極角

[▶ 51:12](https://youtu.be/m9e5gdRugj0?t=3072)

要對前半段積分（$r: +\infty \to r_{\min}$ 對應 $\Theta: \pi \to \Theta_0$），必須先把最近點極角 $\Theta_0$ 用散射角 $\theta'$ 表示出來！

觀察對稱軸（過原點 $m_2$ 與最近點 $r_{\min}$ 的直線）：
- 入射漸近線與對稱軸的夾角、以及出射漸近線與對稱軸的夾角相等，設為 $\alpha$。
- 這兩個角加上出射散射角 $\theta'$ 剛好拼成平角 $\pi$：
  $$
  2\alpha + \theta' = \pi \quad\Longrightarrow\quad \alpha = \frac{\pi - \theta'}{2}
  $$
- 由圖形可見，最近點極角 $\Theta_0$ 等於 $\alpha$ 再加上散射角 $\theta'$：
  $$
  \boxed{\Theta_0 = \frac{\pi - \theta'}{2} + \theta' = \frac{\pi + \theta'}{2}}
  $$

> 【課本補充】課本 `Thornton & Marion` §9.9 Fig. 9-22 與 Eq. (9.122) (p. 365) 把圖中從入射漸近線到對稱軸所掃過的夾角直接記為大寫 $\Theta_{\text{課本}} = \alpha = \frac{\pi - \theta'}{2}$（對應本集前半段極角的變化量 $\pi - \Theta_0 = \frac{\pi - \theta'}{2}$），因此課本寫成 $\theta = \pi - 2\Theta_{\text{課本}}$，與本集幾何意義完全等價！

---

## 4. 正式引入拉塞福散射模型

[▶ 55:59](https://youtu.be/m9e5gdRugj0?t=3359)

全部數學準備就緒後，老師正式定義**拉塞福散射（Rutherford scattering）**：兩個點電荷之間由**庫侖靜電力**（反平方聯心力，故具軸對稱）造成的散射。本課程取**同性電荷**（排斥型，$q_1 q_2 > 0$），在 SI 制下其位能為（課本 §9.10 Eq. (9.136), p. 369）：

$$
\boxed{U\left(r\right) = \frac{k}{r}, \qquad k = \frac{q_1 q_2}{4\pi\varepsilon_0} > 0\quad\text{（同性電荷，排斥型）}}
$$

> 【口頭】**電磁學近似提醒**[▶ 57:00](https://youtu.be/m9e5gdRugj0?t=3420)：散射過程中兩個點電荷彼此之間存在**相對運動**，嚴格依電磁學而言，運動電荷間的作用力不會只是純粹的庫侖靜電力（還會涉及磁力與推遲電磁場）；因此拉塞福散射用庫侖靜電位能 $U\left(r\right) = \frac{k}{r}$ 本身即是一項非相對論性的物理近似。

正式積分求解 $b\left(\theta'\right)$ 與拉塞福微分散射截面公式留待下一集完成。

---

## 5. 一頁速查表

| 項目 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 撞擊參數不變性 | $b = b'$ | 橫向長度在伽利略與勞倫茲變換下皆不變 |
| 折合質量系截面公式 | $\sigma'\left(\theta'\right) = \dfrac{b}{\sin\theta'}\left\lvert\dfrac{db}{d\theta'}\right\rvert$ | 迂迴戰術：先算 $\sigma'\left(\theta'\right)$ 再用第 68 集公式轉回 $\sigma\left(\psi\right)$ |
| 散射角 vs 球座標極角 | $\Theta\left(t \to -\infty\right) = \pi$，$\Theta\left(t \to +\infty\right) = \theta'$ | $\theta'$ 是出射漸近線夾角，$\Theta$ 是瞬時位置向量極角 |
| 軌道方程前半段取號 | $d\Theta = +\dfrac{\left(l/r^2\right)dr}{\sqrt{2\mu\left[E - U\left(r\right) - \frac{l^2}{2\mu r^2}\right]}}$ | 前半段 $r, \Theta$ 同減故 $\frac{dr}{d\Theta} > 0$（取 $+$）；後半段取 $-$ |
| 角動量引入 $b$ | $l = b\cdot p_{1i}' = b\sqrt{2\mu K_0'}$ | 守恆量取 $t \to -\infty$ 自由粒子初態值；$E = K_0'$ |
| 最近點極角 $\Theta_0$ | $\Theta_0 = \dfrac{\pi - \theta'}{2} + \theta' = \dfrac{\pi + \theta'}{2}$ | 由前後對稱 $2\alpha + \theta' = \pi$ 得 $\Delta\Theta = \pi - \Theta_0 = \frac{\pi - \theta'}{2}$ |
| 拉塞福散射位能 | $U\left(r\right) = \dfrac{k}{r}$，$k = \dfrac{q_1 q_2}{4\pi\varepsilon_0} > 0$ | 排斥型庫侖靜電力（忽略相對運動磁效應之近似） |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 積分 $d\Theta$ 求 $b\left(\theta'\right)$ 與拉塞福位能 $U\left(r\right) = \frac{k}{r}$ | [第 70 集（8-2）](70-rutherford-scattering-continued.md)：拉塞福散射（續）——算出 $b = \frac{k}{2K_0'}\cot\frac{\theta'}{2}$、拉塞福微分散射截面 $\sigma'\left(\theta'\right) \propto \sin^{-4}\left(\theta'/2\right)$ 與發散的總散射截面（長程力特性） |

---

## 附：本集一句話總結

> **要計算拉塞福散射截面，先在折合質量系中利用軌跡前後對稱找出最近點極角 $\Theta_0 = \frac{\pi + \theta'}{2}$，再藉角動量守恆 $l = b\sqrt{2\mu K_0'}$ 把撞擊參數 $b$ 帶入聯心力軌道微分方程，下一集一舉積分即得 $b\left(\theta'\right)$ 與拉塞福公式。**

---

*筆記依據林立教授「理論力學（二）」8-1 錄影逐字稿（whisper large-v3-turbo，59:46）、黑板影格核對與課本 `Thornton & Marion`（5th ed.）§§9.9–9.10 整理。*
