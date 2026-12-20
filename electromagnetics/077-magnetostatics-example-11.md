---
course: 電磁學（二）（中興大學物理系）
episode: 77
lecture: 電磁學（二）10-1 靜磁學的例題十一
date: 2021-05-07（YouTube 上傳日）
video: https://youtu.be/cmbaSTkmFVw
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3 Example 5.10（pp. 238–239）、§5.4.1 Examples 5.11–5.12（pp. 245–247）
---

# 第 77 集 · 電磁學（二）10-1：例題九、十補講與勘誤，以及例題十一（均勻帶電旋轉球殼磁向量勢積分）[▶ 影片](https://youtu.be/cmbaSTkmFVw)

← 上一集：[076（靜磁學的例題九十）](076-magnetostatics-examples-9-10.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[078（靜磁學的鐵三角關係式）](078-magnetostatics-triangle-and-uniqueness.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 77 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:01:08，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.3.3–§5.4.1（SI 單位制）

---

## 本集概要

1. **例題九（甜甜圈螺線管）補講與勘誤**：嚴謹補足為何 $B_\phi$ 僅為 $\left(s, z\right)$ 的函數而與 $\phi$ 無關（最好直接於一開始即由軸對稱論證）；更正第 76 集兩處瑕疵：（一）不可將非定常向量 $\vec{e}_\phi$ 寫出安培積分外，須先內積 $\vec{e}_\phi\cdot\vec{e}_\phi = 1$；（二）第 76 集 27:30–28:00 第五圈安培迴路誤將 $B_\phi$ 寫成 $B_z$。
2. **例題十（全無限長理想螺線管之磁向量勢，Griffiths Example 5.12）補講**：重新清楚示範藉「技術性選取 $\nabla\cdot\vec{A} = 0$」與虛擬均勻圓柱體電流問題建立數學形式對應（$\vec{A} \leftrightarrow \vec{B}_{\text{虛}}$、$\vec{B} \leftrightarrow \mu_0\vec{J}$），導得管內 $\vec{A} = \frac{\mu_0 n I}{2}s\,\vec{e}_\phi$、管外 $\vec{A} = \frac{\mu_0 n I a^2}{2s}\,\vec{e}_\phi$，並留習題驗證 $\nabla\cdot\vec{A} = 0$。
3. **例題十一前半（均勻帶電旋轉球殼之磁向量勢，Griffiths Example 5.11）**：以 $\vec{K} = \sigma\left(\vec{\omega}\times\vec{r}'\right)$ 建立有限面電流分佈（故亥姆霍茲體／面積分式完全合法！）；運用關鍵「後見之明」將 $+z$ 軸選沿**場點 $\vec{r}$ 方向**、使 $\vec{\omega}$ 落於 $xz$ 平面（夾角 $\psi$）；先積 $\phi'$ 一次消去四項中的三項，再以 $x = \cos\theta'$ 配合分子湊項完成積分並保留關鍵正根 $\left|r - R\right|$（內外分論與 $\vec{B} = \nabla\times\vec{A}$ 留待第 78 集收尾）。

---

## 1. 例題九與例題十之補講與勘誤

### 1.1 例題九（甜甜圈螺線管）補充與勘誤

[▶ 00:00](https://youtu.be/cmbaSTkmFVw?t=0)

1. **為何 $B_\phi$ 只依賴 $\left(s, z\right)$、與 $\phi$ 無關？**
   沿同一高度 $z$、同一距軸距離 $s = \sqrt{x^2 + y^2}$ 的水平圓周任選不同場點，各自旋轉 $x$ 軸使場點落於 $xz$ 平面，由軸對稱性知各點之畢奧—沙伐積分定量上完全相同，故得 $\vec{B}\left(\vec{r}\right) = B_\phi\left(s, z\right)\vec{e}_\phi$（更簡潔作法係於題目一開始即直接由軸對稱論證與 $\phi$ 無關）。代入圓柱座標散度式立得 $\nabla\cdot\vec{B} = 0$，補齊散度資訊。
2. **兩處板書勘誤** [▶ 08:15](https://youtu.be/cmbaSTkmFVw?t=495)：
   - 計算圓形安培迴路（固定 $s$ 與 $z$）線積分時，$\vec{e}_\phi$ 方向隨角度變動**不可提出積分外**，必須先在被積函數中作內積 $\vec{e}_\phi\cdot\vec{e}_\phi = 1$，再將常數 $s\,B_\phi\left(s, z\right)$ 提出積分得 $2\pi s B_\phi\left(s, z\right)$；
   - 第 76 集（教學影片 9-3，27:30–28:00）計算第五個安培迴路時，等號左側誤將 $B_\phi$ 寫成 $B_z$，應更正為 $B_\phi$。

### 1.2 例題十（全無限長理想螺線管之磁向量勢）補講

[▶ 10:40](https://youtu.be/cmbaSTkmFVw?t=640) 對應 Griffiths 4th Ed. **Example 5.12**（p. 247）。因全無限長螺線管之電流延伸至無窮遠，無法直接套用 $\frac{\mu_0}{4\pi}\int\frac{\vec{J}}{\mathscr{r}}\,d^3 r'$；改基於技術考量刻意挑選滿足 **$\nabla\cdot\vec{A} = 0$** 的向量勢，與靜磁方程建立精確數學形式對應：

$$\begin{cases} \nabla\times\vec{A} = \vec{B} \\ \nabla\cdot\vec{A} = 0 \end{cases} \quad \Longleftrightarrow \quad \begin{cases} \nabla\times\vec{B}_{\text{虛}} = \mu_0\vec{J} \\ \nabla\cdot\vec{B}_{\text{虛}} = 0 \end{cases} \qquad \left(\vec{A} \leftrightarrow \vec{B}_{\text{虛}},\;\; \vec{B} \leftrightarrow \mu_0\vec{J}\right)$$

1. **解虛擬對照問題**：半徑 $a$ 的無限長圓柱內通有均勻軸向體電流 $\vec{J} = J\vec{e}_z$（$s < a$），管外 $\vec{J} = \vec{0}$（$s > a$）。由對稱性、畢奧—沙伐定律與圓形安培迴路求得：
   $$\vec{B}_{\text{虛}}\left(\vec{r}\right) = \begin{cases} \dfrac{\mu_0 J \left(\pi s^2\right)}{2\pi s}\vec{e}_\phi = \dfrac{\mu_0 J s}{2}\vec{e}_\phi, & s < a \\[8pt] \dfrac{\mu_0 J \left(\pi a^2\right)}{2\pi s}\vec{e}_\phi = \dfrac{\mu_0 J a^2}{2s}\vec{e}_\phi, & s > a \end{cases}$$
2. **翻譯回磁向量勢 $\vec{A}$**：將 $\vec{B}_{\text{虛}} \to \vec{A}$、$\mu_0 J \to B = \mu_0 n I$，立得：
   $$\vec{A}\left(\vec{r}\right) = \begin{cases} \dfrac{\mu_0 n I}{2} s\,\vec{e}_\phi, & s < a \\[8pt] \dfrac{\mu_0 n I a^2}{2s}\,\vec{e}_\phi, & s > a \end{cases}$$
3. **課後練習** [▶ 18:16](https://youtu.be/cmbaSTkmFVw?t=1096)：先從幾何圖像感受純繞軸打轉且不隨 $\phi$ 變化的向量場無聚散成分，再套用圓柱座標散度公式直接驗證 $\nabla\cdot\vec{A} = 0$。

---

## 2. 例題十一（前半）：均勻帶電旋轉正圓球殼之磁向量勢

[▶ 20:04](https://youtu.be/cmbaSTkmFVw?t=1204) 對應 Griffiths 4th Ed. **Example 5.11**（pp. 245–247，Figs. 5.45–5.46），為第五章靜磁學的最後一道壓軸例題。

### 2.1 物理設定與面電流密度 $\vec{K}$

- 半徑為 $R$ 的正圓球殼，表面均勻分布面電荷密度 $\sigma$（總電量 $4\pi R^2\sigma$，可正可負），繞通過球心之轉軸以等角速度 $\vec{\omega}$ 旋轉（思考題：為何轉出的面電流必為穩恒電流？）。
- 求空間中任一點的磁向量勢 $\vec{A}\left(\vec{r}\right)$，再取旋度求靜磁場 $\vec{B}\left(\vec{r}\right)$。
- 球殼表面任一源點 $\vec{r}'$（$\left|\vec{r}'\right| = R$）之瞬時線速度大小為 $\omega\left(R\sin\alpha\right)$、方向沿球座標／圓柱座標共通之方位角方向 $\vec{e}_\phi$，恰好為 $\vec{v} = \vec{\omega}\times\vec{r}'$，故面電流密度為：
  $$\vec{K}\left(\vec{r}'\right) = \sigma\vec{v} = \sigma\left(\vec{\omega}\times\vec{r}'\right)$$

### 2.2 關鍵「後見之明」座標系與積分式建立

[▶ 27:31](https://youtu.be/cmbaSTkmFVw?t=1651)

- **為何可直接用積分式？** 面電流分布於**有限區域**（半徑 $R$ 的球面），故遠場快速衰減條件成立、亥姆霍茲定理適用，且此式給出之 $\vec{A}$ 自動滿足 $\nabla\cdot\vec{A} = 0$：
  $$\vec{A}\left(\vec{r}\right) = \frac{\mu_0}{4\pi}\oint_{\text{球面}} \frac{\vec{K}\left(\vec{r}'\right)}{\left|\vec{r} - \vec{r}'\right|}\,da' = \frac{\mu_0\sigma}{4\pi}\oint_{\text{球面}} \frac{\vec{\omega}\times\vec{r}'}{\left|\vec{r} - \vec{r}'\right|}\,da'$$
- **巧妙選軸（簡化代數）**：原點置於球心，**將 $+z$ 軸選在場點 $\vec{r}$ 的方向**（而非沿 $\vec{\omega}$！），再選 $+x$ 軸使角速度向量 $\vec{\omega}$ 落於 **$xz$ 平面**內（設 $\vec{\omega}$ 與 $+z$ 軸夾角為 $\psi$）：
  $$\vec{\omega} = \omega\sin\psi\,\vec{e}_x + \omega\cos\psi\,\vec{e}_z$$
  $$\vec{r}' = R\sin\theta'\cos\phi'\,\vec{e}_x + R\sin\theta'\sin\phi'\,\vec{e}_y + R\cos\theta'\,\vec{e}_z$$
  $$da' = R^2\sin\theta'\,d\theta'\,d\phi', \qquad \left|\vec{r} - \vec{r}'\right| = \sqrt{r^2 + R^2 - 2rR\cos\theta'}$$

### 2.3 先積 $\phi'$ 一次消去三項

[▶ 42:39](https://youtu.be/cmbaSTkmFVw?t=2559) 展開外積 $\vec{\omega}\times\vec{r}'$：
$$\vec{\omega}\times\vec{r}' = R\omega\left[-\cos\psi\sin\theta'\sin\phi'\,\vec{e}_x + \left(\cos\psi\sin\theta'\cos\phi' - \sin\psi\cos\theta'\right)\vec{e}_y + \sin\psi\sin\theta'\sin\phi'\,\vec{e}_z\right]$$

因分母 $\sqrt{r^2 + R^2 - 2rR\cos\theta'}$ 與 $\phi'$ 完全無關，且 $\vec{e}_x, \vec{e}_y, \vec{e}_z$ 與 $\psi$ 在積分過程中皆為常數，先對 $\phi'$ 由 $0$ 積至 $2\pi$：
- 凡含 $\sin\phi'$ 或 $\cos\phi'$ 之三項積分皆精確為零；
- 唯有 $-\sin\psi\cos\theta'\,\vec{e}_y$ 項存活（貢獻常數因子 $2\pi$；講者於 [▶ 53:46](https://youtu.be/cmbaSTkmFVw?t=3226) 獲學生提醒補回漏寫的 $\sin\psi$）：
$$\vec{A}\left(\vec{r}\right) = -\frac{\mu_0\sigma\omega R^3\sin\psi}{2}\left(\int_0^\pi \frac{\cos\theta'\sin\theta'\,d\theta'}{\sqrt{r^2 + R^2 - 2rR\cos\theta'}}\right)\vec{e}_y$$

### 2.4 變數變換 $x = \cos\theta'$ 與分子湊項積分

[▶ 49:24](https://youtu.be/cmbaSTkmFVw?t=2964) 令 $x \equiv \cos\theta'$（$\sin\theta'\,d\theta' = -dx$，積分區間化為 $x \in \left[-1, +1\right]$）：
$$I \equiv \int_{-1}^{+1} \frac{x\,dx}{\sqrt{r^2 + R^2 - 2rRx}}$$

於分子湊出分母根號內的一次式 $x = -\frac{1}{2rR}\left[\left(r^2 + R^2 - 2rRx\right) - \left(r^2 + R^2\right)\right]$ 拆成兩項可積函數，積出反導函數並先提出公因式 $\sqrt{r^2 + R^2 - 2rRx}$ 合併化簡（對應 Griffiths p. 246）：
$$I = \left[-\frac{r^2 + R^2 + rRx}{3r^2 R^2}\sqrt{r^2 + R^2 - 2rRx}\right]_{-1}^{+1}$$

代入上下限 $x = +1$ 與 $x = -1$ [▶ 58:40](https://youtu.be/cmbaSTkmFVw?t=3520)：
- $x = +1$ 時根號內為完全平方 $\left(r - R\right)^2$，因尚未指定場點在球外（$r > R$）或球內（$r < R$），開根號取正根**務必保留絕對值 $\left|r - R\right|$**！
- $x = -1$ 時根號內為 $\left(r + R\right)^2$，直接得 $r + R$。

故：
$$I = -\frac{1}{3r^2 R^2}\left[\left(r^2 + R^2 + rR\right)\left|r - R\right| - \left(r^2 + R^2 - rR\right)\left(r + R\right)\right]$$

（區分球外 $r > R$ 與球內 $r < R$ 化簡出最終 $\vec{A}\left(\vec{r}\right)$、轉回以 $\vec{\omega}$ 為 $+z$ 軸的自然座標系並計算 $\vec{B} = \nabla\times\vec{A}$，將於 [第 78 集](078-magnetostatics-triangle-and-uniqueness.md) 完成！）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 例題九、十補講 | 螺線管 $\vec{A} = \frac{\mu_0 n I}{2}s\,\vec{e}_\phi$（內）、$\frac{\mu_0 n I a^2}{2s}\,\vec{e}_\phi$（外） | 藉 $\nabla\cdot\vec{A}=0$ 與均勻圓柱體電流建立數學同構；勿將非定常 $\vec{e}_\phi$ 提出積分外 |
| 例題十一（旋轉帶電球殼） | $\vec{K} = \sigma\left(\vec{\omega}\times\vec{r}'\right)$；選 $+z \parallel \vec{r}$、$\vec{\omega}$ 在 $xz$ 平面 | 先積 $\phi'$ 一次消去三項；$x = \cos\theta'$ 積分保留關鍵正根 $\left|r - R\right|$ |
