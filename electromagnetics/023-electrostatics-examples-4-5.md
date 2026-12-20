---
course: 電磁學（一）（中興大學物理系）
episode: 23
lecture: 電磁學（一）8-2 靜電學的例題四五
date: 2020-10-26（YouTube 上傳日）
video: https://youtu.be/ithqapjCe1k
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2.3（pp. 71–75，類 Ex. 2.3–2.5）（PDF pp. 90–94）
---

# 第 23 集 · 電磁學（一）8-2：例題二三更正、高斯定律與 Helmholtz 觀點、例題四五 [▶ 影片](https://youtu.be/ithqapjCe1k)

← 上一集：[022（靜電學的例題一二三）](022-electrostatics-examples-1-2-3.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[024（靜電學的例題六七八九）](024-electrostatics-examples-6-7-8-9.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 23 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（50:18，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「圓柱對稱／圓柱座標」常聽成「原度／圓度對稱／原度座標」，「球殼／球殼定理」聽成「抽殼定理／求克定義」，「球心／球對稱」聽成「求新／求對稱／酬對稱」，「各向同性」聽成「各項同性」，「徑向」聽成「近向」，「$\sigma$」聽成「C／Sigma」，「$\epsilon_0$」聽成「Y0／1 分 0」，「$\phi$」聽成「C／V／費」，「$r$」聽成「2／小二」，「領先非零項」聽成「領弦的非零項」，「Helmholtz 定理」聽成「Helm Post／Helm Hosts 定理」，「旋度」聽成「旋渡／懸渡」，「逆時針」聽成「反時針」。板書安靜空檔（`07:20–08:20`、`20:04`、`25:21–26:51`、`35:26–35:56`、`44:36–45:06`）的字幕組字樣與亂碼為 whisper 靜音幻覺，正文略過。

> 這一集是靜電學例題課第二節：開場先紅筆修正上一集**例題二（均勻帶電圓環）**漏乘投影因子 $\cos\theta$ 的疏漏，並同步更正**例題三（均勻帶電圓盤）**及其無限大平面極限 $\vec{E} = \frac{\sigma}{2\epsilon_0}\vec{e}_z$；接著切入本集核心——改用**表述三（高斯定律積分形式）**解題，並以 **Helmholtz 定理**深度點破「單靠高斯定律積分只給出散度、必須靠高度對稱性把**旋度為零**的資訊輸入才能解出電場」；最後完整示範**例題四（均勻帶電球殼，驗證球殼定理）**與**例題五（無限長均勻帶電直線）**的嚴格對稱性論證與高斯面計算。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 開場更正：例題二（均勻帶電圓環）與例題三（均勻帶電圓盤）](#1-開場更正例題二均勻帶電圓環與例題三均勻帶電圓盤)
  - [1.1 例題二修正：補回投影因子 $\cos\theta$](#11-例題二修正補回投影因子-costheta)
  - [1.2 例題三修正：均勻帶電圓盤與無限大平面極限](#12-例題三修正均勻帶電圓盤與無限大平面極限)
- [2. 方法論核心：為什麼單靠高斯定律積分形式解不出電場？（Helmholtz 觀點）](#2-方法論核心為什麼單靠高斯定律積分形式解不出電場helmholtz-觀點)
- [3. 例題四：半徑 $R$ 均勻帶電正圓球殼（驗證球殼定理）](#3-例題四半徑-r-均勻帶電正圓球殼驗證球殼定理)
- [4. 例題五：無限長均勻帶電直線（線電荷密度 $\lambda$）](#4-例題五無限長均勻帶電直線線電荷密度-lambda)
- [5. 一頁速查表（本集解題工具）](#5-一頁速查表本集解題工具)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 單元／題目 | 影片 | 使用方法與對應課本 |
|---|---|---|
| 更正第 22 集例題二（帶電圓環）與例題三（帶電圓盤） | [▶ 00:00](https://youtu.be/ithqapjCe1k?t=0) | 表述二直接積分（補回 $\cos\theta$ 投影因子） |
| 高斯定律積分形式為何需要對稱性？（Helmholtz 定理解析） | [▶ 10:27](https://youtu.be/ithqapjCe1k?t=627) | 表述三＋Helmholtz 定理（Griffiths §2.2.3 pp. 71–73） |
| 例題四：均勻帶電正圓球殼內外電場（球殼定理） | [▶ 08:50](https://youtu.be/ithqapjCe1k?t=530)、[▶ 19:26](https://youtu.be/ithqapjCe1k?t=1166) | 球對稱論證＋同心球高斯面（類 Griffiths Ex. 2.3） |
| 例題五：無限長均勻帶電直線電場 | [▶ 35:26](https://youtu.be/ithqapjCe1k?t=2126) | 圓柱對稱四步論證＋同軸圓柱高斯面（類 Griffiths Ex. 2.4） |

---

## 1. 開場更正：例題二（均勻帶電圓環）與例題三（均勻帶電圓盤）

[▶ 00:00](https://youtu.be/ithqapjCe1k?t=0)

### 1.1 例題二修正：補回投影因子 $\cos\theta$

上節課（第 22 集）計算半徑為 $r$、線電荷密度為 $\lambda$ 的均勻帶電圓環在中軸線上距圓心 $z$ 處（點 $P$）的靜電場時，雖已由對稱性消去平行 $xy$ 平面的水平分量，卻漏乘了垂直分量投影因子 $\cos\theta$！老師以紅筆補回：
- 由幾何圖形：$\cos\theta = \dfrac{z}{\sqrt{r^2 + z^2}}$。
- 補入積分式後，分母變成 $\left(r^2 + z^2\right)^{3/2}$，對圓周角 $\phi$ 積出 $2\pi$，正確結果為：
  $$
  \vec{E}\left(z\right) = \frac{1}{4\pi\epsilon_0}\frac{\left(2\pi r\lambda\right) z}{\left(r^2 + z^2\right)^{3/2}}\,\vec{e}_z = \frac{\lambda r z}{2\epsilon_0\left(r^2 + z^2\right)^{3/2}}\,\vec{e}_z
  $$
- **兩極限檢驗**（[▶ 02:02](https://youtu.be/ithqapjCe1k?t=122)）：
  1. $r \to +\infty$（圓環拉無限大）：$\vec{E} \to \vec{0}$，合理。
  2. $z \to +\infty$（遠離圓環）：$\left(r^2 + z^2\right)^{3/2} \approx z^3$，得 $\vec{E} \approx \dfrac{Q}{4\pi\epsilon_0 z^2}\vec{e}_z$（其中 $Q = 2\pi r\lambda$），退化為點電荷公式，合理。

### 1.2 例題三修正：均勻帶電圓盤與無限大平面極限

[▶ 02:33](https://youtu.be/ithqapjCe1k?t=153)

半徑為 $R$、均勻面電荷密度為 $\sigma$ 的圓盤，可視為無窮多個同心細圓環（寬 $dr$、線密度 $\sigma\,dr$）疊加。直接套修正後的例題二公式對半徑 $r$ 自 $0$ 積至 $R$（$\vec{e}_z$ 為常向量、$z$ 對 $r$ 積分而言為常數，設 $z > 0$）：

$$
\begin{aligned}
\vec{E}\left(z\right) &= \frac{\sigma z}{2\epsilon_0}\left(\int_0^R \frac{r\,dr}{\left(r^2 + z^2\right)^{3/2}}\right)\vec{e}_z = \frac{\sigma z}{2\epsilon_0}\left[-\frac{1}{\sqrt{r^2 + z^2}}\right]_0^R \vec{e}_z \\
&= \frac{\sigma z}{2\epsilon_0}\left(\frac{1}{z} - \frac{1}{\sqrt{R^2 + z^2}}\right)\vec{e}_z = \frac{\sigma}{2\epsilon_0}\left(1 - \frac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z
\end{aligned}
$$

- **兩極限檢驗**（[▶ 04:05](https://youtu.be/ithqapjCe1k?t=245)）：
  1. **$z \to +\infty$（課堂小習題）**：老師提醒別只回答 $0$！要展開找出**領先的非零項**檢驗是否退化為點電荷。
     - > 以下**不是逐字稿內容**，是依二項式展開推論的驗證：
       > $\dfrac{z}{\sqrt{R^2 + z^2}} = \left(1 + \dfrac{R^2}{z^2}\right)^{-1/2} \approx 1 - \dfrac{R^2}{2z^2}$，代入得 $\vec{E}\left(z\right) \approx \dfrac{\sigma}{2\epsilon_0}\cdot\dfrac{R^2}{2z^2}\vec{e}_z = \dfrac{\pi R^2\sigma}{4\pi\epsilon_0 z^2}\vec{e}_z = \dfrac{Q}{4\pi\epsilon_0 z^2}\vec{e}_z$，完全正確！
  2. **$R \to +\infty$（無限大均勻帶電平面極限）**（[▶ 05:07](https://youtu.be/ithqapjCe1k?t=307)）：
     整個 $xy$ 平面均勻帶電（面密度 $\sigma$），$\dfrac{z}{\sqrt{R^2 + z^2}} \to 0$，得：
     $$
     \vec{E} = \frac{\sigma}{2\epsilon_0}\,\vec{e}_z \qquad \left(z > 0\right)
     $$
     電場為均勻常向量，**與距平面距離 $z$ 無關**。

---

## 2. 方法論核心：為什麼單靠高斯定律積分形式解不出電場？（Helmholtz 觀點）

[▶ 10:27](https://youtu.be/ithqapjCe1k?t=627)

從例題四起改用靜電學理論基礎的**第三種表述（高斯定律積分形式）** $\displaystyle\oiint_{\partial\Omega}\vec{E}\cdot d\vec{A} = \frac{Q_\Omega}{\epsilon_0}$。老師先停下來剖析一個常被忽略的關鍵問題：

- **淺顯數學類比**（[▶ 11:32](https://youtu.be/ithqapjCe1k?t=692)）：
  已知未知函數滿足 $\int_1^{10} f\left(x\right)dx = 6$，單憑這條積分式絕對解不出 $f\left(x\right)$；除非從別的管道得知「$f\left(x\right) = c$ 為常數函數」，才立即解出 $c = \dfrac{2}{3}$。
- **Helmholtz 定理視角（本課通關密語！）**（[▶ 14:41](https://youtu.be/ithqapjCe1k?t=881)）：
  - 高斯定律積分形式等價於微分形式 $\nabla\cdot\vec{E} = \rho/\epsilon_0$，亦即**它只提供了電場「散度」的資訊**，完全沒給出「旋度」的資訊！
  - 依 Helmholtz 定理，必須同時掌握散度與旋度才能唯一決定電場。
  - **對稱性的真正角色**：在高度對稱的問題中，把所有對稱性「榨乾」論證出的電場形態（如 $\vec{E} = E_r\left(r\right)\vec{e}_r$ 或 $\vec{E} = E_s\left(s\right)\vec{e}_s$），**在數學上天然滿足 $\nabla\times\vec{E} = \vec{0}$**——等價於把缺失的「旋度資訊」補進來了！再配合高斯定律（散度資訊），就能順利解出 $\vec{E}\left(\vec{r}\right)$。

---

## 3. 例題四：半徑 $R$ 均勻帶電正圓球殼（驗證球殼定理）

[▶ 08:50](https://youtu.be/ithqapjCe1k?t=530)、[▶ 19:26](https://youtu.be/ithqapjCe1k?t=1166)

**題目**：一個半徑為 $R$、無厚度的中空正圓球殼，表面均勻分布靜電荷（面電荷密度為 $\sigma$）。求空間各點（球殼內與球殼外）的靜電場 $\vec{E}\left(\vec{r}\right)$。

### Step 1：尊重對稱性選座標並「榨乾」球對稱性

[▶ 20:34](https://youtu.be/ithqapjCe1k?t=1234)

1. 選球心為原點，採**三維球座標系** $\left(r, \theta, \phi\right)$，一般電場寫成 $\vec{E} = E_r\left(r,\theta,\phi\right)\vec{e}_r + E_\theta\left(r,\theta,\phi\right)\vec{e}_\theta + E_\phi\left(r,\theta,\phi\right)\vec{e}_\phi$。
2. **空間各向同性（球對稱）論證**：以球心為中心，所有方向地位平等：
   - 不允許有 $E_\theta$ 或 $E_\phi$ 分量（否則電場會偏向某切線方向，破壞各向同性）$\implies E_\theta = E_\phi = 0$。
   - 唯一存活的徑向分量 $E_r$ 在同一半徑球面上各方向必完全相同 $\implies E_r$ 與 $\theta, \phi$ 無關，只是 $r$ 的函數：
     $$
     \vec{E}\left(\vec{r}\right) = E_r\left(r\right)\vec{e}_r
     $$
3. **課堂小習題**（[▶ 23:43](https://youtu.be/ithqapjCe1k?t=1423)）：請代入球座標旋度公式驗算 $\nabla\times\left[E_r\left(r\right)\vec{e}_r\right] \equiv \vec{0}$（確認對稱性論證已將旋度資訊完整納入！）。

### Step 2：選取同心球高斯面並套用高斯定律

[▶ 27:52](https://youtu.be/ithqapjCe1k?t=1672)

取以球心為中心、半徑為 $r$ 的同心正圓球體作為區域 $\Omega$（表面 $S = \partial\Omega$ 面積元 $d\vec{A} = r^2\sin\theta\,d\theta\,d\phi\,\vec{e}_r$）。
在球面上 $r$ 為常數，故 $E_r\left(r\right)$ 為常數可提出積分號，左邊通量恆為：
$$
\oiint_S \vec{E}\cdot d\vec{A} = \int_0^{2\pi} d\phi \int_0^\pi E_r\left(r\right) r^2\sin\theta\,d\theta = 4\pi r^2 E_r\left(r\right)
$$

分球殼外、內兩區域代入右邊 $Q_\Omega / \epsilon_0$：

1. **球殼外（$r > R$）**：包住全部電荷 $Q_\Omega = 4\pi R^2\sigma \equiv Q$：
   $$
   4\pi r^2 E_r\left(r\right) = \frac{4\pi R^2\sigma}{\epsilon_0} \implies \vec{E}\left(\vec{r}\right) = \frac{R^2\sigma}{\epsilon_0 r^2}\,\vec{e}_r = \frac{Q}{4\pi\epsilon_0 r^2}\,\vec{e}_r
   $$
   （與所有電荷集中在球心產生的點電荷電場完全一致！）
2. **球殼內（$r < R$）**（[▶ 31:01](https://youtu.be/ithqapjCe1k?t=1861)）：未包住任何電荷，$Q_\Omega = 0$：
   $$
   4\pi r^2 E_r\left(r\right) = 0 \implies \vec{E}\left(\vec{r}\right) = \vec{0}
   $$

這正是第 19 集提過的**球殼定理（Shell Theorem）**！

---

## 4. 例題五：無限長均勻帶電直線（線電荷密度 $\lambda$）

[▶ 35:26](https://youtu.be/ithqapjCe1k?t=2126)

**題目**：一條**無限長**直線（取為 $z$ 軸），上面均勻分布線電荷密度 $\lambda$。求距離直線垂直距離為 $s$ 的空間點 $P$ 處之靜電場 $\vec{E}\left(\vec{r}\right)$。

### Step 1：選圓柱座標並「榨乾」四重對稱性

[▶ 38:05](https://youtu.be/ithqapjCe1k?t=2285)

採三維圓柱座標 $\left(s, \phi, z\right)$，一般電場為 $\vec{E} = E_s\left(s,\phi,z\right)\vec{e}_s + E_\phi\left(s,\phi,z\right)\vec{e}_\phi + E_z\left(s,\phi,z\right)\vec{e}_z$。逐條榨乾對稱性：

1. **沿 $z$ 軸平移不變性**（唯有**無限長**直線才具備！有限長線段不成立）：移動 $z$ 座標情況完全不變 $\implies E_s, E_\phi, E_z$ 皆不為 $z$ 的函數。
2. **繞 $z$ 軸旋轉對稱（圓柱／軸對稱）**：繞 $z$ 軸轉動角度 $\phi$ 情況不變 $\implies$ 三分量皆不為 $\phi$ 的函數。
3. **$+z$ 與 $-z$ 方向地位平等**：電場不可偏心指向 $+z$ 或 $-z \implies E_z = 0$。
4. **逆時針與順時針地位平等**（[▶ 41:49](https://youtu.be/ithqapjCe1k?t=2509)）：假設 $E_\phi > 0$（從 $+z$ 俯看為逆時針），但由 $-z$ 反看即成順時針，違反 $\pm z$ 反轉對稱（不能偏心於順或逆時針）$\implies E_\phi = 0$。

綜合四重對稱性，電場必簡化為：
$$
\vec{E}\left(\vec{r}\right) = E_s\left(s\right)\vec{e}_s
$$
（**課堂小習題** [▶ 42:51](https://youtu.be/ithqapjCe1k?t=2571)：代入圓柱座標旋度公式驗算 $\nabla\times\left[E_s\left(s\right)\vec{e}_s\right] \equiv \vec{0}$！）

### Step 2：選取同軸圓柱體高斯面並求解

[▶ 46:00](https://youtu.be/ithqapjCe1k?t=2760)

取以 $z$ 軸為中軸、半徑為 $s$（使點 $P$ 落在側面上）、長度為 $\ell$ 的同軸圓柱體作為區域 $\Omega$。其封閉表面由三個面構成：
- **左右兩端圓面**：外法線分別為 $-\vec{e}_z$ 與 $+\vec{e}_z$，與 $\vec{E} = E_s\left(s\right)\vec{e}_s$ 正交，內積皆為 $0$，無通量貢獻。
- **側面（腰部）**：外法線為 $+\vec{e}_s$，面積元 $d\vec{A} = s\,d\phi\,dz\,\vec{e}_s$；在側面上 $s$ 為常數，故 $E_s\left(s\right)$ 提出積分號：
  $$
  \oiint_{\text{側面}} \vec{E}\cdot d\vec{A} = E_s\left(s\right)\,s \int_0^{2\pi} d\phi \int_0^\ell dz = 2\pi s \ell\,E_s\left(s\right)
  $$
- 右邊包住總電荷 $Q_\Omega = \lambda\ell$，代入高斯定律：
  $$
  2\pi s \ell\,E_s\left(s\right) = \frac{\lambda\ell}{\epsilon_0} \implies E_s\left(s\right) = \frac{\lambda}{2\pi\epsilon_0 s}
  $$
- **最終結果**：
  $$
  \vec{E}\left(\vec{r}\right) = \frac{\lambda}{2\pi\epsilon_0 s}\,\vec{e}_s
  $$
  與第 22 集例題一（有限長帶電直線取無限長極限）所得結果完全吻合！

老師結尾提醒（[▶ 49:06](https://youtu.be/ithqapjCe1k?t=2946)）：高斯定律積分形式直接求場受限於高度對稱性，看似用處有限，但日後在界面連接條件與導體性質上會發揮巨大威力。

---

## 5. 一頁速查表（本集解題工具）

### 高斯定律求電場標準四步流程

1. **檢查是否具高度對稱性**（球對稱、圓柱對稱、平面對稱），依對稱性選最恰當的座標系（不必迷信直角座標）。
2. **榨乾對稱性論證電場形態**（等價於用 Helmholtz 定理輸入 $\nabla\times\vec{E} = \vec{0}$ 的旋度資訊）：
   - 球對稱（各向同性）$\implies \vec{E} = E_r\left(r\right)\vec{e}_r$；
   - 圓柱對稱（$z$ 平移＋軸旋轉＋$\pm z$ 反轉）$\implies \vec{E} = E_s\left(s\right)\vec{e}_s$。
3. **選取配合對稱性的高斯面**（使每個面上 $\vec{E}$ 要麼與 $d\vec{A}$ 垂直得 $0$，要麼平行且大小為常數可提出積分號）。
4. **令通量 $= Q_\Omega / \epsilon_0$ 直接解出場強，並以極限（或與直接積分法）交叉驗算**。

### 本集確認之四大經典靜電場公式（SI 制）

| 電荷分布 | 靜電場公式 | 備註 |
|---|---|---|
| 均勻帶電圓環（半徑 $r$、線密度 $\lambda$，中軸 $z$ 處） | $\vec{E}\left(z\right) = \dfrac{\lambda r z}{2\epsilon_0\left(r^2 + z^2\right)^{3/2}}\vec{e}_z$ | 例題二修正版（補回 $\cos\theta$） |
| 均勻帶電圓盤（半徑 $R$、面密度 $\sigma$，中軸 $z>0$ 處） | $\vec{E}\left(z\right) = \dfrac{\sigma}{2\epsilon_0}\left(1 - \dfrac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z$ | $R\to\infty$ 得無限大平面 $\dfrac{\sigma}{2\epsilon_0}\vec{e}_z$ |
| 均勻帶電正圓球殼（半徑 $R$、面密度 $\sigma$） | $r > R:\ \dfrac{Q}{4\pi\epsilon_0 r^2}\vec{e}_r$；$r < R:\ \vec{0}$ | 球殼定理（$Q = 4\pi R^2\sigma$） |
| 無限長均勻帶電直線（線密度 $\lambda$，垂距 $s$） | $\vec{E}\left(\vec{r}\right) = \dfrac{\lambda}{2\pi\epsilon_0 s}\,\vec{e}_s$ | 與例題一無限長極限一致 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 高斯定律積分形式與對稱性論證、無限大帶電平面極限 | 第 024 集（8-3 靜電學例題六七八九：含平面對稱高斯盒、球體與重疊挖空球等） |
| 高斯定律的真正大用（無需全域對稱亦可局域使用） | 第 028 集（10-1 界面上的連接條件）、第 029 集（10-2 導體的性質） |

---

## 附：本集一句話總結

> **高斯定律積分形式只提供散度資訊，必須藉由高度對稱性（球對稱、圓柱對稱）榨乾出天然無旋的場形以補齊 Helmholtz 定理所需的旋度資訊，方能乾淨俐落地解出球殼定理與無限長帶電直線電場。**

---

*筆記依據中興大學物理系「電磁學（一）」8-2 錄影逐字稿（whisper large-v3-turbo，50:18）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §2.2.3 整理。*
