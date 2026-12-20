---
course: 電磁學（三）（中興大學物理系）
episode: 123
lecture: 電磁學（三）8-2 橫向場與縱向場
date: 2021-11-23（YouTube 上傳日）
video: https://youtu.be/njtkYzQe0hk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1 Wave Guides（pp. 425–427，Eqs. 9.176–9.181，縱／橫向麥克斯韋方程分解與二維亥姆霍茲方程）（PDF pp. 444–446）
---

# 第 123 集 · 電磁學（三）8-2：橫向場與縱向場（縱／橫向算符與場量分解、四條無源單頻麥克斯韋方程之縱橫拆解與等價變形、行波猜解與二維亥姆霍茲方程降維）[▶ 影片](https://youtu.be/njtkYzQe0hk)

← 上一集：[122（波導管）](122-waveguides-introduction.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[124（波導管內單頻電磁行波的一般式）](124-general-form-of-waveguide-modes.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 123 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（49:55，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充（算符雙重性格、降維優勢）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集數段安靜板書／學生發問空檔出現 whisper 幻覺字幕（`14:33–15:30`、`23:33–25:00`、`27:30–28:00`、`30:18–33:15`、`38:48–39:15` 出現「感谢观看／谢谢大家」「优优独播剧场」「中文字幕志愿者 杨栋梁／杨茜茜」「發酵白」「iquita」等），正文略過。其餘聽錯：「縱向（Longitudinal, $L$）」→ 中向／综向、「橫向（Transverse, $T$）」→ 横向、「倒三角算符」→ 倒三角钻斧／算幅、「無源」→ 无元／无原／无人、「冷次定律」→ 冷次定律（正確）、「共振腔」→ 共振枪、「駐波解」→ 铸波解、「簡諧振盪」→ 减斜震荡／剪辑震荡、「$\vec{r}_T$」→ RT、「亥姆霍茲方程」→ Helm-Holtz／M-post function、「維數」→ 为数。

---

## 本集概要

為系統求解任意截面柱形中空波導管內的電磁行波，本集建立一套極具威力的**縱向（Longitudinal, $L$）／橫向（Transverse, $T$）分解形式系統**：
1. **場量與算符之縱／橫分解**：沿波導管軸線（$+z$ 軸，$\vec{e}_L = \vec{e}_z$）與橫截面（$xy$ 平面）拆解 $\vec{E}, \vec{B}, \nabla, \vec{r}$ 並整理基礎內／外積法則。
2. **四條無源單頻麥克斯韋方程之縱橫分解**：將無源高斯定律、磁高斯定律、法拉第定律與安培定律完整拆成縱向式與橫向式，並示範兩招關鍵向量變形（同取 $\vec{e}_L\cdot$ 與由左向右同取 $\vec{e}_L\times$），為第 124 集「以縱向場 $E_z, B_z$ 直接表達所有橫向場 $\vec{E}_T, \vec{B}_T$」鋪平道路。
3. **行波猜解與三維 $\to$ 二維亥姆霍茲方程降維**：代入沿 $+z$ 軸傳播之單頻行波因子 $e^{i\left(k_z z - \omega t\right)}$，配合拉普拉斯算符之縱橫分離 $\nabla^2 = \nabla_T^2 + \frac{\partial^2}{\partial z^2}$（直角與圓柱座標均適用），消去 $z$ 變數將原本 3 維亥姆霍茲方程降維為**橫向平面上的二維亥姆霍茲方程** $\left(\nabla_T^2 + k_T^2\right)\begin{pmatrix}\vec{E}\left(\vec{r}_T\right) \\ \vec{B}\left(\vec{r}_T\right)\end{pmatrix} = \vec{0}$，其中 $k_T^2 \equiv k^2 - k_z^2 > 0$。

---

## 1. 縱向（$L$）與橫向（$T$）之場量、算符分解與基礎運算

[▶ 00:00](https://youtu.be/njtkYzQe0hk?t=0)

- **方向定義與記號**：
  - **縱向（Longitudinal，記號 $L$）**：波導管軸線方向，慣例選為 $+z$ 軸；單位向量記為 $\vec{e}_L = \vec{e}_z$（本課程兩記號混用）；
  - **橫向（Transverse，記號 $T$）**：與軸線垂直的橫截面（$xy$ 平面），具兩個線性獨立方向（可採直角座標 $\left(x, y\right)$ 或平面極座標 $\left(s, \phi\right)$）。
- **全面分解**：
  $$\vec{E} = \vec{E}_T + E_z\vec{e}_L, \qquad \vec{B} = \vec{B}_T + B_z\vec{e}_L, \qquad \nabla = \nabla_T + \vec{e}_L\frac{\partial}{\partial z}, \qquad \vec{r} = \vec{r}_T + z\vec{e}_L$$
- **四條基礎向量性質** [▶ 02:06](https://youtu.be/njtkYzQe0hk?t=126)：
  1. 任意橫向向量與 $\vec{e}_L$ 正交：$\vec{e}_L\cdot\vec{A}_T = 0$；
  2. 任意向量與 $\vec{e}_L$ 取內積可抽取出縱向純量分量：$\vec{e}_L\cdot\vec{A} = A_z$；
  3. 兩個橫向向量作外積，結果必落於**縱向**（如 $\nabla_T\times\vec{E}_T \parallel \vec{e}_L$）；
  4. 橫向向量與 $\vec{e}_L$ 作外積，結果必落於**橫向**（如 $\vec{e}_L\times\vec{A}_T \perp \vec{e}_L$）。

---

## 2. 四條無源單頻麥克斯韋方程之縱／橫分解與等價變形

[▶ 05:20](https://youtu.be/njtkYzQe0hk?t=320) 在無源區單頻複數表示法下（時間因子 $e^{-i\omega t}$，故 $\frac{\partial}{\partial t} \to -i\omega$）：

### 2.1 兩條無源散度方程

因交叉內積為零，立得：
$$\nabla\cdot\vec{E} = 0 \implies \nabla_T\cdot\vec{E}_T + \frac{\partial E_z}{\partial z} = 0$$
$$\nabla\cdot\vec{B} = 0 \implies \nabla_T\cdot\vec{B}_T + \frac{\partial B_z}{\partial z} = 0$$

### 2.2 法拉第定律 $\nabla\times\vec{E} = i\omega\vec{B}$ 之分解與兩招改寫

[▶ 06:20](https://youtu.be/njtkYzQe0hk?t=380)

展開 $\left(\nabla_T + \vec{e}_L\frac{\partial}{\partial z}\right)\times\left(\vec{E}_T + E_z\vec{e}_L\right)$（牢記 $\nabla$ 兼具「向量」與「向右偏微」雙重性格！）：
- 第四項 $\vec{e}_L\times\vec{e}_L\frac{\partial E_z}{\partial z} = \vec{0}$ 消失；
- 第三項 $\nabla_T\times\left(E_z\vec{e}_L\right)$ 顛倒外積順序加一負號，清楚改寫為 $-\vec{e}_L\times\nabla_T E_z$；
- 存活三項與右側 $i\omega\left(\vec{B}_T + B_z\vec{e}_L\right)$ 分別比對**縱向分量**與**橫向分量**：
  $$\begin{cases} \nabla_T\times\vec{E}_T = i\omega B_z\,\vec{e}_L & \text{（縱向部分）} \\[6pt] \vec{e}_L\times\dfrac{\partial\vec{E}_T}{\partial z} - \vec{e}_L\times\nabla_T E_z = i\omega\vec{B}_T & \text{（橫向部分）} \end{cases}$$

**極具威力的兩招等價改寫** [▶ 16:03](https://youtu.be/njtkYzQe0hk?t=963)：
1. **縱向式左右同取 $\vec{e}_L\cdot$**（利用 $\vec{e}_L\cdot\vec{e}_L = 1$）：
   $$\vec{e}_L\cdot\left(\nabla_T\times\vec{E}_T\right) = i\omega B_z$$
2. **橫向式左右由左向右同取 $\vec{e}_L\times$**，並運用三重外積 $\vec{e}_L\times\left(\vec{e}_L\times\vec{V}_T\right) = \left(\vec{e}_L\cdot\vec{V}_T\right)\vec{e}_L - \left(\vec{e}_L\cdot\vec{e}_L\right)\vec{V}_T = -\vec{V}_T$：
   $$-\frac{\partial\vec{E}_T}{\partial z} + \nabla_T E_z = i\omega\left(\vec{e}_L\times\vec{B}_T\right)$$

### 2.3 無源安培定律 $\nabla\times\vec{B} = -i\omega\varepsilon\mu\vec{E}$ 之分解與改寫

[▶ 22:05](https://youtu.be/njtkYzQe0hk?t=1325), [▶ 25:03](https://youtu.be/njtkYzQe0hk?t=1503) 推導技巧與法拉第定律完全一致（將 $\vec{E} \to \vec{B}$、$i\omega \to -i\omega\varepsilon\mu$），得：
$$\begin{cases} \nabla_T\times\vec{B}_T = -i\omega\varepsilon\mu E_z\,\vec{e}_L &\Longleftrightarrow\quad \vec{e}_L\cdot\left(\nabla_T\times\vec{B}_T\right) = -i\omega\varepsilon\mu E_z \\[6pt] \vec{e}_L\times\dfrac{\partial\vec{B}_T}{\partial z} - \vec{e}_L\times\nabla_T B_z = -i\omega\varepsilon\mu\vec{E}_T &\Longleftrightarrow\quad -\dfrac{\partial\vec{B}_T}{\partial z} + \nabla_T B_z = -i\omega\varepsilon\mu\left(\vec{e}_L\times\vec{E}_T\right) \end{cases}$$

---

## 3. 沿軸線行波猜解與二維亥姆霍茲方程降維

[▶ 33:18](https://youtu.be/njtkYzQe0hk?t=1998)

### 3.1 行波猜解形式

波導管探討沿軸線 $+z$ 方向傳播之單頻電磁**行波**（未來共振腔才改探討駐波），故猜解中所有場量對 $z$ 與 $t$ 的依賴均具行波指數因子：
$$\vec{E}\left(\vec{r}, t\right) = \vec{E}\left(\vec{r}_T\right)e^{i\left(k_z z - \omega t\right)}, \qquad \vec{B}\left(\vec{r}, t\right) = \vec{B}\left(\vec{r}_T\right)e^{i\left(k_z z - \omega t\right)}$$
其中 $\vec{r}_T$ 為橫截面上的二維位置向量（直角座標即 $\left(x, y\right)$，極座標即 $\left(s, \phi\right)$）。

### 3.2 拉普拉斯算符縱／橫分離與二維亥姆霍茲方程

[▶ 39:18](https://youtu.be/njtkYzQe0hk?t=2358)

- **拉普拉斯算符分離**：
  - 直角座標：$\nabla^2 = \underbrace{\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2}}_{\equiv\,\nabla_T^2} + \frac{\partial^2}{\partial z^2} = \nabla_T^2 + \frac{\partial^2}{\partial z^2}$；
  - 課後習題（三維圓柱座標）：驗證圓柱座標下同樣可分離為 $\nabla^2 = \nabla_T^2 + \frac{\partial^2}{\partial z^2}$，其中 $\nabla_T^2 = \frac{1}{s}\frac{\partial}{\partial s}\left(s\frac{\partial}{\partial s}\right) + \frac{1}{s^2}\frac{\partial^2}{\partial\phi^2}$！
- **代入三維亥姆霍茲方程** $\left(\nabla^2 + k^2\right)\begin{pmatrix}\vec{E} \\ \vec{B}\end{pmatrix} = \vec{0}$（$k = \omega\sqrt{\varepsilon\mu} > 0$，實為 6 條純量方程）：
  - 對 $z$ 偏微兩次帶下因子 $\left(i k_z\right)^2 = -k_z^2$，消去共同指數因子 $e^{i k_z z}$，定義橫向波數平方 $k_T^2 \equiv k^2 - k_z^2$，即得**降維後的二維亥姆霍茲方程**：
    $$\left(\nabla_T^2 + k_T^2\right)\begin{pmatrix}\vec{E}\left(\vec{r}_T\right) \\ \vec{B}\left(\vec{r}_T\right)\end{pmatrix} = \vec{0}, \qquad k_T^2 \equiv k^2 - k_z^2$$
- **行波條件與降維意義** [▶ 45:51](https://youtu.be/njtkYzQe0hk?t=2751)：
  - 欲使波沿 $z$ 軸傳播且橫向平面呈振盪形式以滿足管壁邊界條件，須滿足 **$k_T^2 = k^2 - k_z^2 > 0$**（即 $k^2 > k_z^2$）；
  - 經此化簡，空間自變數由三維 $\left(x, y, z\right)$ 成功**降維為橫截面上的二維問題 $\vec{r}_T$**，大幅降低求解難度！

（下集第 124 集將把 $\frac{\partial}{\partial z} \to i k_z$ 代入 §2 縱橫方程，推出以縱向場 $E_z, B_z$ 直接求出所有橫向場 $\vec{E}_T, \vec{B}_T$ 的一般式，並區分 TM、TE、TEM 波型。）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」8-2 錄影逐字稿（whisper large-v3-turbo，49:55）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.1 整理。*
