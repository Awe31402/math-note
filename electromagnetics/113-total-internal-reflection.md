---
course: 電磁學（三）（中興大學物理系）
episode: 113
lecture: 電磁學（三）5-1 全反射
date: 2021-10-22（YouTube 上傳日）
video: https://youtu.be/_8v5undD1vI
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3 司乃耳定律延伸（Problem 9.39 消逝波與全反射，pp. 433–435，PDF pp. 452–454）
---

# 第 113 集 · 電磁學（三）5-1：全反射（臨界角 $\theta_c$、複數波向量與純虛數 $\cos\theta_2$、沿界面傳播指數衰減的消逝波、穿透深度 $\delta$、全反射折射波「非橫波」之深層原因）[▶ 影片](https://youtu.be/_8v5undD1vI)

← 上一集：[112（電磁波在絕緣介質之交界面上的入反折射（續完））](112-fresnel-equations-brewster-angle-reflection-transmission.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[114（全反射（續））](114-total-internal-reflection-continued.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 113 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（59:30，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.3.3 / Prob. 9.40（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（符號避誤導建議、無邊界橫波 vs. 有邊界非橫波反思）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集有多段安靜板書／學生提問空檔出現 whisper 幻覺字幕（`08:20–09:50`、`14:08–17:20`、`25:28–26:20`、`32:17–34:15`、`42:12–42:40`、`45:31–48:55`、`59:25` 出現「中文字幕志愿者 李宗盛／杨栋梁」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「谢谢观看」「以上で終わります」等），正文略過。其餘聽錯：「光疏／光密介質」→ 光输／书界值／密界值、「臨界角 $\theta_c$」→ 零界值／零介质、「$\arcsin$」→ oxine／Oxine、「餘弦」→ 余显、「純虛數」→ 纯叙述／存虚数、「複數值向量」→ 负数值向量、「$\varepsilon_2$」→ Y2、「$k''$」→ K两撇／K两铁、「簡諧振盪」→ 剪辑震荡／减辙震荡、「穿透深度 $\delta$」→ 穿透深度 delta、「$\kappa$」→ 小写的 kappa、「倒數」→ 导数、「法拉第定律」→ 法拉底定律、「橫波」→ 恒波。

---

## 本集概要

1. **全反射條件與第一怪現象（$\sin\theta_2 > 1$）**：電磁波由**光密絕緣介質（$n_1$）向光疏絕緣介質（$n_2 < n_1$）**入射，當入射角 $\theta_1$ 超過**臨界角 $\theta_c = \arcsin\left(\frac{n_2}{n_1}\right)$** 時，司乃耳定律給出 $\sin\theta_2 = \frac{n_1}{n_2}\sin\theta_1 > 1$。講者強烈建議：此時 $\theta_2$ 已喪失幾何角度意義，勿再把 $\sin\theta_2$、$\cos\theta_2$ 視為某角度之三角函數，應直接改寫成含 $\frac{n_1}{n_2}\sin\theta_1$ 的明確實／虛數式以免誤導。
2. **複數波向量與消逝波圖像**：由 $\sin^2\theta_2 + \cos^2\theta_2 = 1$ 推得 $\cos\theta_2$ 成為純虛數 $i\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}$，使折射波波向量 $\vec{k}''$ 之 $z$ 分量變為純虛數 $i\kappa$，折射波化為 $\vec{E}_{\text{折}0}e^{-\kappa z}e^{i\left(k''_x x - \omega t\right)}$——**純沿平行界面的 $+x$ 方向傳播、毫無往 $+z$ 深入傳播的波動成分，且振幅隨深入距離 $z$ 呈指數衰減**。
3. **穿透深度（Penetration Depth）**：定義振幅衰減至表面處 $e^{-1}$ 倍時的深入距離 $\delta \equiv \frac{1}{\kappa}$（量綱為長度）。
4. **第二怪現象：全反射折射波「非橫波」**：在 $\vec{E}_{\text{入}} \parallel \text{POI}$ 偏振下，折射波沿 $+x$ 方向傳播卻具有非零的 $E_x$ 縱向分量（並留習題證明 $\vec{E}_{\text{入}} \perp \text{POI}$ 時磁場有非零 $H_x$ 分量），故**兩種偏振之全反射折射波皆非橫波**！追根溯源，先前「電磁波必為橫波」是在無邊界條件的無限大無源區所得；一旦施加界面連接條件，波場受額外約束而不為純橫波完全不足為奇。

---

## 1. 全反射條件、臨界角 $\theta_c$ 與第一怪現象

[▶ 00:00](https://youtu.be/_8v5undD1vI?t=0)

- **設定**：沿用前幾集直角座標系——下方為**光密絕緣介質 1（折射率 $n_1$）**，上方為**光疏絕緣介質 2（折射率 $n_2 < n_1$）**；$xy$ 平面（$z = 0$）為交界面（或切平面），$+z$ 軸由介質 1 指向介質 2，$xz$ 平面為入射平面（POI），$+y$ 軸垂直黑板指入。
- **司乃耳折射定律改寫** [▶ 02:35](https://youtu.be/_8v5undD1vI?t=155)：
  $$\sin\theta_2 = \frac{n_1}{n_2}\sin\theta_1 \qquad \left(\frac{n_1}{n_2} > 1\right)$$
- **臨界角（critical angle）$\theta_c$** [▶ 03:40](https://youtu.be/_8v5undD1vI?t=220)：因 $0 < \frac{n_2}{n_1} < 1$，必存在唯一銳角：
  $$\theta_c \equiv \arcsin\left(\frac{n_2}{n_1}\right) \qquad \left(\text{即 }\sin\theta_c = \frac{n_2}{n_1}\right)$$
  - 若 $0 \le \theta_1 < \theta_c$（$\theta_1 = 0$ 為垂直入射）：$0 \le \sin\theta_2 < 1$，一切正常折射。
  - 若 **$\theta_1 > \theta_c$**：$\sin\theta_1 > \sin\theta_c = \frac{n_2}{n_1}$，導致**第一怪現象** [▶ 05:49](https://youtu.be/_8v5undD1vI?t=349)：
    $$\sin\theta_2 = \frac{n_1}{n_2}\sin\theta_1 > 1$$
- 【口頭】**避免誤導的記號建議** [▶ 10:20](https://youtu.be/_8v5undD1vI?t=620)：
  - 當 $\theta_1 > \theta_c$ 時，**$\theta_2$ 已經完全喪失幾何角度的意義**（沒有任何實角度的正弦會大於 1），此時若仍寫 $\sin\theta_2$ 僅能視為純數學記號；
  - 為免心理上被誤導，講者強烈建議凡遇 $\sin\theta_2$ 處一律直接改寫為一切正常、無誤導風險的 $\frac{n_1}{n_2}\sin\theta_1$！

---

## 2. 複數波向量 $\vec{k}''$ 與沿界面傳播之衰減折射波

[▶ 17:29](https://youtu.be/_8v5undD1vI?t=1049)

在複數表示法下（真實物理場最後一步取實部），反射波一切正常（$\theta_1' = \theta_1$），怪現象集中於**折射波** $\vec{E}_{\text{折}}\left(\vec{r}, t\right) = \vec{E}_{\text{折}0}\,e^{i\left(\vec{k}''\cdot\vec{r} - \omega t\right)}$：

### 2.1 $\cos\theta_2$ 變為純虛數與複波向量 $\vec{k}''$

[▶ 20:38](https://youtu.be/_8v5undD1vI?t=1238)

- 折射波波向量落於 $xz$ 平面（$k''_y = 0$），分量為 $k''_x = k''\sin\theta_2$、$k''_z = k''\cos\theta_2$，其中兩介質皆絕緣（$\varepsilon_2, \mu_2 > 0$ 皆實數），故 $k'' = \omega\sqrt{\varepsilon_2\mu_2}$ 仍為正實數。
- 由恆等式 $\sin^2\theta_2 + \cos^2\theta_2 = 1$，因 $\sin\theta_2 = \frac{n_1}{n_2}\sin\theta_1 > 1$，立得 $\cos^2\theta_2 = 1 - \sin^2\theta_2 < 0$，故 **$\cos\theta_2$ 成為純虛數**：
  $$\cos\theta_2 = i\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}$$
  （同樣建議直接寫右式、勿再寫 $\cos\theta_2$ 以免誤導！）
- 於是折射波波向量 $\vec{k}''$ 成為**複數值向量**（$x$ 分量為實數，$z$ 分量為純虛數）[▶ 26:28](https://youtu.be/_8v5undD1vI?t=1588)：
  $$\vec{k}'' = k''\left(\frac{n_1}{n_2}\sin\theta_1\right)\vec{e}_x + i\,k''\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}\,\vec{e}_z \equiv k''_x\,\vec{e}_x + i\kappa\,\vec{e}_z$$
  其中定義正實衰減常數（希臘字母小寫 $\kappa$，勿與 $k$ 混淆）[▶ 44:52](https://youtu.be/_8v5undD1vI?t=2692)：
  $$\kappa \equiv k''\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1} = \omega\sqrt{\varepsilon_2\mu_2}\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1} > 0$$

### 2.2 折射波的物理圖像與穿透深度 $\delta$

[▶ 29:04](https://youtu.be/_8v5undD1vI?t=1744), [▶ 34:17](https://youtu.be/_8v5undD1vI?t=2057)

將 $\vec{k}''\cdot\vec{r} = k''_x x + i\kappa z$ 代入相位因子（注意 $i\cdot i = -1$！）：
$$\vec{E}_{\text{折}}\left(\vec{r}, t\right) = \left(\vec{E}_{\text{折}0}\,e^{-\kappa z}\right)e^{i\left(k''_x x - \omega t\right)}$$

- **波傳播行為（表面行波＋指數衰減振幅）**：
  - 振盪傳播因子 $e^{i\left(k''_x x - \omega t\right)}$ 顯示折射波**純粹沿 $+x$ 方向（平行於交界面！）**作單頻平面行波傳播，**完全沒有沿 $+z$ 方向深入疏介質內部的波動傳播成分**；
  - 在疏介質內每一層不同深度（$z = 0, 0.1, 0.2, \dots$）上，波皆平行界面向 $+x$ 方向前進，但有效振幅 $\vec{E}_{\text{折}0}\,e^{-\kappa z}$ 隨深入距離 $z$ 呈**指數急劇衰減**；
  - 由此直覺預見：折射波並未將能量往 $+z$ 深入帶走，入射波能量全部被反射回密介質（嚴謹能量計算留待下集第 114 集）。
- **穿透深度（penetration depth）$\delta$** [▶ 42:42](https://youtu.be/_8v5undD1vI?t=2562)：定義為折射波振幅衰減至界面處之 $e^{-1} \approx \frac{1}{2.718282}$ 倍時深入疏介質的深度 $z$：
  $$\delta \equiv \frac{1}{\kappa} = \frac{1}{k''\sqrt{\left(\frac{n_1}{n_2}\sin\theta_1\right)^2 - 1}}$$
  （量綱檢驗：$\left[\kappa\right] = \left[k''\right] = \text{長度}^{-1} \implies \left[\delta\right] = \text{長度}$。）

---

## 3. 第二怪現象：全反射折射波「非橫波」與深層反思

[▶ 49:01](https://youtu.be/_8v5undD1vI?t=2941)

1. **情況二偏振（$\vec{E}_{\text{入}} \parallel \text{POI}$）示範**：
   - 法拉第連接條件（$E_x$ 連續）：$\left(E_{\text{入}0} - E_{\text{反}0}\right)\cos\theta_1 = E_{\text{折}0}\cos\theta_2$；
   - 此式源自麥克斯韋方程組，無論 $\cos\theta_2$ 為實數或純虛數（且非零），**必須嚴格作為數學恆等式成立**！
   - 求解後可得折射振幅 $E_{\text{折}0} \neq 0$，因此折射波電場在 $+x$ 方向有**非零分量 $E_{\text{折},x}$**；
   - 然而折射波的傳播方向正是 **$+x$ 方向**！波沿 $+x$ 傳播、電場卻有 $x$ 分量（縱向分量）$\implies$ **全反射發生時，折射波不再是橫波！**
2. **課後習題（情況一偏振 $\vec{E}_{\text{入}} \perp \text{POI}$）** [▶ 53:14](https://youtu.be/_8v5undD1vI?t=3194)：
   - 當 $\vec{E}_{\text{入}} \perp \text{POI}$ 時，折射波電場僅有 $y$ 分量看似橫波；請自行分析此時折射波的**磁場 $\vec{H}_{\text{折}}$**，會發現它具有非零的 **$x$ 分量**——因此在此偏振下全反射折射波**照樣不是橫波**！
3. **【口頭】物理根源反思：為什麼之前說「電磁波是橫波」，現在卻不是？** [▶ 55:19](https://youtu.be/_8v5undD1vI?t=3319)
   - 回顧第二週（[第 105–106 集](105-wave-equation-in-source-free-region.md)）得出橫波結論的前提：當時探討的是**極廣大無源區，邊界遠在天邊，完全沒有施加邊界條件或界面連接條件**！
   - 一旦問題涉及交界面或邊界，地位等同於麥克斯韋方程的**邊界／連接條件**就會對電磁波施加額外限制，從而迫使波場出現沿傳播方向的縱向分量，不再是純橫波。
   - **點破直覺**：「反而是當初沒加任何邊界條件才得出純橫波的結論比較特別；現在受到界面連接條件限制而不再是橫波，一點也不奇怪！」

（本集時間已超，全反射能量與相位變化等剩餘討論留待下集第 114 集收尾。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」5-1 錄影逐字稿（whisper large-v3-turbo，59:30）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.3.3 整理。*
