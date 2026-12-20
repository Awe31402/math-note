---
course: 電磁學（一）（中興大學物理系）
episode: 3
lecture: 電磁學（一）1-3 數學工具（位置向量和場的概念）
date: 2020-09-08（YouTube 上傳日）
video: https://youtu.be/PgjRQ1Z9H9U
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.3（p. 7）、§1.1.4（p. 8）、§1.2.4 Fig. 1.18（p. 17）（PDF pp. 26–27, 36）
---

# 第 3 集 · 電磁學（一）1-3：三重積的幾何意義、位置向量與場的概念 [▶ 影片](https://youtu.be/PgjRQ1Z9H9U)

← 上一集：[002（向量代數）](002-vector-algebra.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[004（三維空間一般座標系）](004-general-curvilinear-coordinates-and-scale-factors.md) →

> **課程**：電磁學（一）（Electromagnetism I），國立中興大學物理學系 — 第 3 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單）
> **來源**：YouTube 錄影逐字稿（53:10，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §1.1.3–1.1.4、§1.2.4（課本 pp. 7–10, 17；PDF pp. 26–29, 36）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將本集常見術語聽錯如下——「三重積」→ 三重七／三重C／三重機、「純代數」→ 存在數／存在度／存代數、「內積」→ 內計劃、「外積」→ 外計劃、「平行四邊形」→ 平行次邊形、「$\sin\theta$」→ θ的3、「所張開來」→ 所稱開來、「體積」→ 體質、「鈍角」→ 頓角、「$\vec{B}\times\vec{C}$」→ b±c、「矩形體（長方體）」→ 舉行體、「線段元／面積元／體積元」→ 線段圓／面積圓／體積圓、「$\vec{r}$ 向量」→ 小二向量、「直角／球／圓柱座標系」→ 執照／求／原住坐標系、「座標系」→ 坐標器、「質點」→ 指點、「時刻 $t$」→ 10克T／七十課、「$\Delta$（delta）」→ 道三、「趨近於零」→ 趨近於臨正、「高次項」→ 高次向、「純量」→ 存量／純亮、「向量」→ 向亮、「靜場」→ 進場／進廠、「時變場」→ 十變場／實變廠／識變場、「靜電場／靜磁場」→ 進電廠／進磁場、「電場」→ 電廠、「瞬間速度」→ 分間速度、「速度場」→ 速度廠、「大一普物」→ 大一普悟、「三維空間」→ 三圍空間、「二維向量場」→ 那樣為向量場、「無窮多張」→ 無穷夺照、「課本第十七頁」→ 課本的第十七點／第十起點、「力矩」→ 力距、「停一下」→ 評一上。另外 `23:45–25:45`、`40:27–41:27` 兩段休息／板書空檔出現的「中文字幕志愿者 杨栋梓／李宗盛」「中文字幕——YK」「雞翹」等為 whisper 靜音幻覺字幕，正文略過。

> 這一集先把上一集用**純代數**得到的三重積性質，改從**幾何**來看：$\left|\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)\right|$ 是三個向量張開的平行六面體體積，並用一個粉筆盒解釋為什麼循環排列不改變數值（下一單元的體積元會用到）。接著定義**位置向量**、**位移向量**，強調向量可以**獨立於座標系而存在**，並說明 $d\vec{r} = \vec{v}\,dt$ 只在無窮短時段才成立。最後定義**場**（物理量在時空中的分布），依「是否為 $t$、$x,y,z$ 的函數」與「物理量本身是純量或向量」兩種標準分類，並示範怎麼在平面上**描繪靜向量場與時變向量場**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 三重積的幾何意義](#1-三重積的幾何意義)
  - [1.1 叉積的長度是平行四邊形面積](#11-叉積的長度是平行四邊形面積)
  - [1.2 $\left|\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)\right|$ 是平行六面體體積（要加絕對值）](#12-三重積的絕對值是平行六面體體積要加絕對值)
  - [1.3 用粉筆盒看循環排列不變](#13-用粉筆盒看循環排列不變)
- [2. 位置向量](#2-位置向量)
  - [2.1 定義：選定原點後，點與位置向量一一對應](#21-定義選定原點後點與位置向量一一對應)
  - [2.2 向量可以獨立於座標系而存在](#22-向量可以獨立於座標系而存在)
- [3. 位移向量與瞬間速度](#3-位移向量與瞬間速度)
  - [3.1 位移向量](#31-位移向量)
  - [3.2 無窮短時段的位移與瞬間速度](#32-無窮短時段的位移與瞬間速度)
  - [3.3 有限時段要用泰勒展開](#33-有限時段要用泰勒展開)
- [4. 場的定義與分類](#4-場的定義與分類)
  - [4.1 定義：物理量在時間與空間上的分布](#41-定義物理量在時間與空間上的分布)
  - [4.2 第一種分類：靜場／時變場、均勻場／非均勻場](#42-第一種分類靜場時變場均勻場非均勻場)
  - [4.3 第二種分類：純量場／向量場](#43-第二種分類純量場向量場)
- [5. 向量場的描繪](#5-向量場的描繪)
  - [5.1 靜向量場：在每個點畫箭頭](#51-靜向量場在每個點畫箭頭)
  - [5.2 時變向量場：每個時刻畫一張](#52-時變向量場每個時刻畫一張)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 三重積的幾何意義：面積、體積、為何要加絕對值 | [▶ 00:00](https://youtu.be/PgjRQ1Z9H9U?t=0) | §1.1.3（p. 7） |
| 用粉筆盒解釋循環排列不變 | [▶ 06:52](https://youtu.be/PgjRQ1Z9H9U?t=412) | §1.1.3（p. 7） |
| 位置向量的定義、獨立於座標系 | [▶ 10:28](https://youtu.be/PgjRQ1Z9H9U?t=628) | §1.1.4（p. 8） |
| 位移向量、$d\vec{r} = \vec{v}\,dt$、泰勒展開 | [▶ 15:08](https://youtu.be/PgjRQ1Z9H9U?t=908) | §1.1.4（p. 8）只有位移的定義 |
| 場的定義與兩種分類 | [▶ 26:15](https://youtu.be/PgjRQ1Z9H9U?t=1575) | 課本未單獨成節 |
| 向量場的描繪（靜場、時變場） | [▶ 41:57](https://youtu.be/PgjRQ1Z9H9U?t=2517) | §1.2.4 Fig. 1.18（p. 17） |

---

## 1. 三重積的幾何意義

[▶ 00:00](https://youtu.be/PgjRQ1Z9H9U?t=0)

上一集（002）用**純代數**的方法，得到了三個向量的**純量三重積（scalar triple product）**的性質：三個向量循環排列，數值不變；點和叉的位置也可以互換。

$$
\vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \vec{B}\cdot\left(\vec{C}\times\vec{A}\right) = \vec{C}\cdot\left(\vec{A}\times\vec{B}\right), \qquad \vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\times\vec{B}\right)\cdot\vec{C}
$$

所以寫三重積時「點放哪、叉放哪」不會有歧義（[▶ 00:30](https://youtu.be/PgjRQ1Z9H9U?t=30)）。這一集改從**幾何**來看同一件事。

### 1.1 叉積的長度是平行四邊形面積

[▶ 01:00](https://youtu.be/PgjRQ1Z9H9U?t=60)

把 $\vec{B}\times\vec{C}$ 看成一個單元。它是一個向量：

- **長度**：$\left|\vec{B}\times\vec{C}\right| = \left|\vec{B}\right|\left|\vec{C}\right|\sin\theta$，$\theta$ 是 $\vec{B}$ 和 $\vec{C}$ 的夾角。
- **方向**：用右手定則決定，和 $\vec{B}$、$\vec{C}$ 都垂直。

**幾何意義**（[▶ 01:34](https://youtu.be/PgjRQ1Z9H9U?t=94)）：把兩個非零向量 $\vec{B}$、$\vec{C}$ 的尾端放在同一點，它們張開一個平行四邊形。

$$
\text{面積} = \text{底} \times \text{高} = \left|\vec{B}\right| \times \left(\left|\vec{C}\right|\sin\theta\right) = \left|\vec{B}\times\vec{C}\right|
$$

### 1.2 三重積的絕對值是平行六面體體積（要加絕對值）

[▶ 03:10](https://youtu.be/PgjRQ1Z9H9U?t=190)

三個向量 $\vec{A}$、$\vec{B}$、$\vec{C}$ 尾端放在同一點，張開一個**平行六面體（parallelepiped）**。三個向量一般不在同一平面，老師盡量畫出立體感（「覺得我畫得不好，你們自己畫」）。

- **底面**：$\vec{B}$、$\vec{C}$ 張開的平行四邊形，面積 $\left|\vec{B}\times\vec{C}\right|$。
- **高**：$\vec{A}$ 在底面法線方向（也就是 $\vec{B}\times\vec{C}$ 方向）上的投影長。設 $\alpha$ 是 $\vec{A}$ 和 $\vec{B}\times\vec{C}$ 的夾角，則高 $= \left|\vec{A}\right|\cos\alpha$。

所以

$$
\vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \left|\vec{A}\right|\left|\vec{B}\times\vec{C}\right|\cos\alpha = \underbrace{\left|\vec{B}\times\vec{C}\right|}_{\text{底面積}} \times \underbrace{\left|\vec{A}\right|\cos\alpha}_{\text{高}}
$$

**小心符號**（[▶ 04:43](https://youtu.be/PgjRQ1Z9H9U?t=283)）：

- 如果 $\vec{A}$ 和 $\vec{B}\times\vec{C}$ 在底面同一側，$\alpha$ 是銳角，$\cos\alpha > 0$，上式就是體積。
- 如果 $\vec{A}$ 在另一側，夾角變成 $\pi - \alpha$，是鈍角，$\cos$ 是負的，三重積變成**負數**。

幾何量（長度、面積、體積）永遠是正實數，頂多是零，不能是負的。三重積本身是**代數量**，不是幾何量（[▶ 05:49](https://youtu.be/PgjRQ1Z9H9U?t=349)）。所以要講得沒有毛病，得說（[▶ 06:21](https://youtu.be/PgjRQ1Z9H9U?t=381)）：

$$
\left|\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)\right| = \vec{A},\ \vec{B},\ \vec{C}\ \text{張開的平行六面體體積}
$$

【課本補充】Griffiths 4th Ed. §1.1.3（p. 7）也是這樣寫：$\left|\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)\right|$ 是平行六面體體積，因為 $\left|\vec{B}\times\vec{C}\right|$ 是底面積、$\left|\vec{A}\cos\theta\right|$ 是高。

### 1.3 用粉筆盒看循環排列不變

[▶ 06:52](https://youtu.be/PgjRQ1Z9H9U?t=412)

從幾何能不能看出上一集代數推出來的「循環排列不變」？可以。老師拿一個**粉筆盒**當道具（[▶ 07:23](https://youtu.be/PgjRQ1Z9H9U?t=443)）。它是長方體，是一種特別的平行六面體（一般的平行六面體，角不一定是 $90^\circ$）。

1. 盒子的一個角當三個向量共同的尾端。$\vec{B}$、$\vec{C}$ 沿底面兩邊，$\vec{A}$ 往上。
2. $\vec{B}\times\vec{C}$ 的長度是底面積，方向剛好和 $\vec{A}$ 平行，夾角 $0$，$\cos 0 = 1$。所以 $\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)$ 是正的，就是盒子的體積。
3. 把盒子翻個面擺（[▶ 08:25](https://youtu.be/PgjRQ1Z9H9U?t=505)）：現在 $\vec{A}$、$\vec{B}$ 張開的面當底，$\vec{C}$ 當高，體積就寫成 $\left(\vec{A}\times\vec{B}\right)\cdot\vec{C}$。
4. 同一個盒子，怎麼擺體積都不會變。所以 $\vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \left(\vec{A}\times\vec{B}\right)\cdot\vec{C} = \vec{C}\cdot\left(\vec{A}\times\vec{B}\right)$，這就是循環排列不變的幾何理由（[▶ 09:27](https://youtu.be/PgjRQ1Z9H9U?t=567)）。

**為什麼現在講**（[▶ 09:58](https://youtu.be/PgjRQ1Z9H9U?t=598)）：接下來要講三維一般正交座標系裡的**線段元、面積元、體積元**。體積元會直接用到三重積的這個幾何意義。

---

## 2. 位置向量

[▶ 10:28](https://youtu.be/PgjRQ1Z9H9U?t=628)

要講「場」，得先講**位置向量（position vector）**。高中學過，這裡複習，並放回電磁學的三維空間。

### 2.1 定義：選定原點後，點與位置向量一一對應

[▶ 11:00](https://youtu.be/PgjRQ1Z9H9U?t=660)

1. 先選一個基準點，也就是某個參考系（應該是**慣性系**）的**原點**。
2. 空間中任一點 $P$，從原點連到 $P$，方向由原點指向 $P$，就得到一個向量，記為 $\vec{r}$（[▶ 11:30](https://youtu.be/PgjRQ1Z9H9U?t=690)）。
3. 這個 $\vec{r}$ 叫做 $P$ 點（相對於這個原點）的**位置向量**。它標記了 $P$ 點相對於原點的位置，**方向和距離都包含在內**，所以叫「位置」向量。

**一一對應**（[▶ 12:02](https://youtu.be/PgjRQ1Z9H9U?t=722)）：原點選定、而且不再變來變去的前提下，三維空間中每一點和它的位置向量是**一對一對應**的。

### 2.2 向量可以獨立於座標系而存在

[▶ 12:32](https://youtu.be/PgjRQ1Z9H9U?t=752)

老師特別強調：上面定義位置向量時，**只選了原點，還沒有建立任何座標系**。之後可能建直角座標系，也可能建球座標系或圓柱座標系，看情況而定（[▶ 13:03](https://youtu.be/PgjRQ1Z9H9U?t=783)）。

> 還沒建座標系，就已經有位置向量的觀念和定義。可見**位置向量可以獨立於座標系而存在**。

而且不只位置向量，**任何向量都可以獨立於座標系而存在**（[▶ 13:34](https://youtu.be/PgjRQ1Z9H9U?t=814)），例如速度、加速度、位移、力、動量、力矩（[▶ 14:07](https://youtu.be/PgjRQ1Z9H9U?t=847)）。

【口頭】[▶ 14:37](https://youtu.be/PgjRQ1Z9H9U?t=877) 電磁學課裡這件事可能看得不明顯；修**理論力學**時要特別注意，那門課在很多地方都會凸顯「所有向量都可以獨立於座標系而存在」這個事實。

---

## 3. 位移向量與瞬間速度

[▶ 15:08](https://youtu.be/PgjRQ1Z9H9U?t=908)

### 3.1 位移向量

「位移」就是位置的移動。要談位移，得先想像真的有一個**質點**或**點電荷**在三維空間中運動（[▶ 15:38](https://youtu.be/PgjRQ1Z9H9U?t=938)）：

- 時刻 $t$，它在某一點，位置向量記為 $\vec{r}\left(t\right)$（[▶ 16:41](https://youtu.be/PgjRQ1Z9H9U?t=1001)）。
- 時刻 $t + \Delta t$，它移到另一點，位置向量記為 $\vec{r}\left(t + \Delta t\right)$（[▶ 17:11](https://youtu.be/PgjRQ1Z9H9U?t=1031)）。

經過 $\Delta t$ 這段時間，它的**位移向量（displacement vector）**是兩個位置向量的差，所以也是向量：

$$
\Delta\vec{r} \equiv \vec{r}\left(t + \Delta t\right) - \vec{r}\left(t\right)
$$

**位移向量就是位置向量的變化量**。符號 $\Delta$ 是希臘字母 delta 的大寫，常用來代表任何一個量的變化（[▶ 17:44](https://youtu.be/PgjRQ1Z9H9U?t=1064)）。在圖上，它是從舊位置指向新位置的那支紅色箭頭（[▶ 18:47](https://youtu.be/PgjRQ1Z9H9U?t=1127)）。

【課本補充】Griffiths 4th Ed. §1.1.4（p. 8）的位移向量是「從一點到另一點」的 $d\vec{l} = dx\,\hat{x} + dy\,\hat{y} + dz\,\hat{z}$，沒有扯到運動和時間；同一節還定義了**相對位置向量（separation vector）** $\vec{\mathscr{r}} = \vec{r} - \vec{r}'$。本集沒講相對位置向量（第 001 集提過要留到靜電／靜磁學再談）。

### 3.2 無窮短時段的位移與瞬間速度

[▶ 19:19](https://youtu.be/PgjRQ1Z9H9U?t=1159)

讓時段 $\Delta t$ 越來越短、趨近於零，$\Delta t$ 就變成 $dt$。直觀上，積分裡的 $dt$ 可以想成「$\Delta t$ 一直往 $0$ 縮小」的結果（[▶ 19:52](https://youtu.be/PgjRQ1Z9H9U?t=1192)）。這時位移寫成 $d\vec{r}$（[▶ 20:23](https://youtu.be/PgjRQ1Z9H9U?t=1223)）：

$$
d\vec{r} = \vec{r}\left(t + dt\right) - \vec{r}\left(t\right) = \frac{d\vec{r}}{dt}\,dt = \vec{v}\left(t\right)\,dt
$$

其中 $\vec{v}\left(t\right) = \dfrac{d\vec{r}}{dt}$ 是質點在時刻 $t$ 的**瞬間速度**，又是另一個向量（[▶ 20:56](https://youtu.be/PgjRQ1Z9H9U?t=1256)）。

### 3.3 有限時段要用泰勒展開

[▶ 21:27](https://youtu.be/PgjRQ1Z9H9U?t=1287)

注意：如果時段不是無窮短的 $dt$，而是一般的 $\Delta t$，那**一般來說**

$$
\vec{r}\left(t + \Delta t\right) - \vec{r}\left(t\right) \neq \vec{v}\left(t\right)\,\Delta t
$$

要讓等號成立，還得補上 $\left(\Delta t\right)^2$、$\left(\Delta t\right)^3$ 等高次項。怎麼補？用**泰勒展開（Taylor expansion）**（[▶ 21:58](https://youtu.be/PgjRQ1Z9H9U?t=1318)）：

- $\vec{r}$ 是向量函數，有三個分量，每個分量都是 $t$ 的函數（[▶ 22:28](https://youtu.be/PgjRQ1Z9H9U?t=1348)）：
  $$
  \vec{r}\left(t + \Delta t\right) = x\left(t + \Delta t\right)\vec{e}_x + y\left(t + \Delta t\right)\vec{e}_y + z\left(t + \Delta t\right)\vec{e}_z
  $$
- 把每個分量 $x\left(t + \Delta t\right)$、$y\left(t + \Delta t\right)$、$z\left(t + \Delta t\right)$ 各自看成 $f\left(t + \Delta t\right)$，在 $\Delta t = 0$ 附近做泰勒展開（[▶ 22:58](https://youtu.be/PgjRQ1Z9H9U?t=1378)）。

老師講到這裡就留給同學自己做，然後停下來問大家有沒有問題（沒有學生提問）。

> 以下**不是逐字稿內容**，是依泰勒展開推論的結果：
> 每個分量 $f\left(t + \Delta t\right) = f\left(t\right) + f'\left(t\right)\Delta t + \dfrac{1}{2}f''\left(t\right)\left(\Delta t\right)^2 + \dfrac{1}{6}f'''\left(t\right)\left(\Delta t\right)^3 + \cdots$。三個分量合起來：
> $$
> \Delta\vec{r} = \vec{r}\left(t + \Delta t\right) - \vec{r}\left(t\right) = \vec{v}\left(t\right)\Delta t + \frac{1}{2}\vec{a}\left(t\right)\left(\Delta t\right)^2 + \frac{1}{6}\frac{d\vec{a}}{dt}\left(\Delta t\right)^3 + \cdots
> $$
> 其中 $\vec{a} = d\vec{v}/dt$ 是加速度。$\Delta t \to dt$ 時，$\left(dt\right)^2$ 以上的項比 $dt$ 小得多，可以丟掉，就回到 $d\vec{r} = \vec{v}\,dt$。

---

## 4. 場的定義與分類

[▶ 26:15](https://youtu.be/PgjRQ1Z9H9U?t=1575)

電磁學要講電場和磁場，所以必須先把「場」講清楚。

### 4.1 定義：物理量在時間與空間上的分布

> **場（field）**：任何一個物理量在**時間**和**空間**上的分布。

「分布」是函數的概念（[▶ 26:48](https://youtu.be/PgjRQ1Z9H9U?t=1608)）：它是時間座標 $t$ 的函數，也是空間座標 $x, y, z$ 的函數。寫開或合起來寫（[▶ 27:19](https://youtu.be/PgjRQ1Z9H9U?t=1639)）：

$$
f\left(x, y, z, t\right) = f\left(\vec{r}, t\right)
$$

這裡的 $\vec{r}$ 就是第 2 節的位置向量。$f\left(\vec{r}, t\right)$ 是時刻 $t$、空間點 $\vec{r}$ 上那個物理量的值。所以數學上，場是**四元函數**（三維空間 $+$ 一維時間，$3 + 1 = 4$）（[▶ 38:56](https://youtu.be/PgjRQ1Z9H9U?t=2336)）。

### 4.2 第一種分類：靜場／時變場、均勻場／非均勻場

[▶ 27:51](https://youtu.be/PgjRQ1Z9H9U?t=1671)

看場**是不是 $t$ 的函數**、**是不是 $x, y, z$ 的函數**：

| 名稱 | 條件 | 意思 |
|---|---|---|
| **靜場（static field）** | 不是 $t$ 的函數 | 空間分布不隨時間改變（[▶ 28:22](https://youtu.be/PgjRQ1Z9H9U?t=1702)） |
| **時變場（time-varying field）** | 是 $t$ 的函數 | 「時變」強調它是 $t$ 的函數；一般的場都是 |
| **均勻場（uniform field）** | 不是 $x, y, z$ 的函數 | 任一時刻，所有空間點上的值都一樣（[▶ 28:52](https://youtu.be/PgjRQ1Z9H9U?t=1732)） |
| **非均勻場（non-uniform field）** | 是 $x, y, z$ 的函數 | 一般的場都是 |
| **均勻靜場** | 既不是 $x, y, z$ 也不是 $t$ 的函數 | 最特別的情況 |

**和課程進度的關係**（[▶ 30:28](https://youtu.be/PgjRQ1Z9H9U?t=1828)）：

- 電磁學（一）主要講**靜電學**：電場是靜場，叫**靜電場**。
- 電磁學（二）主要講**靜磁學**：磁場是靜場，叫**靜磁場**。
- 真正有意思、也比較難的是**時變電磁場**：電場和磁場都隨時間變化。**要產生電磁波，非有時變電磁場不可**（[▶ 30:58](https://youtu.be/PgjRQ1Z9H9U?t=1858)）。

### 4.3 第二種分類：純量場／向量場

[▶ 31:29](https://youtu.be/PgjRQ1Z9H9U?t=1889)

看**物理量本身**的性質。延用第 001 集的直觀定義：純量只有大小、沒有方向；向量既有大小、又有方向（[▶ 31:59](https://youtu.be/PgjRQ1Z9H9U?t=1919)）。

**純量場（scalar field）** $S\left(\vec{r}, t\right)$：任一時刻 $t$、任一空間點 $\vec{r}$ 上都有一個純量 $S$（[▶ 32:32](https://youtu.be/PgjRQ1Z9H9U?t=1952)）。

- **例：溫度場**（[▶ 33:50](https://youtu.be/PgjRQ1Z9H9U?t=2030)）。溫度是大一普物熱力學第零定律之後引入的量，只有大小、沒有方向，是純量。拿一支很精密的溫度計，量教室裡任一時刻、任一點的溫度，就得到教室裡的溫度場。

**向量場（vector field）** $\vec{V}\left(\vec{r}, t\right)$：任一時刻 $t$、任一空間點 $\vec{r}$ 上都有一個向量 $\vec{V}$（[▶ 35:54](https://youtu.be/PgjRQ1Z9H9U?t=2154)）。這門課最常用的向量場就是電場和磁場；靜電學裡只有靜電場，但還會遇到別的場（[▶ 35:24](https://youtu.be/PgjRQ1Z9H9U?t=2124)）。

- **例一：電場**（[▶ 36:24](https://youtu.be/PgjRQ1Z9H9U?t=2184)）。空間中到處都有很微弱的電磁波，所以原則上任一點、任一時刻都量得到電場。
- **例二：空氣分子的速度場**（[▶ 36:55](https://youtu.be/PgjRQ1Z9H9U?t=2215)）。教室裡空氣在流動，每一點、每一時刻都有空氣分子的瞬間速度，就構成速度場。
  - 【口頭】[▶ 37:55](https://youtu.be/PgjRQ1Z9H9U?t=2275) 冷氣和電風扇開著，靠近它們的地方空氣流得快、其他地方慢，所以**不是均勻場**；把冷氣關掉，速度分布馬上就變，所以**是時變場**，不是靜場。

**整理**（[▶ 39:29](https://youtu.be/PgjRQ1Z9H9U?t=2369)）：場是物理量在時空中的分布（四元函數）。依是否為 $x, y, z$、$t$ 的函數，分成靜場／時變場、均勻場／非均勻場；依物理量本身，分成純量場／向量場。

---

## 5. 向量場的描繪

[▶ 41:57](https://youtu.be/PgjRQ1Z9H9U?t=2517)

課本 p. 17 最下面畫了三個向量場的圖（[▶ 42:27](https://youtu.be/PgjRQ1Z9H9U?t=2547)）。課本和黑板一樣只能畫在平面上，要在紙上畫出像樣的**三維**向量場，畫圖技巧要很高，畫完自己看不懂就沒用。所以老師退一步，用**二維**向量場當例子，畫在黑板平面上；三維的請同學自己舉一反三（[▶ 43:00](https://youtu.be/PgjRQ1Z9H9U?t=2580)）。

【課本補充】課本 p. 17 的三個圖是 Griffiths 4th Ed. Fig. 1.18，放在 §1.2.4 散度那一節，用來說明散度的幾何意義（Example 1.4：$\vec{v}_a = \vec{r}$、$\vec{v}_b = \hat{z}$、$\vec{v}_c = z\,\hat{z}$）。

### 5.1 靜向量場：在每個點畫箭頭

[▶ 43:31](https://youtu.be/PgjRQ1Z9H9U?t=2611)

先考慮二維**靜**向量場：兩個分量都只是 $x, y$ 的函數，沒有 $z$，也不是 $t$ 的函數（[▶ 44:02](https://youtu.be/PgjRQ1Z9H9U?t=2642)）：

$$
\vec{V}\left(x, y\right) = V_1\left(x, y\right)\vec{e}_x + V_2\left(x, y\right)\vec{e}_y
$$

**描繪方法**（[▶ 44:34](https://youtu.be/PgjRQ1Z9H9U?t=2674)）：向量場就是空間每一點都有一個向量，所以把每一點上的向量畫出來就行了。畫法：

- **箭頭的尾端**放在那個空間點上；
- **箭頭方向**是向量方向；
- **箭頭長度**是向量大小。

老師黑板上的 $V_1$、$V_2$ 在本集逐字稿裡沒有唸出來；下一集（004）出習題時把同一個例子唸了出來（[004 ▶ 12:53](https://youtu.be/mOy4SEV0z-M?t=773)，記號改用 $x_1, x_2$）：

$$
V_1\left(x, y\right) = -y, \qquad V_2\left(x, y\right) = x, \qquad \vec{V} = -y\,\vec{e}_x + x\,\vec{e}_y
$$

和下面五個點代入的結果完全吻合。

逐點代入（[▶ 45:34](https://youtu.be/PgjRQ1Z9H9U?t=2734) 起）：

| 點 $\left(x, y\right)$ | $\vec{V}$ | 箭頭 | 影片 |
|---|---|---|---|
| $\left(1, 0\right)$ | $\vec{e}_y$ | 沿 $+y$，長度 $1$ | [▶ 45:34](https://youtu.be/PgjRQ1Z9H9U?t=2734) |
| $\left(0, 1\right)$ | $-\vec{e}_x$ | 沿 $-x$，長度 $1$ | [▶ 46:35](https://youtu.be/PgjRQ1Z9H9U?t=2795) |
| $\left(-1, 0\right)$ | $-\vec{e}_y$ | 沿 $-y$，長度 $1$ | [▶ 47:06](https://youtu.be/PgjRQ1Z9H9U?t=2826) |
| $\left(0, -1\right)$ | $\vec{e}_x$ | 沿 $+x$，長度 $1$ | [▶ 47:37](https://youtu.be/PgjRQ1Z9H9U?t=2857) |
| $\left(0, \tfrac{1}{2}\right)$ | $-\tfrac{1}{2}\vec{e}_x$ | 沿 $-x$，長度 $0.5$（單位向量的一半） | [▶ 48:37](https://youtu.be/PgjRQ1Z9H9U?t=2917) |

> 以下**不是逐字稿內容**，是依上面的式子補充的觀察：這些箭頭都垂直於位置向量、繞原點逆時針轉，長度等於到原點的距離 $\sqrt{x^2 + y^2}$，像一個繞原點旋轉的漩渦。

【口頭】[▶ 46:04](https://youtu.be/PgjRQ1Z9H9U?t=2764) 長度不是整數（例如 $\sqrt{2}$）時要怎麼畫準，請自己想辦法。回家可以多取幾個點自己畫，也可以看課本 p. 17 的兩三個例子（[▶ 49:10](https://youtu.be/PgjRQ1Z9H9U?t=2950)）。

### 5.2 時變向量場：每個時刻畫一張

[▶ 49:43](https://youtu.be/PgjRQ1Z9H9U?t=2983)

二維**時變**向量場：

$$
\vec{V}\left(x, y, t\right) = V_1\left(x, y, t\right)\vec{e}_x + V_2\left(x, y, t\right)\vec{e}_y
$$

麻煩了，沒有一張圖畫得完（[▶ 50:13](https://youtu.be/PgjRQ1Z9H9U?t=3013)）。做法是**每一個特定時刻畫一張**：

1. 代入 $t = 0$，得到 $V_1$、$V_2$ 作為 $x, y$ 的函數，照 5.1 的方法畫一張圖，右上角標「$t = 0$」。
2. 代入 $t = 1$，函數可能和 $t = 0$ 時不一樣（因為是時變的），再畫一張，標「$t = 1$」（[▶ 50:44](https://youtu.be/PgjRQ1Z9H9U?t=3044)）。
3. $t = 2, 3, 4, \dots$ 依此類推。

要畫幾張？**理論上無窮多張**，因為 $t = 0.1$、$t = 0.2$ 也要畫（[▶ 51:46](https://youtu.be/PgjRQ1Z9H9U?t=3106)）。但聰明的話，可以從 $V_1$、$V_2$ 是什麼樣的 $t$ 的函數找出規律，「合法合理地偷懶」，不用真的畫無窮多張（[▶ 52:16](https://youtu.be/PgjRQ1Z9H9U?t=3136)）。

---

## 6. 一頁速查表

### 三重積

| 量 | 式子 | 幾何意義與關鍵一步 |
|---|---|---|
| 叉積長度 | $\left|\vec{B}\times\vec{C}\right| = \left|\vec{B}\right|\left|\vec{C}\right|\sin\theta$ | $\vec{B}$、$\vec{C}$ 張開的平行四邊形面積（底 $\left|\vec{B}\right|$ × 高 $\left|\vec{C}\right|\sin\theta$） |
| 純量三重積 | $\vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \left|\vec{B}\times\vec{C}\right|\left(\left|\vec{A}\right|\cos\alpha\right)$ | 底面積 × 高；$\alpha$ 為 $\vec{A}$ 與 $\vec{B}\times\vec{C}$ 夾角 |
| 體積 | $\left|\vec{A}\cdot\left(\vec{B}\times\vec{C}\right)\right|$ | **要加絕對值**：$\alpha$ 為鈍角時三重積為負，但體積不能是負的 |
| 循環排列 | $\vec{A}\cdot\left(\vec{B}\times\vec{C}\right) = \vec{B}\cdot\left(\vec{C}\times\vec{A}\right) = \vec{C}\cdot\left(\vec{A}\times\vec{B}\right)$ | 同一個盒子換一面當底，體積不變 |

### 位置、位移、速度

| 量 | 式子 | 重點 |
|---|---|---|
| 位置向量 | $\vec{r}$：原點指向該點 | 原點選定後，點 ↔ $\vec{r}$ 一一對應；**不需要座標系** |
| 位移向量 | $\Delta\vec{r} = \vec{r}\left(t + \Delta t\right) - \vec{r}\left(t\right)$ | 位置向量的變化量 |
| 無窮短位移 | $d\vec{r} = \vec{v}\,dt$，$\vec{v} = d\vec{r}/dt$ | 只在 $dt$ 時成立 |
| 有限位移 | $\Delta\vec{r} = \vec{v}\,\Delta t + \tfrac{1}{2}\vec{a}\left(\Delta t\right)^2 + \cdots$ | 各分量做泰勒展開（推論結果，見 3.3） |

### 場

| 分類標準 | 種類 |
|---|---|
| 定義 | 物理量在時空中的分布：四元函數 $f\left(\vec{r}, t\right) = f\left(x, y, z, t\right)$ |
| 是否為 $t$ 的函數 | 靜場（否）／時變場（是）；要有電磁波必須是時變電磁場 |
| 是否為 $x, y, z$ 的函數 | 均勻場（否）／非均勻場（是） |
| 物理量本身 | 純量場 $S\left(\vec{r}, t\right)$（例：溫度）／向量場 $\vec{V}\left(\vec{r}, t\right)$（例：電場、磁場、空氣速度場） |
| 描繪向量場 | 每點畫箭頭（尾端在該點、方向對、長度對）；時變場每個時刻畫一張 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 三重積的絕對值 = 平行六面體體積 | 第 004–006 集（一般正交座標系的線段元、面積元、體積元） |
| 位置向量 $\vec{r}$、向量獨立於座標系 | 第 004–006 集（同一個向量在直角、球、圓柱座標系的不同表示） |
| 場 $f\left(\vec{r}, t\right)$、純量場與向量場 | 第 007–008 集（純量場的梯度、向量場的散度與旋度） |
| 向量場的描繪（課本 Fig. 1.18） | 第 004 集（用同一個例子出「積分曲線」習題）、第 007–008 集（散度、旋度的幾何意義） |
| 相對位置向量（本集未講） | 第 019 集起（靜電學：庫侖定律的 $\vec{r} - \vec{r}'$） |
| 靜場／時變場；時變場才有電磁波 | 第 019 集起（靜電學）、第 064 集起（靜磁學）、第 105 集起（電磁波） |

---

## 附：本集一句話總結

> **三重積的絕對值是三個向量張開的平行六面體體積，換一面當底體積不變，所以循環排列不變；選定原點就有位置向量，不必先有座標系；場是物理量在時空中的分布，依是否隨時間、空間變化，以及是純量還是向量來分類。**

---

*筆記依據中興大學物理系「電磁學（一）」1-3 錄影逐字稿（whisper large-v3-turbo，53:10）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §1.1.3–1.1.4、§1.2.4 整理。*
