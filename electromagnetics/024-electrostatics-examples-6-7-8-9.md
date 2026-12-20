---
course: 電磁學（一）（中興大學物理系）
episode: 24
lecture: 電磁學（一）8-3 靜電學的例題六七八九
date: 2020-10-26（YouTube 上傳日）
video: https://youtu.be/212WOjcg9ag
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. Example 2.5（p. 74）、§2.3.1–2.3.2（pp. 78–81）、§2.3.4 Eq. (2.29)–(2.30)（p. 85）、Problems 2.22（p. 83）、2.25（p. 87）（PDF pp. 93, 97–106）
---

# 第 24 集 · 電磁學（一）8-3：靜電學的例題六七八九——無限大平面、先算靜電位再取負梯度、Helmholtz 前提不成立時的發散 [▶ 影片](https://youtu.be/212WOjcg9ag)

← 上一集：[023（靜電學的例題四五）](023-electrostatics-examples-4-5.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[025（電偶極）](025-electric-dipole.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 24 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（51:36，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §2.2.3、§2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課堂討論】` 講者和學生當場的對話
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚，列在最後的清單

> ⚠️ 逐字稿缺字（整集通用）：「例題」→ 立體／第五角、「無限」→ 無線、「靜電場」→ 靜電廠／境界／静见厂、「旋度」→ 懸渡／旋渡、「散度」→ 散布、「各向同性」→ 各項同性、「鏡射對稱」→ 近設對稱／近射對稱、「單憑」→ 單瓶、「來玩」→ 午玩、「函數」→ 換數、「榨乾」→ 榨單、「$\vec{E}$」→ 1、「論證」→ 認證、「線段」→ 線轉、「$2L$」→ 二岗、「圓柱座標」→ 圓柱做标系／原柱坐标、「理論基礎」→ 理論基辅、「靜電位」→ 靜電式／静见式／进点式、「負梯度」→ 負極度／附體度／附梯度、「$\cos$ 因子」→ 抠散因子、「Helmholtz 定理」→ Helm-Holtz 定律／Hermos 定理／Helm Post／Helm Hosting、「$\epsilon_0$」→ Y0、「漏講」→ 陋西講、「任意的附加常數」→ 任意的复杂常数、「位能函數」→ 適能函數、「變數變換」→ 变数变幻、「$\sec$」→ second、「導數（倒數）」→ 导书、「上限減下限」→ 上线减下线、「積分都積出來了」→ 七分都击出来了、「趨近於正無窮大」→ 去进入政务穷大／政務衝擋、「局限的長度」→ 局限的長度、「積極躁躁」→ 积极造造、「吵」→ 炒、「極限」→ 支援、「平躺」→ 平常、「$z$」→ 小C／小二、「P 點」→ 趋点／梯点／批點、「$\phi$」→ 非角度／V角度、「平面極座標」→ 平面级坐标、「厚度」→ 提及、「例題十」→ 立体使、「$dr$」→ 第二、「理由」→ 内部、「$\sigma$」→ Sigma／C。`13:14–14:06`、`15:38–16:32`、`33:47–37:47`、`43:26–43:56`、`44:55–45:25` 為板書空檔的 whisper 靜音幻覺字幕（「中文字幕——YK」「谢谢观看」等），正文略過。

> 這一集做四個例題。**例題六**用高斯定律（方法三）解**無限大均勻帶電平面**：在平面內各向同性、平移不變、上下鏡射對稱，榨乾後只剩 $E_z\left(\left|z\right|\right)$，取跨越平面的柱體高斯面得 $\sigma/\left(2\epsilon_0\right)$。**例題七、九**回到例題一（有限長線段）和例題二、三（圓環、圓盤），改用**方法五**：先算**靜電位**（純量，沒有方向問題，不會像例題二那樣漏掉 $\cos\theta$），再取負梯度得電場。老師順便補上表述五漏講的**任意附加常數**。**例題八**把線段改成**無限長直線**、例題九把圓盤改成**無限大平面**，靜電位都**發散**了。原因是電荷分佈不在有限範圍，**Helmholtz 定理的前提不成立**，而表述五正是從 Helmholtz 定理來的。實際操作的解法：**先讓長度有限，取完偏微分，最後再取極限**，因為積分發散時偏微分和積分不能交換順序。

---

## 目錄

- [0. 這堂課怎麼進行](#0-這堂課怎麼進行)
- [1. 例題六：無限大均勻帶電平面（方法三）](#1-例題六無限大均勻帶電平面方法三)
- [2. 例題七：有限長直線段的靜電位（方法五）](#2-例題七有限長直線段的靜電位方法五)
- [3. 例題八：無限長直線的靜電位發散了](#3-例題八無限長直線的靜電位發散了)
- [4. 例題九：圓環與圓盤的靜電位（方法五）](#4-例題九圓環與圓盤的靜電位方法五)
- [5. 本集重點整理](#5-本集重點整理)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課怎麼進行

| 段落 | 影片 | 題目來源（Griffiths 4th Ed.） |
|---|---|---|
| 例題六：無限大均勻帶電平面，用高斯定律（方法三） | [▶ 00:00](https://youtu.be/212WOjcg9ag?t=0) | Example 2.5（p. 74） |
| 例題七：長 $2L$ 線段，先算靜電位（方法五）；補講附加常數 | [▶ 07:21](https://youtu.be/212WOjcg9ag?t=441) | Problem 2.25(b)（p. 87）；§2.3.2（pp. 80–81） |
| 例題八：無限長直線，靜電位發散；Helmholtz 前提；積分與偏微分交換順序 | [▶ 19:09](https://youtu.be/212WOjcg9ag?t=1149) | Problem 2.22（p. 83）；§2.3.4（p. 85） |
| 例題九：圓環、圓盤的靜電位；$R\to\infty$ 同樣發散 | [▶ 37:47](https://youtu.be/212WOjcg9ag?t=2267) | Problem 2.25(c)（p. 87） |
| 總結：先算靜電位比較好；前提不成立會出怪事 | [▶ 50:08](https://youtu.be/212WOjcg9ag?t=3008) | — |

方法五（靜電學理論基礎的第五種表述，第 [021](021-electrostatics-foundations-3.md) 集）：

$$
\vec{E} = -\nabla V,\qquad V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint\frac{\rho\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r'\ \left(+\ C\right)
$$

---

## 1. 例題六：無限大均勻帶電平面（方法三）

[▶ 00:00](https://youtu.be/212WOjcg9ag?t=0)

> **題目**：無限延伸的 $xy$ 平面上均勻布滿靜電荷，面電荷密度 $\sigma$。用方法三（高斯定律積分形式）求空間中各點靜電場的方向和大小。P 點到 $xy$ 平面的垂直距離是 $z$（[▶ 01:00](https://youtu.be/212WOjcg9ag?t=60)）。

一樣，單憑高斯定律積分式只有散度的資訊，不夠，需要從別的管道輸入旋度的資訊——利用對稱性來論證（[▶ 00:30](https://youtu.be/212WOjcg9ag?t=30)；第 023 集 §2）。

### Step 1：找出三種對稱性

[▶ 01:00](https://youtu.be/212WOjcg9ag?t=60)

1. **在 $xy$ 平面中的各向同性**：以原點出發看問題，平面內各個方向地位平等（[▶ 01:32](https://youtu.be/212WOjcg9ag?t=92)）。
2. **平移不變**：沿著和 $xy$ 平面平行的任何方向平移，問題不變。
3. **相對於 $xy$ 平面的鏡射對稱**：也就是上下對稱（[▶ 01:32](https://youtu.be/212WOjcg9ag?t=92)）。

### Step 2：榨乾對稱性

[▶ 02:02](https://youtu.be/212WOjcg9ag?t=122)

- **各向同性** → 平行 $xy$ 平面的分量不可以有（「大筆一揮」劃掉），有的話就偏心於那個方向。
- **平移不變**（沿 $x$、沿 $y$）→ 唯一存活的 $z$ 分量不可以是 $x$、$y$ 的函數，只能是 $z$ 的函數（[▶ 02:33](https://youtu.be/212WOjcg9ag?t=153)、[▶ 03:03](https://youtu.be/212WOjcg9ag?t=183)）。
- **上下鏡射對稱** → $\left|E_z\right|$ 只能是 $\left|z\right|$ 的函數（[▶ 03:33](https://youtu.be/212WOjcg9ag?t=213)）。

**再看一下方向**（[▶ 04:05](https://youtu.be/212WOjcg9ag?t=245)）：順便把方法二的式子拿來，純粹看方向。從側面看，平面變成一條線：$\sigma > 0$ 時靜電場從平面往兩側指出去；$\sigma < 0$ 時往平面指進來（[▶ 04:36](https://youtu.be/212WOjcg9ag?t=276)）。所以

$$
\vec{E} = E\left(\left|z\right|\right)\,\mathrm{sgn}\left(z\right)\,\vec{e}_z
$$

這樣就榨乾了，**旋度的資訊進來了**，可以配合積分式把靜電場解出來（[▶ 05:07](https://youtu.be/212WOjcg9ag?t=307)）。

### Step 3：高斯面

[▶ 05:07](https://youtu.be/212WOjcg9ag?t=307)

- 選一個**橫跨 $xy$ 平面的矩形柱體**當 $\Omega$（圓柱體也無所謂）。因為鏡射對稱，上下兩段長度要一樣（[▶ 05:40](https://youtu.be/212WOjcg9ag?t=340)）。
- 表面六個面：前後左右的面積分沒有用，因為 $\vec{E}$ 在 $z$ 方向，和這些面的 $d\vec{A}$ 垂直；只有上下兩面有用（[▶ 06:11](https://youtu.be/212WOjcg9ag?t=371)）。

> 以下**不是逐字稿內容**，是補完的計算（老師板書直接給結果）：上下底面積各 $A$，兩面的 $\vec{E}$ 都朝外（$\sigma > 0$），通量 $2EA$；包住的電荷 $\sigma A$。
> $$
> 2EA = \frac{\sigma A}{\epsilon_0}\ \Longrightarrow\ E = \frac{\sigma}{2\epsilon_0}
> $$

> **答案**
> $$
> \vec{E} = \frac{\sigma}{2\epsilon_0}\,\mathrm{sgn}\left(z\right)\,\vec{e}_z
> $$
> 大小與距離 $z$ 無關。

這個結果和**例題三（圓盤）$R\to\infty$ 的極限**一樣，正確答案只有一個（[▶ 06:43](https://youtu.be/212WOjcg9ag?t=403)；第 [023](023-electrostatics-examples-4-5.md) 集 §1.2）。老師提醒：鏡射對稱和「用方法二看方向」這兩步都要用到，不用的話恐怕還不夠。

【課本補充】Griffiths Example 2.5（p. 74）用同樣的「Gaussian pillbox」（跨越平面的扁圓柱）得 $\vec{E} = \dfrac{\sigma}{2\epsilon_0}\hat{n}$。

---

## 2. 例題七：有限長直線段的靜電位（方法五）

[▶ 07:21](https://youtu.be/212WOjcg9ag?t=441)

> **題目**：回到例題一。長度 $2L$ 的直線段均勻布滿靜電荷，線電荷密度 $\lambda$。最終要算中垂線上 P 點（到中點距離 $s$）的靜電場大小和方向，但**先用方法五把靜電位算出來，再取負梯度**得到靜電場（[▶ 07:51](https://youtu.be/212WOjcg9ag?t=471)）。

有圓柱對稱，選圓柱座標，原點在中心點。

### 為什麼要先算靜電位

[▶ 08:21](https://youtu.be/212WOjcg9ag?t=501)

- 直接用方法二算靜電場，靜電場是**向量**：除了大小，還要顧慮方向。方向上一疏漏就弄錯（[▶ 08:51](https://youtu.be/212WOjcg9ag?t=531)）。
- 【口頭】「我就弄錯了。」第一節課講例題二時忘了 $\cos\theta$ 因子（第 022 集）。那個因子會進來，是因為向量疊加是**向量的加法**，不是純數的加法，要取 $z$ 分量就得乘夾角的 $\cos$（[▶ 09:22](https://youtu.be/212WOjcg9ag?t=562)）。
- 先算靜電位：靜電位是**純量場**，沒有方向性，計算比較簡單，剛才那種錯誤不會出現（[▶ 09:52](https://youtu.be/212WOjcg9ag?t=592)）。

### 補講：表述五的任意附加常數

[▶ 10:33](https://youtu.be/212WOjcg9ag?t=633)

上次（第 021 集）得到表述五的過程用了 Helmholtz 定理：靜電場旋度為 0，代入 Helmholtz 定理的公式只剩散度那一項；散度代入高斯定律微分形式得 $\rho/\epsilon_0$（[▶ 11:07](https://youtu.be/212WOjcg9ag?t=667)）。

**上次漏講**（[▶ 11:38](https://youtu.be/212WOjcg9ag?t=698)）：根據 Helmholtz 定理，靜電場一定是某個東西的負梯度，但那個東西**不一定**是上面的積分，可以是它**加上一個任意的附加常數 $C$**：

$$
V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint\frac{\rho\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r' + C
$$

- 靜電位和一般講的**保守力所對應的位能函數**有同樣的性質：**絕對數值沒有物理意義，只有變化量才有物理意義**。
- 物理量是靜電場（[▶ 12:09](https://youtu.be/212WOjcg9ag?t=729)）。既然絕對數值沒有物理意義，為了簡單起見乾脆取 $C = 0$。

【課本補充】Griffiths §2.3.2 (iii)（pp. 80–81）也說：參考點可以任意選，改變參考點只是讓 $V$ 加上一個常數，對 $\vec{E} = -\nabla V$ 沒有影響。

### Step 1：寫下積分

[▶ 12:09](https://youtu.be/212WOjcg9ag?t=729)

$\rho\,d^3 r'$ 直接換成 $\lambda\,dz'$，$\lambda$ 是常數拿出去。源點到 P 點的距離是 $\sqrt{s^2 + z'^2}$（[▶ 12:43](https://youtu.be/212WOjcg9ag?t=763)）。從 $-L$ 積到 $L$，相對原點左右對稱，積一半乘以 2（[▶ 13:14](https://youtu.be/212WOjcg9ag?t=794)）：

$$
V\left(\text{P}\right) = \frac{1}{4\pi\epsilon_0}\int_{-L}^{L}\frac{\lambda\,dz'}{\sqrt{s^2 + z'^2}} = \frac{2\lambda}{4\pi\epsilon_0}\int_0^L\frac{dz'}{\sqrt{s^2 + z'^2}}
$$

### Step 2：變數變換

[▶ 14:06](https://youtu.be/212WOjcg9ag?t=846)

令 $z' = s\tan\theta$，$dz' = s\sec^2\theta\,d\theta$，$\sqrt{s^2 + z'^2} = s\sec\theta$。角度從 0 積到 $\theta_L$（端點對應的角）。$s$ 消掉，$\sec^2$ 和 $\sec$ 消掉一個（[▶ 14:37](https://youtu.be/212WOjcg9ag?t=877)）：

$$
\int_0^L\frac{dz'}{\sqrt{s^2 + z'^2}} = \int_0^{\theta_L}\sec\theta\,d\theta = \Big[\ln\left|\sec\theta + \tan\theta\right|\Big]_0^{\theta_L}
$$

- 下限：$\sec 0 = 1/\cos 0 = 1$，$\tan 0 = 0$，$\ln 1 = 0$（[▶ 15:07](https://youtu.be/212WOjcg9ag?t=907)、[▶ 15:38](https://youtu.be/212WOjcg9ag?t=938)）。
- 上限：$\sec\theta_L = \dfrac{\sqrt{s^2 + L^2}}{s}$，$\tan\theta_L = \dfrac{L}{s}$。

> **答案（靜電位，$C = 0$）**
> $$
> V\left(\text{P}\right) = \frac{\lambda}{2\pi\epsilon_0}\ln\frac{L + \sqrt{s^2 + L^2}}{s}
> $$

### Step 3：取負梯度（回家驗算）

[▶ 16:32](https://youtu.be/212WOjcg9ag?t=992)

老師拿例題七和例題一比對：例題一直接算靜電場的積分，要注意方向，一忽略就少一個 $\cos$ 因子；例題七先算純量的靜電位，不用擔心方向（[▶ 17:03](https://youtu.be/212WOjcg9ag?t=1023)）。**舉這個例題的目的，就是凸顯這條路比直接算靜電場優越一些**。

接著取 $\vec{E} = -\nabla V$，交給大家回去算，應該要和例題一有同樣的答案（[▶ 17:34](https://youtu.be/212WOjcg9ag?t=1054)）。

> 以下**不是逐字稿內容**，是驗算：由對稱性 $V$ 只跟 $s$ 有關，$\vec{E} = -\dfrac{\partial V}{\partial s}\vec{e}_s$。令 $u = \sqrt{s^2 + L^2}$，
> $$
> \frac{\partial}{\partial s}\left[\ln\left(L + u\right) - \ln s\right] = \frac{s}{u\left(L + u\right)} - \frac{1}{s} = \frac{s^2 - u\left(L + u\right)}{s\,u\left(L + u\right)} = \frac{-L\left(u + L\right)}{s\,u\left(L + u\right)} = -\frac{L}{s\,u}
> $$
> （用到 $s^2 - u^2 = -L^2$。）所以 $\vec{E} = \dfrac{\lambda}{2\pi\epsilon_0}\dfrac{L}{s\sqrt{s^2 + L^2}}\vec{e}_s = \dfrac{1}{4\pi\epsilon_0}\dfrac{2\lambda L}{s\sqrt{s^2 + L^2}}\vec{e}_s$，和例題一（第 [022](022-electrostatics-examples-1-2-3.md) 集）一致。

【課堂討論】（[▶ 18:07](https://youtu.be/212WOjcg9ag?t=1087)）學生對板書的係數（「$2\lambda$」「$\lambda L$」）有疑問，老師核對：「$\rho\,d^3 r'$ 是 $\lambda\,dl'$，在這裡 $dl'$ 是 $dz'$，所以是 $\lambda\,dz'$，沒有多的。」`⚠️ 待確認`：逐字稿聽不清學生問的是哪個因子。

---

## 3. 例題八：無限長直線的靜電位發散了

[▶ 19:09](https://youtu.be/212WOjcg9ag?t=1149)

> **題目**：同樣的問題，但直線**無限長**，線電荷密度仍是 $\lambda$。用同樣的方法（方法五）重新來一遍（[▶ 19:39](https://youtu.be/212WOjcg9ag?t=1179)）。

### Step 1：照做，結果發散

[▶ 19:39](https://youtu.be/212WOjcg9ag?t=1179)

- 一樣左右對稱，積一半乘以 2；只是上限變成 $+\infty$（[▶ 20:09](https://youtu.be/212WOjcg9ag?t=1209)）。
- 做同樣的變數變換，上限的角度是 $\pi/2$：從中點積起，角度越來越大，極限是 90 度（[▶ 20:39](https://youtu.be/212WOjcg9ag?t=1239)）。
- 下限仍是 $\ln\left(1 + 0\right) = 0$。上限：$\tan\left(\pi/2\right)$ 無限大；$\sec 90^\circ = 1/\cos 90^\circ$ 也無限大（[▶ 21:13](https://youtu.be/212WOjcg9ag?t=1273)）。

$$
V\left(\text{P}\right) = \frac{\lambda}{2\pi\epsilon_0}\Big[\ln\left|\sec\theta + \tan\theta\right|\Big]_0^{\pi/2}\ \longrightarrow\ \infty
$$

**整個發散掉了**（[▶ 21:46](https://youtu.be/212WOjcg9ag?t=1306)）。

【口頭】「我有沒有搞錯？還是你們有沒有搞錯？……第一節課我是漏了一個 $\cos\theta$ 的因子，那個還好，趕快補上去就沒事了。這個如果弄錯的話嚴重了，發散掉的話接下來我根本不知道怎麼玩。」（[▶ 22:18](https://youtu.be/212WOjcg9ag?t=1338)、[▶ 22:49](https://youtu.be/212WOjcg9ag?t=1369)）

### Step 2：問題出在哪——Helmholtz 定理的前提不成立

[▶ 23:19](https://youtu.be/212WOjcg9ag?t=1399)

- 無限長的直線（不是有限長的線段）上均勻分佈靜電荷，是一個**不切實際**的靜電學問題。切實際的靜電學問題，**電荷分佈的空間範圍必須是有限的**（[▶ 23:50](https://youtu.be/212WOjcg9ag?t=1430)）。
- 這裡：在 $x$、$y$ 方向有限，在 $z$ 方向無限——「三分之二有限，三分之一無限」，還是無限。
- 所以屬於 **Helmholtz 定理前提條件不成立**的情況（[▶ 24:23](https://youtu.be/212WOjcg9ag?t=1463)；第 [015](015-helmholtz-theorem.md) 集）。

**自相矛盾**（[▶ 24:53](https://youtu.be/212WOjcg9ag?t=1493)）：表述五是根據 Helmholtz 定理得來的（旋度 0、散度 $\rho/\epsilon_0$ 代進 Helmholtz 定理的式子，加上附加常數 $C$，再取 $C = 0$）。這個問題不符合 Helmholtz 定理成立的前提，卻走從 Helmholtz 定理得出來的式子這條路——「好像有」矛盾（[▶ 25:25](https://youtu.be/212WOjcg9ag?t=1525)、[▶ 25:55](https://youtu.be/212WOjcg9ag?t=1555)）。

**嚴格的解決方法**（[▶ 25:55](https://youtu.be/212WOjcg9ag?t=1555)）：回到 Helmholtz 定理推導的整個過程。最後寫下的式子是前提成立以後得到的；不要看最後的式子，要看**倒數第二、第三、第四個式子**——那裡還沒用到「向量場在 $r\to\infty$ 時以 $1/r^{1+\delta}$（$\delta > 0$）那麼快的速度掉到 0」的前提（[▶ 26:27](https://youtu.be/212WOjcg9ag?t=1587)）。從那裡檢討反省。真要檢討起來並不容易，先不深入（[▶ 26:58](https://youtu.be/212WOjcg9ag?t=1618)）。

### Step 3：實際操作的解法——先有限，最後再取極限

[▶ 27:28](https://youtu.be/212WOjcg9ag?t=1648)

1. 先不要急著讓直線無限長：**先讓長度是 $2L$**，用例題七的結果（$C = 0$）（[▶ 27:59](https://youtu.be/212WOjcg9ag?t=1679)）：
   $$
   V = \frac{\lambda}{2\pi\epsilon_0}\ln\frac{L + \sqrt{s^2 + L^2}}{s}
   $$
2. 先取 $\vec{E} = -\nabla V$。
3. **算完了以後，最後一步再取 $L\to+\infty$**，會得到正確答案（[▶ 28:33](https://youtu.be/212WOjcg9ag?t=1713)）。

如果太著急，在第 1 步就取 $L\to\infty$：根號裡有無窮大，分子有無窮大，得 $\ln\left(+\infty\right)$，一樣發散（[▶ 29:05](https://youtu.be/212WOjcg9ag?t=1745)）。**取極限取得太早會出問題。**

> 以下**不是逐字稿內容**，是依例題七驗算的結果推論的：照 Step 2 先取負梯度得 $\vec{E} = \dfrac{\lambda}{2\pi\epsilon_0}\dfrac{L}{s\sqrt{s^2 + L^2}}\vec{e}_s$，再取 $L\to\infty$ 得 $\dfrac{\lambda}{2\pi\epsilon_0 s}\vec{e}_s$，和第 023 集例題五（高斯定律）一致。也可以看出為什麼這樣可行：$L \gg s$ 時 $V \approx \dfrac{\lambda}{2\pi\epsilon_0}\ln\dfrac{2L}{s} = -\dfrac{\lambda}{2\pi\epsilon_0}\ln s + \dfrac{\lambda}{2\pi\epsilon_0}\ln 2L$。發散的那一項**跟 $s$ 無關**，相當於一個（無限大的）附加常數，取梯度就消失了；留下的 $-\ln s$ 正是第 022 集例題一最後預告的 $\log$。

### Step 4：背後的數學——積分與偏微分能不能交換順序

[▶ 29:35](https://youtu.be/212WOjcg9ag?t=1775)

真正關鍵是取梯度這一步：

$$
\vec{E}\left(\text{P}\right) = -\frac{\partial}{\partial s}\left[\frac{2\lambda}{4\pi\epsilon_0}\int_0^L\frac{dz'}{\sqrt{s^2 + z'^2}}\right]\vec{e}_s
$$

- 以前的處理方法：「偏微分的對象是 $s$，積分的變數是 $z'$，互不相關」，偏微分就拿進積分裡（[▶ 31:13](https://youtu.be/212WOjcg9ag?t=1873)）。【口頭】「物理系的人總是很賴皮的，數學系的人看到會很生氣。」（[▶ 30:40](https://youtu.be/212WOjcg9ag?t=1840)）
- 嚴格來講，在數學上兩者能交換順序，還有一個很重要的條件：**這個積分必須收斂**（[▶ 31:43](https://youtu.be/212WOjcg9ag?t=1903)）。積分發散的話，兩者的順序就不能交換。
- 在這裡就急急躁躁地取 $L\to\infty$，積分發散，根據數學定理，偏微分和積分的順序**不可以顛倒**（[▶ 32:15](https://youtu.be/212WOjcg9ag?t=1935)）。
- 所以：先讓 $L$ 是有限的 $L$，積分收斂，偏微分可以拿進去；算完再取 $L\to\infty$。

【口頭】「這麼玩的話，我告訴各位，數學系的人仍然不滿意的，但是真的就不要管了。我的數學沒那麼好，跟他們吵那些東西，我永遠吵輸的。」（[▶ 32:45](https://youtu.be/212WOjcg9ag?t=1965)）實際操作上建議這樣做；真正要檢討問題，還是要回到 Helmholtz 定理的整個證明過程，一步一步仔細檢討（[▶ 33:16](https://youtu.be/212WOjcg9ag?t=1996)）。

【課本補充】Griffiths Problem 2.22（p. 83）就是「求無限長直線的靜電位」。§2.3.4 的標題是 "The Potential of a **Localized** Charge Distribution"（p. 85），Eq. (2.29)–(2.30) 的積分式只適用於有限範圍的電荷分佈（參考點取在無窮遠）。

---

## 4. 例題九：圓環與圓盤的靜電位（方法五）

### 4.1 圓環

[▶ 37:47](https://youtu.be/212WOjcg9ag?t=2267)

> **題目**：回到例題二（和例題三）。半徑 $r$ 的圓環平躺在 $xy$ 平面中，原點選在中心點，線電荷密度 $\lambda$。**先計算**通過中心點、垂直 $xy$ 平面的 $z$ 軸上 P 點（到中心距離 $z$）的**靜電位 $V$**，再取負梯度得靜電場（[▶ 38:19](https://youtu.be/212WOjcg9ag?t=2299)）。

目的仍然是凸顯：計算靜電位比計算靜電場的積分方便，因為靜電位是純量場；靜電場是向量場，除了大小還有方向的問題（[▶ 38:49](https://youtu.be/212WOjcg9ag?t=2329)、[▶ 39:19](https://youtu.be/212WOjcg9ag?t=2359)）。

**Step 1：寫下積分**（[▶ 39:49](https://youtu.be/212WOjcg9ag?t=2389)）

- 圓柱對稱，選圓柱座標；$xy$ 平面用平面極座標，繞 $z$ 軸一圈是 $\phi$。
- $\rho\,d^3 r'$ 換成 $\lambda\,dl'$，$dl'$ 是弧長 = 半徑 × 夾角 = $r\,d\phi'$。
- 積整個環，和例題二一樣。過程中 $r$、$z$、$\lambda$ 都是常數，只有 $\phi'$ 是變數（[▶ 40:20](https://youtu.be/212WOjcg9ag?t=2420)）。

> 以下**不是逐字稿內容**，是補完的計算（老師說「這個就交給各位」）：
> $$
> V\left(\text{P}\right) = \frac{1}{4\pi\epsilon_0}\int_0^{2\pi}\frac{\lambda\,r\,d\phi'}{\sqrt{r^2 + z^2}} = \frac{\lambda r}{2\epsilon_0\sqrt{r^2 + z^2}}
> $$
> $$
> \vec{E} = -\frac{\partial V}{\partial z}\vec{e}_z = \frac{\lambda r z}{2\epsilon_0\left(r^2 + z^2\right)^{3/2}}\vec{e}_z
> $$
> 正是例題二補上 $\cos\theta$ 後的答案（第 023 集 §1.1）。這次完全不用煩惱 $\cos\theta$：純量相加，方向由梯度自動給出。

### 4.2 圓盤

[▶ 40:50](https://youtu.be/212WOjcg9ag?t=2450)

【口頭】「這個例題還算是例題九就好了，不要例題十，嚇死人了。」

> **題目**：沒有厚度的圓盤，半徑 $R$，平躺在 $xy$ 平面，原點在中心點，面電荷密度 $\sigma$。計算 $z$ 軸上 P 點（距離 $z$）的靜電場：先算靜電位，再取負梯度（[▶ 41:20](https://youtu.be/212WOjcg9ag?t=2480)）。

**Step 1：疊加圓環**（[▶ 41:51](https://youtu.be/212WOjcg9ag?t=2511)）

- 靜電學也好、電磁學也好，是線性理論，可線性疊加，充分利用剛才圓環的靜電位結果。
- 從上往下俯瞰，圓盤看成半徑從 0 連續分佈到 $R$ 的無窮多個同心圓環（[▶ 42:21](https://youtu.be/212WOjcg9ag?t=2541)）。
- 關鍵：面電荷密度和線電荷密度的關係，$\lambda$ 用 $\sigma\,dr$ 替換（[▶ 42:51](https://youtu.be/212WOjcg9ag?t=2571)；第 022 集 §2）。

**Step 2：積分**（[▶ 43:56](https://youtu.be/212WOjcg9ag?t=2636)）

替換的同時腦袋要清楚：現在 $r$ 是**要被積分的**，不能拿出去，連帶 $\sqrt{r^2 + z^2}$ 也不能拿出去；$\sigma$ 還是可以拿出去：

$$
V\left(\text{P}\right) = \frac{\sigma}{2\epsilon_0}\int_0^R\frac{r\,dr}{\sqrt{r^2 + z^2}} = \frac{\sigma}{2\epsilon_0}\Big[\sqrt{r^2 + z^2}\Big]_0^R = \frac{\sigma}{2\epsilon_0}\left(\sqrt{R^2 + z^2} - \left|z\right|\right)
$$

積分很簡單，上限減下限（[▶ 45:25](https://youtu.be/212WOjcg9ag?t=2725)）。取負梯度得靜電場，請大家自己回去驗算。

> 以下**不是逐字稿內容**，是驗算（$z > 0$）：
> $$
> \vec{E} = -\frac{\partial V}{\partial z}\vec{e}_z = \frac{\sigma}{2\epsilon_0}\left(1 - \frac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z
> $$
> 和例題三更正後的答案一致（第 023 集 §1.2）。

### 4.3 再玩一次：$R\to\infty$ 也發散

[▶ 45:25](https://youtu.be/212WOjcg9ag?t=2725)

讓圓盤半徑 $R\to+\infty$，問題變成整個 $xy$ 平面上均勻布滿靜電荷（例題六）（[▶ 45:58](https://youtu.be/212WOjcg9ag?t=2758)）。直接取極限：

$$
V\left(\text{P}\right) = \frac{\sigma}{2\epsilon_0}\left(\sqrt{R^2 + z^2} - \left|z\right|\right)\ \xrightarrow{R\to\infty}\ \pm\infty
$$

**發散掉**：$\sigma > 0$ 發散到 $+\infty$，$\sigma < 0$ 發散到 $-\infty$（[▶ 46:28](https://youtu.be/212WOjcg9ag?t=2788)、[▶ 46:59](https://youtu.be/212WOjcg9ag?t=2819)）。

**現在不要覺得奇怪**，我們知道為什麼：

- 電荷分佈的空間範圍不是有限的：沿 $x$、$y$ 無限，沿 $z$ 有限——「三分之一有限，三分之二無限」，不切實際（[▶ 47:29](https://youtu.be/212WOjcg9ag?t=2849)）。
- 不符合 Helmholtz 定理成立的前提。得到表述五的過程用了 Helmholtz 定理最後的式子，應該尊重它的前提才能用。現在硬把它用在這裡，「其實是自打嘴巴」（[▶ 48:03](https://youtu.be/212WOjcg9ag?t=2883)）。

**處理方法還是一樣**（[▶ 48:33](https://youtu.be/212WOjcg9ag?t=2913)）：先讓 $R$ 有限，取完負梯度，再取 $R\to\infty$。這一步一樣牽涉到積分和偏微分能不能交換順序：先取 $R\to\infty$，積分發散，偏微分和積分的順序就不可以顛倒，「一發散就死在這裡」（[▶ 49:04](https://youtu.be/212WOjcg9ag?t=2944)、[▶ 49:36](https://youtu.be/212WOjcg9ag?t=2976)）。先讓它有限，積分收斂，偏微分可以拿進去；偏微分完再取極限。

【口頭】「不要讓數學系的人知道我們物理系的人這麼玩……至少從物理系的觀點可以解決問題，數學系的人對這一招還是不高興，但我們先不要管。」（[▶ 49:36](https://youtu.be/212WOjcg9ag?t=2976)、[▶ 50:08](https://youtu.be/212WOjcg9ag?t=3008)）

> 以下**不是逐字稿內容**，是推論的驗證：$R$ 有限時已得 $\vec{E} = \dfrac{\sigma}{2\epsilon_0}\left(1 - \dfrac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z$，再取 $R\to\infty$ 得 $\dfrac{\sigma}{2\epsilon_0}\vec{e}_z$，和例題六一致。發散的 $\dfrac{\sigma}{2\epsilon_0}\sqrt{R^2 + z^2} \approx \dfrac{\sigma R}{2\epsilon_0}$ 對 $z$ 的導數 $\to 0$，留下的 $-\dfrac{\sigma}{2\epsilon_0}\left|z\right|$ 給出正確的場。

---

## 5. 本集重點整理

[▶ 50:08](https://youtu.be/212WOjcg9ag?t=3008)

時間有點超過，講到例題九為止。

1. **例題八、九用來強調**：先算靜電位再取負梯度得靜電場，比直接算靜電場這條路稍微優越一點（[▶ 50:41](https://youtu.be/212WOjcg9ag?t=3041)）。
2. **順便見識**：遇到 Helmholtz 定理前提不成立的情況，會出現很奇怪的事情（靜電位發散）。現在至少要覺得不奇怪，知道為什麼會出問題。
3. 怎麼很嚴格地解決，「我們物理系的人可能還是不會」；但物理上怎麼解決我們知道：**先不要急著趨近於正無窮大，先進來偏微分，偏微分完以後再取正無窮大**（[▶ 51:11](https://youtu.be/212WOjcg9ag?t=3071)）。

---

## 6. 一頁速查表

### 解題工具

| 工具 | 什麼時候用 | 關鍵一步 |
|---|---|---|
| 方法三（高斯定律）＋對稱性 | 球、圓柱、平面對稱 | 平面：各向同性 → 無平行分量；平移不變 → 只是 $z$ 的函數；鏡射 → $\left|E_z\right|$ 只是 $\left|z\right|$ 的函數；用方法二看方向 |
| 方法五（先算 $V$ 再 $-\nabla$） | 直接積分算場時 | $V$ 是純量，直接相加，沒有 $\cos\theta$ 投影因子的問題；方向由梯度給出 |
| 附加常數 $C$ | 表述五 | 只有 $V$ 的變化量有物理意義，取 $C = 0$ |
| 電荷分佈延伸到無限遠 | 無限長直線、無限大平面 | Helmholtz 前提不成立，$V$ 的積分發散 → **先有限、取完梯度、最後取極限** |
| 交換偏微分與積分 | $\dfrac{\partial}{\partial s}\displaystyle\int\cdots dz' = \int\dfrac{\partial}{\partial s}\cdots dz'$ | 要求積分收斂；發散時不能交換 |

### 本集結果（SI 制，$C = 0$）

| 電荷分佈 | 靜電位 $V$ | 靜電場 $\vec{E} = -\nabla V$ |
|---|---|---|
| 無限大平面 $\sigma$（例題六） | （直接積分發散） | $\dfrac{\sigma}{2\epsilon_0}\mathrm{sgn}\left(z\right)\vec{e}_z$ |
| 線段 $2L$，中垂線距離 $s$（例題七） | $\dfrac{\lambda}{2\pi\epsilon_0}\ln\dfrac{L + \sqrt{s^2 + L^2}}{s}$ | $\dfrac{1}{4\pi\epsilon_0}\dfrac{2\lambda L}{s\sqrt{s^2 + L^2}}\vec{e}_s$ |
| 無限長直線（例題八） | 發散；$L \gg s$ 時 $\approx -\dfrac{\lambda}{2\pi\epsilon_0}\ln s + \text{（發散常數）}$ | 先有限再取極限：$\dfrac{\lambda}{2\pi\epsilon_0 s}\vec{e}_s$ |
| 圓環半徑 $r$，軸上 $z$（例題九） | $\dfrac{\lambda r}{2\epsilon_0\sqrt{r^2 + z^2}}$ | $\dfrac{\lambda r z}{2\epsilon_0\left(r^2 + z^2\right)^{3/2}}\vec{e}_z$ |
| 圓盤半徑 $R$，軸上 $z$（例題九） | $\dfrac{\sigma}{2\epsilon_0}\left(\sqrt{R^2 + z^2} - \left|z\right|\right)$ | $\dfrac{\sigma}{2\epsilon_0}\left(1 - \dfrac{z}{\sqrt{R^2 + z^2}}\right)\vec{e}_z$（$z > 0$） |

積分公式：$\displaystyle\int\sec\theta\,d\theta = \ln\left|\sec\theta + \tan\theta\right|$；代換 $z' = s\tan\theta$。

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 先算靜電位再取負梯度 | 第 025 集（9-1 電偶極）起 |
| 靜電位的附加常數、只有變化量有意義 | 靜電位能（第 026–027 集） |
| 無限大平面 $\sigma/\left(2\epsilon_0\right)$ | 界面上的連接條件、導體（第 028–029 集） |

---

## 附：本集一句話總結

> **對稱性榨乾後高斯定律一步得出無限大平面的 $\sigma/\left(2\epsilon_0\right)$；直接積分時先算純量的靜電位再取負梯度比較不會錯，但電荷延伸到無限遠時 Helmholtz 前提不成立、靜電位會發散，這時要先讓尺寸有限、取完梯度、最後才取極限。**

---

## ⚠️ 待確認清單

1. [▶ 18:07](https://youtu.be/212WOjcg9ag?t=1087) 學生對例題七板書係數的提問（「$2\lambda$」「$\lambda L$」），逐字稿聽不清問的是哪個因子；老師的回答是 $\rho\,d^3 r' = \lambda\,dz'$，「沒有多的」。

---

*筆記依據中興大學物理系「電磁學（一）」8-3 錄影逐字稿（whisper large-v3-turbo，51:36）與課本 Griffiths Introduction to Electrodynamics 4th Ed. Example 2.5、§2.3、Problems 2.22、2.25 整理。*
