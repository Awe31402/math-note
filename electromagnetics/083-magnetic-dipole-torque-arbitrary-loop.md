---
course: 電磁學（二）（中興大學物理系）
episode: 83
lecture: 電磁學（二）12-1(前半) 磁偶極在外加均勻靜磁場中的受力矩
date: 2021-05-20（YouTube 上傳日）
video: https://youtu.be/9TYmYTqIPqc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.2 Eq. (6.1)（pp. 266–267）、Problem 6.2（p. 270）
---

# 第 83 集 · 電磁學（二）12-1(前半)：長方形迴路圖標記勘誤與任意三維封閉載流迴路在均勻靜磁場中之受力矩 $\vec{\tau} = \vec{m}\times\vec{B}$ [▶ 影片](https://youtu.be/9TYmYTqIPqc)

← 上一集：[082（磁偶極在外加均勻靜磁場中之受力和受力矩）](082-magnetic-dipole-force-and-torque.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[084（磁偶極在外加非均勻靜磁場中的受力）](084-magnetic-dipole-force-nonuniform-field.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 83 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（21:20，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §6.1.2、Problem 6.2（SI 單位制）

---

## 本集概要

1. **勘誤修正（第 82 集長方形迴路圖示標記）**：更正第 82 集（11-3，39:40–45:00）兩張圖中四段邊編號（第 1–4 段）與邊長 $a, b$ 標反之處（圖下方所寫之數學推導式皆已正確，貢獻繞 $x$ 軸力矩者為第 2、4 段）。
2. **任意形狀三維封閉載流迴路在均勻靜磁場中的受力矩（Griffiths Problem 6.2）**：
   - 推廣至形狀任意且未必共面的三維封閉迴路 $L$：由 $\vec{\tau} = I\oint_L \vec{r}\times\left(d\vec{r}\times\vec{B}\right)$ 出發；
   - 運用三重外積雅可比恆等式（Jacobi identity）與均勻場下的全微分技巧 $d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right]$，消去封閉迴路上的全微分項，化簡為 $\vec{\tau} = \left[\frac{I}{2}\oint_L \left(\vec{r}\times d\vec{r}\right)\right]\times\vec{B}$；
   - 藉原點至迴路各點連線張成之錐面 $S$（每個極窄三角形微面元恰為 $d\vec{a} = \frac{1}{2}\left(\vec{r}\times d\vec{r}\right)$）嚴格證得 $\frac{I}{2}\oint_L \left(\vec{r}\times d\vec{r}\right) = I\int_S d\vec{a} = \vec{m}$；
   - 結合第 81 集之「曲面無關性定理」證實 $\vec{\tau} = \vec{m}\times\vec{B}$ **與原點（力臂基準點）之選取完全無關**，對真實與理想磁偶極皆成立。

---

## 1. 勘誤修正（第 82 集長方形迴路圖示）

[▶ 00:00](https://youtu.be/9TYmYTqIPqc?t=0) 講者先修正第 82 集（教學影片 11-3，約 39:40–45:00）計算長方形載流迴路在均勻靜磁場中受力矩時的兩張示意圖標記（下方公式本身無誤）：
- 四段邊的正確編號使繞 $x$ 軸轉動有貢獻者為第 2 段與第 4 段；
- 兩張圖中邊長 $a$ 與 $b$ 先前標反，須互換更正（特別是在 $yz$ 側視圖中可見之斜邊長應為 $a$，對應 Griffiths Fig. 6.2）。

---

## 2. 任意形狀三維封閉載流迴路的受力矩（Griffiths Problem 6.2）

[▶ 03:03](https://youtu.be/9TYmYTqIPqc?t=183) 對應 Griffiths 4th Ed. **Problem 6.2**（p. 270）。考慮任意形狀、可在三維空間中彎繞（不限共面）的封閉迴路 $L$，通有穩恒電流 $I$（$L$ 與 $d\vec{r}$ 方向同電流方向），置於外加均勻靜磁場 $\vec{B}$ 中。

### 2.1 力矩積分式與原點相依性思考題

選定任一原點 $O$ 作為力臂 $\vec{r}$ 的基準點，將迴路細分為無窮多微段 $d\vec{r}$（每段受力 $d\vec{F} = I\,d\vec{r}\times\vec{B}$），總力矩為：
$$\vec{\tau} = I \oint_L \vec{r} \times \left(d\vec{r} \times \vec{B}\right)$$

> **課堂思考題** [▶ 05:37](https://youtu.be/9TYmYTqIPqc?t=337)：力臂 $\vec{r}$ 取決於原點位置，若平移原點，力矩表達式及最終結果 $\vec{\tau} = \vec{m}\times\vec{B}$ 會不會改變？（答案見 §2.3：因淨力 $\vec{F} = \vec{0}$，力矩完全與原點無關！）

### 2.2 三重外積恆等式與全微分消去

[▶ 06:37](https://youtu.be/9TYmYTqIPqc?t=397)

1. **向量三重外積循環恆等式（Jacobi identity）**：對任意三向量 $\vec{F}, \vec{G}, \vec{H}$，展開六項兩兩相消恆有：
   $$\vec{F}\times\left(\vec{G}\times\vec{H}\right) + \vec{G}\times\left(\vec{H}\times\vec{F}\right) + \vec{H}\times\left(\vec{F}\times\vec{G}\right) = \vec{0}$$
   代入 $\vec{F} = \vec{r}$、$\vec{G} = d\vec{r}$、$\vec{H} = \vec{B}$，並調換外積順序吸收負號：
   $$\vec{r}\times\left(d\vec{r}\times\vec{B}\right) = d\vec{r}\times\left(\vec{r}\times\vec{B}\right) + \left(\vec{r}\times d\vec{r}\right)\times\vec{B} \tag{1}$$

2. **均勻磁場下的全微分技巧（$d\vec{B} = \vec{0}$）** [▶ 08:14](https://youtu.be/9TYmYTqIPqc?t=494)：
   計算 $\vec{r}\times\left(\vec{r}\times\vec{B}\right)$ 的全微分，因外加靜磁場均勻（與空間座標無關），含 $d\vec{B}$ 之第三項為零：
   $$d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right] = d\vec{r}\times\left(\vec{r}\times\vec{B}\right) + \vec{r}\times\left(d\vec{r}\times\vec{B}\right)$$
   移項得 $d\vec{r}\times\left(\vec{r}\times\vec{B}\right) = d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right] - \vec{r}\times\left(d\vec{r}\times\vec{B}\right)$，代回式 (1) 並合併同類項：
   $$2\,\vec{r}\times\left(d\vec{r}\times\vec{B}\right) = d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right] + \left(\vec{r}\times d\vec{r}\right)\times\vec{B}$$
   $$\implies \vec{r}\times\left(d\vec{r}\times\vec{B}\right) = \frac{1}{2}\,d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right] + \frac{1}{2}\left(\vec{r}\times d\vec{r}\right)\times\vec{B}$$

3. **沿封閉迴路積分（全微分歸零）** [▶ 10:17](https://youtu.be/9TYmYTqIPqc?t=617)：
   因封閉迴路起點與終點重合（上限 $=$ 下限），全微分項積分嚴格為零：$\oint_L d\left[\vec{r}\times\left(\vec{r}\times\vec{B}\right)\right] = \vec{0}$。又因 $\vec{B}$ 均勻可提出積分外，得：
   $$\vec{\tau} = \left[\frac{I}{2}\oint_L \left(\vec{r}\times d\vec{r}\right)\right] \times \vec{B}$$

### 2.3 幾何證明 $\frac{1}{2}\oint_L \left(\vec{r}\times d\vec{r}\right) = \int_S d\vec{a}$ 與原點無關性

[▶ 12:58](https://youtu.be/9TYmYTqIPqc?t=778)
- 由原點 $O$ 向封閉迴路 $L$ 上的每一個點連出直線段，所有無窮多條射線構成一張頂點在 $O$、邊界恰好為 $\partial S = L$ 的錐狀曲面 $S$。
- 相鄰兩條射線 $\vec{r}$ 與 $\vec{r} + d\vec{r}$ 連同底邊 $d\vec{r}$ 圍成一個底邊無窮短的狹長三角形，其**有向微面元**（大小為 $\frac{1}{2}\left|\vec{r}\times d\vec{r}\right|$，方向與 $L$ 符合右手定則）恰好為：
  $$d\vec{a} = \frac{1}{2}\left(\vec{r} \times d\vec{r}\right)$$
- 繞迴路積分求和即得曲面 $S$ 的向量面積分 $\int_S d\vec{a}$，乘以 $I$ 正是第 81 集定義的磁偶極矩 $\vec{m} = I\int_S d\vec{a}$！故證得：
  $$\vec{\tau} = \vec{m} \times \vec{B}$$
- **原點無關性確認** [▶ 19:09](https://youtu.be/9TYmYTqIPqc?t=1149)：若將原點平移至另一點 $O'$，只是換成另一張仍以同一迴路 $L$ 為邊界的錐面 $S'$；依第 81 集證畢之曲面無關性定理，$\int_{S'} d\vec{a} = \int_S d\vec{a}$，故 $\vec{m}$ 與 $\vec{\tau} = \vec{m}\times\vec{B}$ 完全與原點選取無關！

### 2.4 均勻外加靜磁場中之總結

[▶ 20:15](https://youtu.be/9TYmYTqIPqc?t=1215) 無論是有限大、形狀任意的**真實磁偶極**，抑或取極限後的**理想磁偶極**，在外加均勻靜磁場 $\vec{B}$ 中一律滿足：
$$\vec{F} = \vec{0}, \qquad \vec{\tau} = \vec{m} \times \vec{B}$$
（下一集第 84 集將討論小磁偶極在**非均勻**外加靜磁場中的受力！）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 第 82 集勘誤 | 長方形迴路四段編號與邊長 $a, b$ 更正 | 數學推導式皆已正確，僅兩圖標記顛倒 |
| 任意三維迴路力矩 | $\vec{\tau} = \left[\frac{I}{2}\oint_L \left(\vec{r}\times d\vec{r}\right)\right]\times\vec{B} = \vec{m}\times\vec{B}$ | 雅可比恆等式＋全微分歸零＋錐面三角形 $d\vec{a} = \frac{1}{2}\vec{r}\times d\vec{r}$ |
| 原點無關性 | 換原點僅換共邊界 $L$ 之錐面 $S'$，$\int_{S'} d\vec{a} = \int_S d\vec{a}$ | 對任意真實與理想磁偶極皆成立，$\vec{F} = \vec{0}$ 且 $\vec{\tau} = \vec{m}\times\vec{B}$ |
