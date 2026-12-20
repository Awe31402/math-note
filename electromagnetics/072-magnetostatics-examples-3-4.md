---
course: 電磁學（二）（中興大學物理系）
episode: 72
lecture: 電磁學（二）8-2 靜磁學的例題三四
date: 2021-04-22（YouTube 上傳日）
video: https://youtu.be/1B_d3hfuPlM
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2.2 Example 5.6（p. 226）、Problem 5.11（p. 229）
---

# 第 72 集 · 電磁學（二）8-2：例題二特例、例題三（均勻帶電旋轉圓盤）、例題四（理想螺線管與理論物理近似觀）[▶ 影片](https://youtu.be/1B_d3hfuPlM)

← 上一集：[071（靜磁學的例題一二）](071-magnetostatics-examples-1-2.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[073（靜磁學的例題五六）](073-magnetostatics-examples-5-6.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 72 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 與第 65 集 `55:00` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（48:50，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §5.2.2（SI 單位制）

---

## 本集概要

1. **例題二（圓形迴路對稱軸上磁場）之兩個特例**：檢視 $z = 0$（圓心磁場 $\frac{\mu_0 I}{2a}\vec{e}_z$，將於例題五再遇）與 $\left|z\right| \gg a$（遠場 $\frac{\mu_0 I a^2}{2\left|z\right|^3}\vec{e}_z$；註：第 74 集開頭勘誤更正此處為**真實**磁偶極遠場，非理想磁偶極）。
2. **例題三（均勻帶電等角速旋轉圓盤之對稱軸磁場）**：藉線性疊加將旋轉圓盤分割為無窮多個同心細環，算出單環電流 $dI = \sigma\omega r\,dr$ 後直接套用例題二結果，以「分子加 $z^2$ 減 $z^2$」技巧完成積分並特別留意開根號取正根（$\sqrt{z^2} = \left|z\right|$）以涵蓋負 $z$ 軸。
3. **例題四（有限長與全無限長理想螺線管軸上磁場，Griffiths Problem 5.11）**：
   - 辨析「真實螺線管（單條連續螺旋通路）」與「理想螺線管（無窮多獨立圓環緊密堆疊／均勻面電流圓筒 $K = n I$，後者為台下學生提出並獲講者盛讚）」之物理近似；
   - **方法論插曲**：闡述優秀理論物理學家貴在「能抓主次、做高明近似」，而非迷信繁雜的精確解或盲從電腦程式；
   - 以變數變換 $z_0 - z = a\cot\theta$ 求得有限長軸上磁場 $\frac{\mu_0 n I}{2}\left(\cos\theta_1 - \cos\theta_2\right)\vec{e}_z$，取全無限長極限得 $\mu_0 n I\vec{e}_z$。

---

## 1. 例題二之兩個重要特例

[▶ 00:00](https://youtu.be/1B_d3hfuPlM?t=0) 承第 71 集半徑 $a$、載流 $I$ 之圓形迴路對稱軸磁場 $\vec{B}\left(0, 0, z\right) = \frac{\mu_0 I a^2}{2\left(a^2 + z^2\right)^{3/2}}\vec{e}_z$：
1. **圓心處（$z = 0$）**：$\vec{B}\left(\vec{0}\right) = \frac{\mu_0 I}{2a}\vec{e}_z$（例題五將再次驗證此結果）。
2. **軸上遠場（$\left|z\right| \gg a$）**：$\vec{B}\left(0, 0, z\right) \approx \frac{\mu_0 I a^2}{2\left|z\right|^3}\vec{e}_z$（講者於 [第 74 集](074-magnetostatics-examples-7-8.md) 開頭勘誤提醒：分母須寫 $\left|z\right|^3$ 以適用 $z < 0$，且有界大小之圓環應稱**真實磁偶極**而非理想磁偶極）。

---

## 2. 例題三：均勻帶電旋轉圓盤在對稱軸上的磁場

[▶ 02:09](https://youtu.be/1B_d3hfuPlM?t=129)

### 2.1 題目設定與同心圓環疊加

- 半徑 $R$ 的正圓盤平躺於 $xy$ 平面，均勻帶有面電荷密度 $\sigma$，繞過圓心之對稱軸（$z$ 軸）以等角速率 $\omega$ 旋轉（講者留給學生思考：為何此旋轉產生的面電流必為穩恒電流？因各點電荷密度不隨時間改變）。求對稱軸 $z$ 軸上任一點（含正、負 $z$ 軸）的靜磁場。
- **線性疊加策略** [▶ 04:46](https://youtu.be/1B_d3hfuPlM?t=286)：將圓盤分割為無窮多個半徑 $r$、寬度 $dr$ 的同心細圓環。
- **單一細環的等效線電流 $dI$** [▶ 07:59](https://youtu.be/1B_d3hfuPlM?t=479)：旋轉一週（週期 $T = \frac{2\pi}{\omega}$），該環全部電荷 $dq = \sigma\left(2\pi r\,dr\right)$ 恰好完整流過一圈，故：
  $$dI = \frac{\sigma\left(2\pi r\,dr\right)}{2\pi/\omega} = \sigma\omega r\,dr$$
- 直接套用例題二公式（$a \to r$，$I \to dI$）並對 $r$ 從 $0$ 積分至 $R$：
  $$\vec{B}\left(0, 0, z\right) = \int_0^R \frac{\mu_0\left(\sigma\omega r\,dr\right) r^2}{2\left(r^2 + z^2\right)^{3/2}}\,\vec{e}_z = \frac{\mu_0\sigma\omega}{2}\left[\int_0^R \frac{r^3\,dr}{\left(r^2 + z^2\right)^{3/2}}\right]\vec{e}_z$$

### 2.2 分子「加 $z^2$ 減 $z^2$」積分技巧與 $\left|z\right|$ 細節

[▶ 11:05](https://youtu.be/1B_d3hfuPlM?t=665) 除了分部積分外，更巧的方法是提一個 $r$ 並將 $r^2$ 寫成 $\left(r^2 + z^2\right) - z^2$：

$$\begin{aligned} \int_0^R \frac{r\left[\left(r^2 + z^2\right) - z^2\right]}{\left(r^2 + z^2\right)^{3/2}}\,dr &= \int_0^R \frac{r\,dr}{\sqrt{r^2 + z^2}} - z^2\int_0^R \frac{r\,dr}{\left(r^2 + z^2\right)^{3/2}} \\ &= \left[\sqrt{r^2 + z^2}\right]_0^R + z^2\left[\frac{1}{\sqrt{r^2 + z^2}}\right]_0^R \end{aligned}$$

- **正根提醒（顧及 $z < 0$）** [▶ 13:41](https://youtu.be/1B_d3hfuPlM?t=821)：代入下限 $r = 0$ 時，因開根號取正根而 $z$ 可正可負，**必須寫成 $\sqrt{z^2} = \left|z\right|$**（且 $\frac{z^2}{\left|z\right|} = \left|z\right|$）：
  $$= \left(\sqrt{R^2 + z^2} - \left|z\right|\right) + \left(\frac{z^2}{\sqrt{R^2 + z^2}} - \left|z\right|\right) = \frac{R^2 + 2z^2}{\sqrt{R^2 + z^2}} - 2\left|z\right|$$

故最終結果為：
$$\vec{B}\left(0, 0, z\right) = \frac{\mu_0\sigma\omega}{2}\left(\frac{R^2 + 2z^2}{\sqrt{R^2 + z^2}} - 2\left|z\right|\right)\vec{e}_z$$

---

## 3. 例題四：理想螺線管的中軸磁場（Griffiths Problem 5.11）

[▶ 17:30](https://youtu.be/1B_d3hfuPlM?t=1050) 對應 Griffiths 4th Ed. **Problem 5.11**（p. 229）。

### 3.1 真實螺線管 vs. 理想螺線管（物理近似觀）

- **真實螺線管**：由單一條長導線繞成螺旋線構成，具螺距且為單一連續通路。
- **理想螺線管**：由無窮多個半徑皆為 $a$ 的獨立正圓形封閉迴路緊密疊成圓筒（相鄰圓環並不相通，現實中不存在，類似理想氣體），用來近似纏繞極緊密（螺距極小）的真實螺線管。
- **台下學生補充的更佳觀點** [▶ 45:12](https://youtu.be/1B_d3hfuPlM?t=2712)：與其用單位長度匝數 $n$，直接將理想螺線管視為表面帶有均勻**面電流 $K = n I$** 的空心圓筒（微段電流 $dI = K\,dz = n I\,dz$）更加簡潔直觀，獲講者當場高度肯定！
- **方法論插曲：何謂好的理論物理學家？** [▶ 23:16](https://youtu.be/1B_d3hfuPlM?t=1396)
  - 好的理論物理學家不是宣稱什麼都能做精確計算的人，而是具備深刻物理洞見、能分辨主次效應並做出**高明物理與數學近似**的人（先做第零階主效應近似建立物理圖像，再逐階計入泰勒展開高階修正）；
  - 真實系統往往複雜到精確解反而掩蓋物理；即便用電腦數值模擬，仍須警惕長程式與套裝軟體的潛在錯誤、避免養成不思考的惰性，並將輸出數字轉化回物理理解。

### 3.2 有限長與全無限長理想螺線管之軸上磁場

[▶ 30:35](https://youtu.be/1B_d3hfuPlM?t=1835) 設理想螺線管半徑為 $a$、單位長度 $n$ 匝、每匝電流 $I$，軸線沿 $z$ 軸由 $z_1$ 延伸至 $z_2$，場點位於軸上 $z_0$：

1. 位於 $z$ 處、厚度 $dz$ 的微圓筒區段內共含 $n\,dz$ 匝，等效電流 $dI = n I\,dz$；該段至場點的軸向距離為 $z_0 - z$。套用例題二並積分：
   $$\vec{B}\left(0, 0, z_0\right) = \frac{\mu_0 n I a^2}{2}\left\{\int_{z_1}^{z_2} \frac{dz}{\left[a^2 + \left(z_0 - z\right)^2\right]^{3/2}}\right\}\vec{e}_z$$
2. **變數變換** [▶ 38:09](https://youtu.be/1B_d3hfuPlM?t=2289)：令 $z_0 - z = a\cot\theta$（其中 $\theta$ 為由場點 $z_0$ 望向位置 $z$ 處管壁與 $+z$ 軸之夾角），則 $-dz = -a\csc^2\theta\,d\theta \implies dz = a\csc^2\theta\,d\theta$，分母化為 $a^3\csc^3\theta$：
   $$\vec{B}\left(0, 0, z_0\right) = \frac{\mu_0 n I a^2}{2}\left(\int_{\theta_1}^{\theta_2} \frac{a\csc^2\theta\,d\theta}{a^3\csc^3\theta}\right)\vec{e}_z = \frac{\mu_0 n I}{2}\left(\int_{\theta_1}^{\theta_2} \sin\theta\,d\theta\right)\vec{e}_z = \frac{\mu_0 n I}{2}\left(\cos\theta_1 - \cos\theta_2\right)\vec{e}_z$$
3. **全無限長極限**（$z_1 \to -\infty \implies \theta_1 \to 0$；$z_2 \to +\infty \implies \theta_2 \to \pi$）[▶ 43:10](https://youtu.be/1B_d3hfuPlM?t=2590)：
   $$\vec{B}\left(0, 0, z_0\right) = \frac{\mu_0 n I}{2}\left(\cos 0 - \cos\pi\right)\vec{e}_z = \mu_0 n I \vec{e}_z$$
   （畢奧—沙伐法不易求離軸處磁場；全空間內外磁場將於後續以安培定律積分形式求解。）

---

## 本集重點小結

| 主題 | 核心公式 / 結論 | 關鍵要點 |
| :--- | :--- | :--- |
| 例題三（旋轉帶電圓盤） | $\vec{B}\left(0, 0, z\right) = \frac{\mu_0\sigma\omega}{2}\left(\frac{R^2 + 2z^2}{\sqrt{R^2 + z^2}} - 2\left|z\right|\right)\vec{e}_z$ | $dI = \sigma\omega r\,dr$；下限 $r=0$ 務必寫 $\left|z\right|$ 以適用 $z < 0$ |
| 例題四（理想螺線管） | 有限長 $\frac{\mu_0 n I}{2}\left(\cos\theta_1 - \cos\theta_2\right)\vec{e}_z$；全無限長 $\mu_0 n I\vec{e}_z$ | 可視為均勻面電流圓筒 $K = n I$；變數變換 $z_0 - z = a\cot\theta$ |
| 理論物理近似觀 | 辨別主次、逐階近似勝過盲目追求繁雜精確解 | 並須善用大腦詮釋數值結果、勿迷信程式 |
