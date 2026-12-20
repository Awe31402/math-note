---
course: 電磁學（二）（中興大學物理系）
episode: 86
lecture: 電磁學（二）12-3(前半) 磁化物質所產生的磁向量勢
date: 2021-05-20（依同日 12-3 後半推測，原片已無法存取）
video: https://youtu.be/Uw0cm1Z-0rI
notes: ⚠️ 原 YouTube 影片無法觀看（This video is not available），本篇改依課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.2.1（pp. 274–275，Eqs. 6.10–6.15）與第 87 集開頭回顧補記推論
---

# 第 86 集 · 電磁學（二）12-3(前半)：磁化物質所產生的磁向量勢與磁化電流 $\vec{J}_M, \vec{K}_M$ [▶ 原連結（目前無法觀看）](https://youtu.be/Uw0cm1Z-0rI)

← 上一集：[085（反磁現象）](085-diamagnetism.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[087（磁化電流的物理來源）](087-physical-origin-of-bound-currents.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 86 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源狀態**：⚠️ **待確認（1 項）** — 原播放清單第 86 集影片（`Uw0cm1Z-0rI`，原長 15:18）於 YouTube 顯示 `This video is not available`，無法下載音訊或取得逐字稿。若日後找到備份影片或講義，應補齊實際課堂口述與時間戳。

---

## 本集內容推論補記（非逐字稿）

> 以下**不是逐字稿內容**，是依課本 Griffiths 4th Ed. §6.2.1（pp. 274–275，Eqs. 6.10–6.15）以及下一集 [第 87 集（12-3 後半）](087-physical-origin-of-bound-currents.md) 開頭講者對「上一個黑板」之明確回顧所推論整理的推導脈絡。課堂記號依第 87 集確認採用角標 $M$（代表 *Magnetized*）：**磁化體電流密度 $\vec{J}_M$** 與**磁化面電流密度 $\vec{K}_M$**（對應課本之 $\vec{J}_b, \vec{K}_b$）。

### 1. 磁化強度向量 $\vec{M}$ 與磁化物質的磁向量勢

設一塊佔據空間區域 $\Omega$（邊界曲面為 $\partial\Omega$）的絕緣介質被磁化，其單位體積內的磁偶極矩定義為**磁化強度向量（magnetization）** $\vec{M}\left(\vec{r}'\right)$（類比第四章的極化強度向量 $\vec{P}$）。

每個微體積元 $d^3 r'$ 帶有磁偶極矩 $d\vec{m} = \vec{M}\left(\vec{r}'\right)\,d^3 r'$。套用第 81 集推得之磁偶極向量勢並對整塊磁化物質積分疊加：

$$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega} \frac{\vec{M}\left(\vec{r}'\right) \times \vec{e}_{\mathscr{r}}}{\mathscr{r}^2}\,d^3 r'$$

其中 $\vec{\mathscr{r}} = \vec{r} - \vec{r}'$，$\mathscr{r} = \left|\vec{r} - \vec{r}'\right|$。

### 2. 分部積分分離出磁化體電流 $\vec{J}_M$ 與磁化面電流 $\vec{K}_M$

利用恆等式 $\nabla'\left(\frac{1}{\mathscr{r}}\right) = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$，改寫被積函數：

$$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega} \vec{M}\left(\vec{r}'\right) \times \left[\nabla'\left(\frac{1}{\mathscr{r}}\right)\right] d^3 r'$$

套用旋度乘積法則 $\nabla'\times\left(\frac{\vec{M}}{\mathscr{r}}\right) = \frac{1}{\mathscr{r}}\left(\nabla'\times\vec{M}\right) - \vec{M}\times\nabla'\left(\frac{1}{\mathscr{r}}\right)$，移項代入積分得：

$$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega} \frac{\nabla'\times\vec{M}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' - \frac{\mu_0}{4\pi}\int_{\Omega} \nabla'\times\left[\frac{\vec{M}\left(\vec{r}'\right)}{\mathscr{r}}\right] d^3 r'$$

對第二項套用向量積分恆等式 $\int_{\Omega} \left(\nabla'\times\vec{F}\right) d^3 r' = -\oint_{\partial\Omega} \vec{F}\times d\vec{a}'$（Griffiths Problem 1.61(b)，其中 $d\vec{a}' = \vec{n}'\,da'$，$\vec{n}'$ 為外法線單位向量），負負得正化為邊界面積分：

$$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega} \frac{\nabla'\times\vec{M}\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \frac{\mu_0}{4\pi}\oint_{\partial\Omega} \frac{\vec{M}\left(\vec{r}'\right) \times \vec{n}'}{\mathscr{r}}\,da'$$

### 3. 定義磁化體電流密度 $\vec{J}_M$ 與磁化面電流密度 $\vec{K}_M$

對比靜磁學理論基礎第五種說法（$\vec{A} = \frac{\mu_0}{4\pi}\int \frac{\vec{J}}{\mathscr{r}}\,d^3 r' + \frac{\mu_0}{4\pi}\oint \frac{\vec{K}}{\mathscr{r}}\,da'$），在數學形式上，此磁化物質所產生的磁向量勢（進而磁場）完全等效於以下兩種電流之共同貢獻：

$$\vec{J}_M \equiv \nabla \times \vec{M} \quad \text{（磁化體電流密度，位於介質內部 }\Omega\text{）}$$
$$\vec{K}_M \equiv \vec{M} \times \vec{n} \quad \text{（磁化面電流密度，位於介質表面 }\partial\Omega\text{）}$$

即：
$$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\int_{\Omega} \frac{\vec{J}_M\left(\vec{r}'\right)}{\mathscr{r}}\,d^3 r' + \frac{\mu_0}{4\pi}\oint_{\partial\Omega} \frac{\vec{K}_M\left(\vec{r}'\right)}{\mathscr{r}}\,da'$$

（接著在下一集 [第 87 集](087-physical-origin-of-bound-currents.md)，講者正式說明 $\vec{K}_M$ 與 $\vec{J}_M$ 不僅僅是數學模型，而在物理上實有其事！）

---

## ⚠️ 待確認清單

1. **原影片無法存取**：第 86 集原 YouTube 影片（`https://youtu.be/Uw0cm1Z-0rI`）目前顯示 `This video is not available`，無法取得逐字稿；上述推導係依 Griffiths §6.2.1 與第 87 集開頭回顧補記，講者於本集實際口頭補充、例題或板書細節待確認。
