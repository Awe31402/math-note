---
course: 電磁學（三）
episode: 137
lecture: 13-1 共振腔的能量損耗
date: 2021-12-30
video: https://www.youtube.com/watch?v=x3NZwPDIYqY
notes: 137-energy-loss-in-resonant-cavities.md
---

← 上一集：[136（共振腔中的 TM 振動模）](136-tm-modes-in-resonant-cavities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[138（電磁勢與規範變換）](138-potentials-and-gauge-transformations.md) →

# 第 137 集：13-1 共振腔的能量損耗

- **影片**：[中興大學物理系 電磁學(三)13-1共振腔的能量損耗](https://www.youtube.com/watch?v=x3NZwPDIYqY)（片長 `1:09:38`，上傳日期 `2021-12-30`）
- **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
- **對應教材**：Griffiths, *Introduction to Electrodynamics*, 4th Ed., §9.5 延伸（良導體共振腔壁損耗、品質因子 $Q$ 與勞倫茲頻譜展寬，對應 Jackson *Classical Electrodynamics* §8.8）
- **主要內容**：開場補充說明第 136 集矩形共振腔 TM 模其餘邊界條件與端面條件之邏輯關聯；接著以良導體微擾法複習並建立**任意形狀中空共振腔**之全腔壁能量耗散率 $\overline{P_{\mathrm{loss}}}$（期間學生即時指正三處板書符號小錯）；引入**品質因子**（quality factor）$Q = \omega_R\,\overline{U_{\mathrm{EM}}}/\overline{P_{\mathrm{loss}}}$，解出腔內能量與場振幅的指數衰減律 $\overline{U_{\mathrm{EM}}}\left(t\right) = \overline{U_{\mathrm{EM}}}\left(0\right)e^{-\frac{\omega_R}{Q}t}$、$\vec{E}\left(t\right) \propto e^{-\frac{\omega_R}{2Q}t}e^{-i\omega_R t}$；最後以**傅立葉變換**（Fourier transform）進行頻譜分析，證明耗散導致**勞倫茲曲線**（Lorentzian curve）頻譜展寬——真實世界的電磁波絕非嚴格單頻。

> [!NOTE]
> **⚠️ 逐字稿缺字／板書靜默說明**：本集多段安靜抄寫板書與繪製頻譜圖期間 Whisper 產生靜默幻覺（如 `33:56`、`39:06–39:36`、`46:13–47:13`、`50:02–50:32`、`53:28`、`57:45–1:00:15`、`1:03:11–1:03:41` 之「中文字幕提供」「謝謝觀看」「Mix」等），但每段完成後講者皆逐一說明公式與圖形特徵（含 $Q$ 之定義、指數衰減因子 $\frac{\omega_R}{Q}$ 與場振幅分母的 $2$、傅立葉變換積分的上下限、勞倫茲峰值 $\propto 4Q^2/\omega_R^2$ 與半寬度 $\propto \omega_R/Q$）。另依隱私慣例，省略逐字稿中點名之學生與同事姓名。

---

## 一、開場補充：第 136 集矩形共振腔邊界條件釐清

[▶ 00:00](https://youtu.be/x3NZwPDIYqY?t=0) 講者先回顧上週第 136 集（`12-3` 約 `06:00–08:00`）求解中空長方體共振腔 TM 振動模時，黑板最右側寫得過於簡略、容易令人誤會的箭頭：
1. 由 $E_z$ 滿足四面側牆邊界條件求出 $E_x, E_y$ 後，側牆上的其餘切向電場條件（$E_x$ 於 $y = 0, L_2$ 為零、$E_y$ 於 $x = 0, L_1$ 為零）實為**自動成立**，並非用來推出 $D_3 = 0$ 與 $k_z = l\pi/L_3$；
2. 真正導出 $D_3 = 0$（只留 $\cos k_z z$）與 $k_z = \dfrac{l\pi}{L_3}$ 的，是**前後兩端面 $z = 0$ 與 $z = L_3$ 上的切向電場邊界條件**：對 $z = 0$ 與 $z = L_3$ 兩面而言，$E_x$ 與 $E_y$ 皆平行於該界面，故須同時滿足 $\left.E_x\right|_{z=0,L_3} = 0$ 與 $\left.E_y\right|_{z=0,L_3} = 0$。

---

## 二、良導體管壁共振腔之能量損耗估算

[▶ 03:11](https://youtu.be/x3NZwPDIYqY?t=191) 結束共振腔專題的最後一個子題：真實共振腔的腔壁材質為**良導體**（$\sigma_c$ 很大但有限），而非理想導體，故必有少量電磁波滲入腔壁（趨膚深度 $\delta \propto 1/\sqrt{\sigma_c}$）造成能量耗散。

### 2.1 迂迴微擾法複習與課堂三處板書即席勘誤

[▶ 06:24](https://youtu.be/x3NZwPDIYqY?t=384)–[▶ 25:13](https://youtu.be/x3NZwPDIYqY?t=1513) 估算方法與第 132–133 集波導管完全相同，講者藉此完整複習一次推導細節：
- 最關鍵的物理量為腔壁界面上沿外法線 $\hat{n}$（垂直於腔壁、指向導體內部）的單週期平均坡印亭向量分量：
  $$\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}} = \frac{1}{2}\mathrm{Re}\left[\vec{E}_\parallel^*\times\vec{H}_\parallel\right]_{\text{介面}}\cdot\hat{n}$$
- **不能直接代入理想導體腔內解**：理想導體邊界條件使 $\left.\vec{E}_{\parallel,\text{理想}}\right|_{\text{介面}} = \vec{0}$，直接代入會得到零損耗。
- **迂迴估算路徑**（於良導體內部做零階近似 $\vec{\alpha}\parallel\vec{\beta}\parallel\hat{n}$、$\alpha \approx \beta = 1/\delta = \sqrt{\omega\mu_2\sigma_c/2}$、$\vec{E}\perp\vec{H}\perp\hat{n}$ 且相位差 $45^\circ$）：
  1. 在良導體側以 $\vec{H}_\parallel = \dfrac{\alpha + i\beta}{\omega\mu_2}\left(\hat{n}\times\vec{E}_\parallel\right)$ 消去 $\vec{E}_\parallel$，得：
     $$\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}} \approx \frac{\omega\mu_2}{4\alpha}\left|\vec{H}_{\parallel,\text{良導體}}\right|^2_{\text{介面}} \approx \frac{\omega\mu_2\delta}{4}\left|\vec{H}_{\parallel,\text{良導體}}\right|^2_{\text{介面}}$$
  2. 因良導體滿足歐姆定律、表面無傳導面電流（$\vec{K}_f = \vec{0}$），$\vec{H}_\parallel$ 跨界面連續；再以理想導體腔壁解得之 $\vec{H}_{\parallel,\text{理想}}$（在界面上**非零**）近似代入：
     $$\left.\overline{\vec{S}}\cdot\hat{n}\right|_{\text{介面}} \approx \frac{\omega\mu_2\delta}{4}\left|\vec{H}_{\parallel,\text{理想}}\right|^2_{\text{介面}} = \frac{1}{2\sigma_c\delta}\left|\vec{H}_{\parallel,\text{理想}}\right|^2_{\text{介面}}$$

> **【課堂討論】學生即時指正三處板書小錯**（[▶ 25:50](https://youtu.be/x3NZwPDIYqY?t=1550)–[▶ 31:36](https://youtu.be/x3NZwPDIYqY?t=1896)）：
> 1. **趨膚深度定義**：$\delta \equiv \dfrac{1}{\beta}$ 才是精確定義，$\dfrac{1}{\beta} \approx \dfrac{1}{\alpha}$ 是良導體近似，原板書把兩者順序寫反；
> 2. **複介電常數記號**：良導體含虛部的記號應為 $\tilde{\varepsilon}_2$（「有眉毛的在等號左邊」），與先前課程符號保持一致；
> 3. **$\vec{B}_\parallel$ 與 $\vec{H}_\parallel$ 的 $\mu_2$ 位置**：若將公式寫成 $\dfrac{\omega}{4\alpha\mu_2}\left|\vec{B}_\parallel\right|^2$（$\mu_2$ 在分母），括號內必為 $\vec{B}_\parallel$；代入 $\vec{B}_\parallel = \mu_2\vec{H}_\parallel$ 後消去一個 $\mu_2$，才會翻到分子成為 $\dfrac{\omega\mu_2\delta}{4}\left|\vec{H}_\parallel\right|^2$。

### 2.2 全腔壁封閉曲面積分與能量守恆

[▶ 32:07](https://youtu.be/x3NZwPDIYqY?t=1927)–[▶ 38:08](https://youtu.be/x3NZwPDIYqY?t=2288) 與波導管（僅對單位長度側壁作環路積分）不同，共振腔為**完全封閉的空腔**，因此單週期平均總耗散功率 $\overline{P_{\mathrm{loss}}}$ 需對**整個封閉內表面 $\partial V$** 積分（例如長方體的**全部 6 個面**，或圓柱體的**上下兩圓底面加上側面**）：

$$\overline{P_{\mathrm{loss}}} = \oint_{\partial V} \left(\overline{\vec{S}}\cdot\hat{n}\right)_{\text{介面}}\,da = \oint_{\partial V} \overline{\vec{S}}_{\text{介面}}\cdot d\vec{a} \approx \frac{\omega\mu_2\delta}{4}\oint_{\partial V}\left|\vec{H}_{\parallel,\text{理想}}\right|^2_{\text{介面}}\,da$$

由能量守恆，在時間間隔 $\Delta t$ 內，共振腔內部儲存的單週期平均電磁能 $\overline{U_{\mathrm{EM}}}\left(t\right)$ 的變化量為負值（損耗）：

$$\Delta\overline{U_{\mathrm{EM}}} = \overline{U_{\mathrm{EM}}}\left(t + \Delta t\right) - \overline{U_{\mathrm{EM}}}\left(t\right) = -\overline{P_{\mathrm{loss}}}\,\Delta t$$

---

## 三、品質因子 $Q$ 與場振幅的指數衰減

### 3.1 品質因子 $Q$ 的定義與物理意義

[▶ 40:06](https://youtu.be/x3NZwPDIYqY?t=2406) 借用古典力學（受阻尼一維簡諧振子共振）中引入的**品質因子**（quality factor）$Q$ 來量化共振腔的共振品質。在小阻尼極限下：

$$Q = 2\pi\frac{\overline{U_{\mathrm{EM}}}}{\overline{U_{\mathrm{loss, 1\,period}}}}$$

其中分子 $\overline{U_{\mathrm{EM}}}$ 為系統內儲存之單週期平均總電磁能，分母 $\overline{U_{\mathrm{loss, 1\,period}}} > 0$ 為在**一個振盪週期 $T = \dfrac{2\pi}{\omega_R}$** 內耗散出去的能量（取正值），$\omega_R$ 為該共振腔依駐波條件挑選出的**共振角頻率**（resonant angular frequency，下標 $R$ 強調 resonance；即第 136 集之 $\omega_{mnl}$ 或 $\omega_{n\ell p}$）。

- **取值範圍與物理意義**（[▶ 43:44](https://youtu.be/x3NZwPDIYqY?t=2624)）：一個週期內損耗的能量越少，分母越小、$Q$ 越大，共振品質越好；**$Q$ 沒有上限**，最完美（無耗散理想導體壁）的共振對應 $\overline{U_{\mathrm{loss}}} \to 0^+ \implies Q \to +\infty$。

[▶ 47:43](https://youtu.be/x3NZwPDIYqY?t=2863) 將 $\overline{U_{\mathrm{loss, 1\,period}}} = \overline{P_{\mathrm{loss}}}\cdot T = \overline{P_{\mathrm{loss}}}\cdot\dfrac{2\pi}{\omega_R}$ 代入並約去 $2\pi$，得共振腔 $Q$ 值的實用計算式與耗散功率關係：

$$Q = \omega_R\frac{\overline{U_{\mathrm{EM}}}}{\overline{P_{\mathrm{loss}}}} \qquad \Longleftrightarrow \qquad \overline{P_{\mathrm{loss}}} = \frac{\omega_R}{Q}\overline{U_{\mathrm{EM}}}$$

### 3.2 能量與電磁場的指數衰減律

[▶ 51:02](https://youtu.be/x3NZwPDIYqY?t=3062) 將 $\overline{P_{\mathrm{loss}}} = \dfrac{\omega_R}{Q}\overline{U_{\mathrm{EM}}}$ 代入能量守恆式並取 $\Delta t \to 0^+$ 極限，得一階線性常微分方程：

$$\frac{d\overline{U_{\mathrm{EM}}}}{dt} = -\frac{\omega_R}{Q}\overline{U_{\mathrm{EM}}}$$

直接解出儲存能量的**指數衰減**（exponential decay）：

$$\overline{U_{\mathrm{EM}}}\left(t\right) = \overline{U_{\mathrm{EM}}}\left(0\right)\,e^{-\frac{\omega_R}{Q}t}$$

- 檢驗理想極限：若 $Q \to +\infty$，則指數項為 $e^0 = 1$，能量恆定不衰減；凡有限正值 $Q < \infty$ 皆伴隨指數衰減。

[▶ 55:01](https://youtu.be/x3NZwPDIYqY?t=3301) 由於 $\overline{U_{\mathrm{EM}}} \propto \frac{1}{4}\left(\varepsilon\left|\vec{E}\right|^2 + \frac{1}{\mu}\left|\vec{B}\right|^2\right)$ 與場振幅的**平方**成正比，故電場與磁場的衰減率為能量衰減率的**一半**（指數分母多出因子 $2$）：

$$\vec{E}\left(\vec{r},t\right) = \vec{E}_0\left(\vec{r}\right)\,e^{-\frac{\omega_R}{2Q}t}\,e^{-i\omega_R t} \qquad \left(t \ge 0\right)$$

（磁場 $\vec{B}\left(\vec{r},t\right)$ 具完全相同的時間依賴因子 $e^{-\frac{\omega_R}{2Q}t}e^{-i\omega_R t}$。）

---

## 四、傅立葉頻譜分析與勞倫茲曲線展寬

[▶ 56:09](https://youtu.be/x3NZwPDIYqY?t=3369) 原本以為共振腔依駐波原理選出的電磁波必為嚴格單頻 $\omega = \omega_R$；然而一旦存在能量耗散（$Q < \infty$），場振幅隨時間衰減，其頻率成分便**不再是單頻**！

### 4.1 電場對時間軸的傅立葉變換

[▶ 1:00:45](https://youtu.be/x3NZwPDIYqY?t=3645) 以電場為例（磁場完全相同），假設在 $t < 0$ 時腔內無場（$\vec{E}\left(t\right) = \vec{0}$），在 $t \ge 0$ 時按上式衰減振盪。對時間軸作單元傅立葉變換轉至角頻率 $\omega$ 軸：

> 以下**不是逐字稿內容**，是依標準傅立葉變換定義與講者於 [▶ 1:01:15](https://youtu.be/x3NZwPDIYqY?t=3675)–[▶ 1:02:18](https://youtu.be/x3NZwPDIYqY?t=3738) 口述「積分由 $0$ 積至 $+\infty$、上限 $t\to\infty$ 為零、下限 $t=0$ 為 $1$」還原的板書積分式：

$$\vec{E}\left(\vec{r},\omega\right) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty}\vec{E}\left(\vec{r},t\right)e^{i\omega t}\,dt = \frac{\vec{E}_0\left(\vec{r}\right)}{\sqrt{2\pi}}\int_0^{\infty} e^{\left[i\left(\omega - \omega_R\right) - \frac{\omega_R}{2Q}\right]t}\,dt$$

計算定積分（因 $\frac{\omega_R}{2Q} > 0$，上限 $t \to +\infty$ 收斂至 $0$，下限 $t = 0$ 得 $1$）：

$$\vec{E}\left(\vec{r},\omega\right) = \frac{\vec{E}_0\left(\vec{r}\right)}{\sqrt{2\pi}}\cdot\frac{1}{\dfrac{\omega_R}{2Q} - i\left(\omega - \omega_R\right)}$$

> **【跨集補充與板書勘誤，見[第 138 集](138-potentials-and-gauge-transformations.md) `00:30–03:41`】**：講者於次堂開場補充兩點：（1）上述向量式的單元傅立葉變換實代表 $x, y, z$ 三個獨立分量各自的單元傅立葉變換（積分核皆為 $\frac{1}{\sqrt{2\pi}}\int dt\,e^{i\omega t}$）；（2）本集尾段於此處化簡傅立葉積分上、下限（$0 - (-1) = +1$）時，黑板曾多寫一個負號（已由學生當場提醒並擦去改為正號；本筆記上式已直接給出正確正號結果）。

### 4.2 勞倫茲頻譜曲線與半寬度

[▶ 1:04:11](https://youtu.be/x3NZwPDIYqY?t=3851) 定義角頻率軸上的頻譜能量密度 $I\left(\omega\right) \propto \left|\vec{E}\left(\omega\right)\right|^2$：

$$I\left(\omega\right) \propto \frac{1}{\left(\omega - \omega_R\right)^2 + \left(\dfrac{\omega_R}{2Q}\right)^2}$$

此即**勞倫茲曲線**（Lorentzian curve，並非高斯曲線，但同樣為以 $\omega = \omega_R$ 為中心之單峰左右對稱鐘形曲線）：
1. **峰值高度**（於 $\omega = \omega_R$ 處，[▶ 1:07:16](https://youtu.be/x3NZwPDIYqY?t=4036)）：
   $$I\left(\omega_R\right) \propto \frac{4Q^2}{\omega_R^2}$$
   $Q$ 越大，峰值越高（正比於 $Q^2$）。
2. **半高全寬（FWHM）**：
   $$\Delta\omega = \frac{\omega_R}{Q}$$
   半寬度與 $Q$ 成反比：$Q$ 越大（共振品質越好），頻譜曲線越**高瘦尖銳**，選頻越精準；$Q$ 越小（耗散越強），曲線越**低胖寬鈍**。僅在無耗散理想極限 $Q \to \infty$ 時，曲線才收縮為 $\omega = \omega_R$ 處的單頻尖峰。

### 4.3 延伸物理洞察：為何自然界不存在嚴格單頻電磁波

[▶ 1:08:16](https://youtu.be/x3NZwPDIYqY?t=4096)–[▶ 1:09:17](https://youtu.be/x3NZwPDIYqY?t=4157) 講者總結：真實世界中以儀器量測任何電磁波的頻譜，都不會出現真正的單頻線。
- 本節從古典電磁學揭示了造成頻譜展寬的原因之一：**能量耗散**（有限 $Q$ 值導致有限壽命與勞倫茲展寬）；
- 自然界中更根本的原因，則是量子場論裡依然成立的**海森堡不確定性關係**（Heisenberg uncertainty relation，$\Delta E\,\Delta t \gtrsim \hbar/2$），留待後續量子力學與量子場論課程探討。

---

## 五、本集重點總整理

| 主題 | 核心公式與物理結論 |
| :--- | :--- |
| 良導體全腔壁損耗功率 | $\overline{P_{\mathrm{loss}}} \approx \dfrac{\omega\mu_2\delta}{4}\displaystyle\oint_{\partial V}\left|\vec{H}_{\parallel,\text{理想}}\right|^2_{\text{介面}}\,da = \dfrac{1}{2\sigma_c\delta}\displaystyle\oint_{\partial V}\left|\vec{H}_{\parallel,\text{理想}}\right|^2_{\text{介面}}\,da$（含全部封閉面） |
| 品質因子 $Q$ | $Q = 2\pi\dfrac{\overline{U_{\mathrm{EM}}}}{\overline{U_{\mathrm{loss, 1\,period}}}} = \omega_R\dfrac{\overline{U_{\mathrm{EM}}}}{\overline{P_{\mathrm{loss}}}}$（無上限，理想無耗散 $Q \to +\infty$） |
| 能量與場之時間衰減 | $\overline{U_{\mathrm{EM}}}\left(t\right) = \overline{U_{\mathrm{EM}}}\left(0\right)e^{-\frac{\omega_R}{Q}t}$；$\vec{E}\left(\vec{r},t\right) = \vec{E}_0\left(\vec{r}\right)e^{-\frac{\omega_R}{2Q}t}e^{-i\omega_R t}$ |
| 頻譜能量密度（勞倫茲曲線） | $I\left(\omega\right) \propto \dfrac{1}{\left(\omega - \omega_R\right)^2 + \left(\frac{\omega_R}{2Q}\right)^2}$；峰值 $\propto \dfrac{4Q^2}{\omega_R^2}$、半高全寬 $\Delta\omega = \dfrac{\omega_R}{Q}$ |

---

## 六、待確認事項

無（本集開場對第 136 集之邊界條件補充已同步附註於 [第 136 集](136-tm-modes-in-resonant-cavities.md)；待第 138 集完稿後將補齊下一集導覽列連結）。

---

← 上一集：[136（共振腔中的 TM 振動模）](136-tm-modes-in-resonant-cavities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[138（電磁勢與規範變換）](138-potentials-and-gauge-transformations.md) →
