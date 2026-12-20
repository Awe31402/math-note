---
course: 電磁學（二）（中興大學物理系）
episode: 52
lecture: 電磁學（二）1-3 極化物質所產生的靜電勢
date: 2021-02-26（YouTube 上傳日）
video: https://youtu.be/QbxyS9FrUqc
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.1（Bound Charges, pp. 173–174，Eqs. 4.8–4.13）（PDF pp. 192–193）
---

# 第 52 集 · 電磁學（二）1-3：極化物質所產生的靜電位——P 是總電場的函數、「破不了的圓圈」、束縛體電荷與束縛面電荷 [▶ 影片](https://youtu.be/QbxyS9FrUqc)

← 上一集：[051（電偶極在外加電場之受力和受力矩）](051-dipole-force-and-torque.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[053（極化電荷的物理來源）](053-physical-origin-of-bound-charges.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 52 集
> **講者**：中興大學物理系教授（姓名待確認，見第 001 集待確認清單；本集另見文末待確認）
> **來源**：YouTube 錄影逐字稿（55:02，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正
> - `⚠️ 待確認` 查不清楚的地方

> ⚠️ 逐字稿缺字（整集通用）：「原子」→ 人子／原则、「外加靜電場」→ 外加靜電廠／外加静电厂／外加进电厂、「$\vec{P}$」→ 大P／大批、「塊材」→ 块材／快彩／块彩（正確為「塊材」）、「$\vec{E}_{\text{外}}$」→ 一万／EY／意外／一外、「$\vec{E}_{\text{total}}$」→ 一总／一偷偷／意头头／E total、「Bound 束縛」→ Bound复服、「絕緣介質」→ 绝缘戒指、「關係式」→ 关系室、「圓圈」→ 源泉／源／原生的、「電性」→ 电信、「施加」→ 夹注／加珠／家珠／加租／加注、「探討」→ 参讨、「極化出」→ 激化出／体化、「$\vec{E}_b$」→ 一逼／EB、「甜言蜜語」→ 前言逆语、「微觀」→ 围观、「宏觀小、微觀大」→ 红观小围观大（應為「宏觀小、微觀大」的尺度，即介觀）、「介觀」→ 界观、「點電荷」→ 点电盒／点叠和、「算算算……加總」→ 散散散……加走、「亞佛加厥常數」→ 牙和家具的常数、「負電荷」→ 碱电荷、「誤導大家」→ 误导大脏、「電磁場理論」→ 电子场理论／电子上理论、「伸長」→ 生长、「極性」→ 急性、「電偶極」→ 电漏器／电偶机／电邮机／电偶旗／电偶期／电偶集／电脑机、「什麼傢伙」→ 什么家户、「靜電位」→ 静电式、「負梯度」→ 副梯度／复提度、「附加常數」→ 复杂成数／复杂程度、「源點」→ 圆点／远点（「飲水思源的源」→ 饮水自圆的圆）、「場點」→ 长点／常点／场景、「草寫的 $r$」→ 曹写的2／曹写的R、「虛擬操作中的可線性拆解」→ 虚拟操作中的可限性拆解、「體積元」→ 体积源、「$\left(0^+\right)^3$」→ 临正的三次方／零正的三次方、「$\vec{r}\,'$」→ 阿尔盘／R'／Alkan、「套公式」→ 套工师、「做白工」→ 做白宫、「恆等式」→ 横等式／横梗式、「$\nabla'$」→ 倒三角算幅右上角有一撇、「偏微分」→ 片为分、「投機取巧」→ 投机取消、「純量場乘向量場」→ 纯亮场乘上一个向亮场、「推導」→ 推道、「上學期」→ 上一世纪、「封閉曲面」→ 封闭区面、「矩形體」→ 举行体、「$\partial\Omega$」→ Parsal Omega／partial omega、「$\frac{1}{4\pi\epsilon_0}$」→ 四πη0分之一／4πY0分之1／四拍一分零分之一、「數學形式的比對」→ 数学形序的比复、「$\rho_b$」→ roby／Role B、「體電荷密度」→ t电荷密度／体电和密度、「面電荷密度」→ 面电和米度／面殿和密度、「$\sigma_b$」→ Sigma be、「單位向量」→ 单位上量。`24:20–27:20`、`42:06–43:06` 為下課與擦黑板空檔的 whisper 靜音幻覺字幕，正文略過。

> 一塊**塊材**（bulk，宏觀可見的一塊材料）被極化後，$\vec{P}$ **不是外加電場 $\vec{E}_{\text{外}}$ 的函數，而是總電場 $\vec{E}_{\text{total}} = \vec{E}_{\text{外}} + \vec{E}_b$ 的函數**；$\vec{E}_b$ 是束縛電荷產生的電場，又由 $\vec{P}$ 決定——表面上是一個「**破不了的圓圈**」。兩個破法：(1) 走到**真微觀**層面用量子電動力學逐一計算（原則上可行、實際上算不動），這也說明圓圈只是宏觀層面的假象；(2) **請實驗物理學家幫忙**，量出 $\vec{P}$ 與 $\vec{E}_{\text{total}}$ 的關係，歸納成少數幾個**宏觀參數**——這門課走第二條路。接著補充：伸長與轉動其實同時存在；並用圖說明為什麼是 $\vec{E}_{\text{total}}$。下半堂計算極化物質本身產生的靜電位 $V_b$：把材料無限細分，每一小塊視為理想電偶極 $\vec{P}\,d^3 r'$（是否可以這樣看，下週探討），疊加得積分式；再用 $\nabla'\frac{1}{\mathscr{r}}$ 恆等式、乘積的散度、散度定理，拆成面積分與體積分，以數學形式的比對讀出**束縛面電荷 $\sigma_b = \vec{n}'\cdot\vec{P}$** 與**束縛體電荷 $\rho_b = -\nabla'\cdot\vec{P}$**。它們的物理來源，下週「見真章」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 塊材的 P 是總電場的函數](#1-塊材的-p-是總電場的函數)
- [2. 破不了的圓圈與兩個破法](#2-破不了的圓圈與兩個破法)
  - [2.1 第一個方法：走到真微觀層面](#21-第一個方法走到真微觀層面)
  - [2.2 第二個方法：請實驗物理學家幫忙](#22-第二個方法請實驗物理學家幫忙)
- [3. 補充：伸長和轉動同時存在；為什麼是 E_total](#3-補充伸長和轉動同時存在為什麼是-e_total)
- [4. 極化物質產生的靜電位：積分式](#4-極化物質產生的靜電位積分式)
- [5. 改寫：束縛面電荷與束縛體電荷](#5-改寫束縛面電荷與束縛體電荷)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 塊材的 $\vec{P}$ 與 $\vec{E}_{\text{total}}$ | [▶ 00:00](https://youtu.be/QbxyS9FrUqc?t=0) | — |
| 破不了的圓圈、兩個破法 | [▶ 04:05](https://youtu.be/QbxyS9FrUqc?t=245) | — |
| 伸長與轉動並存；圖解 $\vec{E}_{\text{total}}$ | [▶ 16:56](https://youtu.be/QbxyS9FrUqc?t=1016) | — |
| $V_b$ 的積分式 | [▶ 27:20](https://youtu.be/QbxyS9FrUqc?t=1640) | §4.2.1 Eqs. (4.8)–(4.9)（p. 173） |
| 束縛電荷 $\sigma_b$、$\rho_b$ | [▶ 43:36](https://youtu.be/QbxyS9FrUqc?t=2616) | Eqs. (4.10)–(4.13)（p. 174） |

---

## 1. 塊材的 P 是總電場的函數

[▶ 00:00](https://youtu.be/QbxyS9FrUqc?t=0)

**單一原子**：情況非常單純。被外加電場極化出的 $\vec{p}$，或除以體積定義的 $\vec{P}$，和外加電場的關係非常簡單（第 050、051 集：$\vec{P} = 3\epsilon_0\vec{E}_{\text{外}}$）。

**塊材**（[▶ 00:30](https://youtu.be/QbxyS9FrUqc?t=30)）：我們要探討的那一塊材質，絕對不是一個原子，也不是一個分子，而是許多分子組成、在宏觀層面肉眼可以看到的一塊，稱為**塊材**。情況就比較複雜了。

> **實驗表明**（[▶ 01:01](https://youtu.be/QbxyS9FrUqc?t=61)–[▶ 03:34](https://youtu.be/QbxyS9FrUqc?t=214)）：塊材被極化後重新達到靜電平衡，它的極化強度向量
> $$
> \vec{P} = \vec{P}\left(\vec{E}_{\text{total}}\right),\qquad \vec{E}_{\text{total}} = \vec{E}_{\text{外}} + \vec{E}_b
> $$
> 「小心點，不是 $\vec{E}_{\text{外}}$，而是 $\vec{E}_{\text{total}}$。」

- $\vec{E}_b$：塊材被極化後，它本身產生的靜電場。下標 $b$ 是 **bound（束縛）**：絕緣介質被極化後會極化出一些**極化電荷**，它們被束縛住、不能到處亂跑。
- 接下來會介紹：被極化出的有**束縛體電荷**和**束縛面電荷**，它們產生的效應，在宏觀層面可以用 $\vec{P}$ 來表示（第 5 節）。

---

## 2. 破不了的圓圈與兩個破法

[▶ 03:34](https://youtu.be/QbxyS9FrUqc?t=214)

這個關係式「很尷尬」，一個關係式裡有兩個未知的東西（[▶ 04:05](https://youtu.be/QbxyS9FrUqc?t=245)–[▶ 06:37](https://youtu.be/QbxyS9FrUqc?t=397)）：

- $\vec{E}_{\text{外}}$：做實驗的人製造、施加在材料身上的，可以控制，事先給定已知。沒有問題。
- 材料的**電性**：正是我要探討的對象，事先未知。極化出什麼樣的 $\vec{P}$，由電性決定，所以 $\vec{P}$ 不知道。
- 但 $\vec{P}$ 的效應等同於束縛電荷 $\rho_b$、$\sigma_b$ 產生的電場 $\vec{E}_b$。$\vec{E}_b$ 由 $\rho_b$、$\sigma_b$ 決定，而 $\rho_b$、$\sigma_b$ 在宏觀層面可以用 $\vec{P}$ 表示。

> 要知道 $\vec{P}$，必須知道 $\vec{E}_b$；要知道 $\vec{E}_b$，又要知道 $\vec{P}$。——一個**破不了的圓圈**。

【口頭】「以前有一個男生在追一個女生，甜言蜜語。他跟這個女生說：我對你的愛就像這個圓一樣，沒有終點。那個女生回他說：我對你的愛也跟這個圓一樣，沒有起點。」（[▶ 06:37](https://youtu.be/QbxyS9FrUqc?t=397)、[▶ 07:08](https://youtu.be/QbxyS9FrUqc?t=428)）

### 2.1 第一個方法：走到真微觀層面

[▶ 07:39](https://youtu.be/QbxyS9FrUqc?t=459)

最規矩、最死板、也最可靠的方法：規規矩矩走到**真微觀**層面（不是假微觀），把一個又一個點電荷拿來計算，再加總起來，在宏觀層面得到結果。

- 走到真微觀層面，量子效應不可忽略，要用量子化後的電磁學理論——**量子電動力學**（Quantum Electrodynamics, QED）。建立這個理論的三位理論物理學家，1965 年拿到諾貝爾物理獎。QED 是非常成功的物理理論（[▶ 08:39](https://youtu.be/QbxyS9FrUqc?t=519)、[▶ 09:11](https://youtu.be/QbxyS9FrUqc?t=551)）。
- 「這樣的計算有誰做過？沒有人做過。」原則我們都知道，就是 QED；但牽涉到亞佛加厥常數那麼多的電荷，「現在全世界的電腦加在一起的記憶容量都不夠」（[▶ 09:41](https://youtu.be/QbxyS9FrUqc?t=581)）。
- 最牢靠、最死板的方法，偏偏是最**不切實際**的方法。

**圓圈其實是假象**（[▶ 10:11](https://youtu.be/QbxyS9FrUqc?t=611)–[▶ 12:13](https://youtu.be/QbxyS9FrUqc?t=733)）：說「有一個破不了的圓圈」其實是誤導大家。如果真的破不了，走到真微觀層面也沒辦法。但走到真微觀層面，一個一個點電荷用 QED 計算，**原則上可以做**，只是實際上計算量太大。所以這個圓圈**只在宏觀層面存在**，在真微觀層面不存在：只停留在宏觀層面、不去考慮一個又一個點電荷，當然看不清楚問題，才會誤以為有破不了的圓圈。

### 2.2 第二個方法：請實驗物理學家幫忙

[▶ 12:43](https://youtu.be/QbxyS9FrUqc?t=763)

切實際的方法（[▶ 12:43](https://youtu.be/QbxyS9FrUqc?t=763)–[▶ 14:49](https://youtu.be/QbxyS9FrUqc?t=889)）：

1. 實驗物理學家改變 $\vec{E}_{\text{外}}$（可以操控）。
2. 用儀器測量 $\vec{E}_{\text{total}}$ 和 $\vec{P}$，得到一大堆 $\vec{P}$ 與 $\vec{E}_{\text{total}}$ 關係的數據（數據量應該很大）。
3. 從數據歸納出規律，總結成少數幾個可以描述材料電性的**宏觀參數**（接下來會介紹）。

「當然要實驗物理學家幫忙，你跟他有仇的話那就沒辦法。」

> **這門課走第二條路**（[▶ 14:49](https://youtu.be/QbxyS9FrUqc?t=889)–[▶ 16:24](https://youtu.be/QbxyS9FrUqc?t=984)）。第一條路要先把電磁學理論量子化：上學期講過，古典電磁學距離目前所知最正確的理論**只差一步**，就是還沒有量子化，但量子化不容易；何況計算量太大。所以探討這些問題時停留在宏觀層面；要講微觀，這門課講的是**假微觀**。

複習（第 048 集 §6）（[▶ 16:24](https://youtu.be/QbxyS9FrUqc?t=984)）：材料每一點上的 $\vec{P}$ 看起來是「微觀」，其實是假微觀。假微觀的量 = 真微觀的量在恰當空間範圍內的空間平均；那個範圍的大小比宏觀小、比微觀大，大約是**介觀**（mesoscopic）的尺度。

---

## 3. 補充：伸長和轉動同時存在；為什麼是 E_total

[▶ 16:56](https://youtu.be/QbxyS9FrUqc?t=1016)

【Q&A】一位同學指出（老師說「講得很好」）：第 050 集一開始講得比較粗略，伸長和轉動其實不是分開的（[▶ 17:56](https://youtu.be/QbxyS9FrUqc?t=1076)–[▶ 19:59](https://youtu.be/QbxyS9FrUqc?t=1199)）：

- **非極性分子**被伸長後，因為熱擾動，$\vec{p}$ 不會百分之百沿著 $\vec{E}_{\text{外}}$，會有所偏移；於是它還會受到力矩而**被轉動**。所以伸長的情況下仍然有轉動。
- **極性分子**被外加電場轉向 $\vec{E}_{\text{外}}$ 的方向，但照道理也會有**伸長**的作用。
- 所以伸長與轉動兩種效應都在；又因為是有限溫度，熱擾動也都在。最後的 $\vec{P}$ 只是「大體上的整齊」。

**為什麼是 $\vec{E}_{\text{total}}$ 不是 $\vec{E}_{\text{外}}$**（畫圖說明）（[▶ 20:30](https://youtu.be/QbxyS9FrUqc?t=1230)、[▶ 21:01](https://youtu.be/QbxyS9FrUqc?t=1261)）：塊材被極化、重新達到靜電平衡後，某一點上的 $\vec{P}$ 受到施加在這一點上的**總靜電場**影響。總靜電場包含 $\vec{E}_{\text{外}}$，**以及其他地方一個又一個小小的電偶極各自發出的比較微弱的電場**，加總起來就是 $\vec{E}_b$。

回頭看單一原子（[▶ 21:33](https://youtu.be/QbxyS9FrUqc?t=1293)–[▶ 22:04](https://youtu.be/QbxyS9FrUqc?t=1324)）：單一一個原子，旁邊沒有其他這些小電偶極，所以那裡的電場就是 $\vec{E}_{\text{外}}$。（老師說比例常數「我剛才是乘還是除可能會弄錯，你如果發現我弄錯，自己更正」；正確的是第 051 集的 $\vec{P} = \frac{4\pi\epsilon_0 a^3}{\frac{4}{3}\pi a^3}\vec{E}_{\text{外}} = 3\epsilon_0\vec{E}_{\text{外}}$。）而塊材是一塊肉眼可見的材料，所以是 $\vec{E}_{\text{total}}$。

---

## 4. 極化物質產生的靜電位：積分式

[▶ 22:04](https://youtu.be/QbxyS9FrUqc?t=1324)

接下來探討被極化出的 $\vec{P}$ 本身在空間各點產生的靜電場 $\vec{E}_b$。「聰明一點」，不要直接算向量場 $\vec{E}_b$，處理起來比較麻煩；去算它對應的**靜電位 $V_b$**（束縛電荷產生的電場對應的電位），再取負梯度（[▶ 22:35](https://youtu.be/QbxyS9FrUqc?t=1355)–[▶ 23:38](https://youtu.be/QbxyS9FrUqc?t=1418)、[▶ 27:50](https://youtu.be/QbxyS9FrUqc?t=1670)）。

**出發點：理想電偶極的電位**（上學期，第 025 集）（[▶ 27:50](https://youtu.be/QbxyS9FrUqc?t=1670)–[▶ 30:51](https://youtu.be/QbxyS9FrUqc?t=1851)）：「位於 $\vec{r}\,'$ 處的理想電偶極」這句話成立嗎？成立，因為理想電偶極根據定義是一個點。

【口頭】「如果說我這個人位於空間的某個點上，這句話不成立。因為我不是一個點：是我腦袋瓜的中間這一點、心臟這一點，還是膝蓋這一點？」（[▶ 28:20](https://youtu.be/QbxyS9FrUqc?t=1700)、[▶ 28:50](https://youtu.be/QbxyS9FrUqc?t=1730)）

理想電偶極雖然是一個點，但有方向性。源點（「飲水思源的源」）$\vec{r}\,'$、場點 $\vec{r}$，相對位置向量 $\vec{\mathscr{r}} = \vec{r} - \vec{r}\,'$：

$$
V\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\frac{\vec{p}\cdot\vec{e}_{\mathscr{r}}}{\mathscr{r}^2} + \text{任意附加常數}
$$

對理想電偶極這是**嚴格的等號**；對真實電偶極是近似的等式（[▶ 30:20](https://youtu.be/QbxyS9FrUqc?t=1820)、[▶ 30:51](https://youtu.be/QbxyS9FrUqc?t=1851)）。

**Step 1：虛擬操作中的可線性拆解**（[▶ 31:23](https://youtu.be/QbxyS9FrUqc?t=1883)–[▶ 32:54](https://youtu.be/QbxyS9FrUqc?t=1974)）：材料被 $\vec{E}_{\text{外}}$ 極化，各點有 $\vec{P}$。真正影響 $\vec{P}$ 的是 $\vec{E}_{\text{total}}$，這我知道；但現在專門看這些 $\vec{P}$ 產生的 $\vec{E}_b$，把 $\vec{E}_{\text{外}}$「刪掉，不要看」——它存在我知道，但計算時不管它。

**Step 2：無限細分**（[▶ 32:54](https://youtu.be/QbxyS9FrUqc?t=1974)–[▶ 34:58](https://youtu.be/QbxyS9FrUqc?t=2098)）：在虛擬中把材料做無限細微的空間分割，分成無窮多塊體積趨向 $\left(0^+\right)^3$ 的體積元，每一小塊就變成一個點。源點 $\vec{r}\,'$ 那一小塊的體積 $d^3 r' = dx'\,dy'\,dz'$，它的電偶極是強度乘體積：

$$
d\vec{p} = \vec{P}\left(\vec{r}\,'\right)d^3 r'
$$

**Step 3：關鍵一步——把它當成理想電偶極**（[▶ 34:58](https://youtu.be/QbxyS9FrUqc?t=2098)、[▶ 35:30](https://youtu.be/QbxyS9FrUqc?t=2130)）：「可不可以這樣子把它當成一個理想電偶極？這是一個問題。我們先姑且認為可以，先做下去，但事實上這個問題是要探究的。」直接套公式：

$$
dV_b\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\frac{\vec{P}\left(\vec{r}\,'\right)\cdot\left(\vec{r} - \vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3 r'
$$

**Step 4：線性疊加**（[▶ 37:35](https://youtu.be/QbxyS9FrUqc?t=2255)–[▶ 39:10](https://youtu.be/QbxyS9FrUqc?t=2350)）：靜電學是線性理論（整個電磁學理論都是線性的，上學期電磁學概論講過），每個點上的理想電偶極的電位疊加。不寫求和寫積分，觀念上積分就是求和；常數拿出去。$\Omega$ 是材料佔據的空間區域：

> $$
> V_b\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint_\Omega\frac{\vec{P}\left(\vec{r}\,'\right)\cdot\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d^3 r'
> $$

- 積分是對源點 $\vec{r}\,'$ 的變數做的，積完是**場點 $\vec{r}$ 的函數**。原則上只要知道 $\vec{P}$ 是 $\vec{r}\,'$ 的什麼函數，這個積分可做（[▶ 39:10](https://youtu.be/QbxyS9FrUqc?t=2350)、[▶ 39:42](https://youtu.be/QbxyS9FrUqc?t=2382)）。
- 要電場就取負梯度，**對場點的三個分量**取偏微分，「這點要搞清楚」。

**Step 3 能不能這樣看**（[▶ 40:12](https://youtu.be/QbxyS9FrUqc?t=2412)–[▶ 41:14](https://youtu.be/QbxyS9FrUqc?t=2474)）：不是三言兩語說得清楚，今天剩十分鐘，留到下個禮拜。「探討的結果是的確可以。如果真的不可以，接下來假裝可以的東西就變成做白工了，我不會做白工。」

【課本補充】Griffiths Eqs. (4.8)–(4.9)（p. 173）同樣從單一電偶極的 $V = \frac{1}{4\pi\epsilon_0}\frac{\vec{p}\cdot\hat{\mathscr{r}}}{\mathscr{r}^2}$ 出發，每個體積元的電偶極矩 $\vec{p} = \vec{P}\,d\tau'$，得 $V = \frac{1}{4\pi\epsilon_0}\int_{\mathcal{V}}\frac{\vec{P}\left(\vec{r}\,'\right)\cdot\hat{\mathscr{r}}}{\mathscr{r}^2}d\tau'$。課本在 §4.2.3（p. 179 起）才回頭討論「把每一小塊當成理想電偶極」的合理性。

---

## 5. 改寫：束縛面電荷與束縛體電荷

[▶ 43:36](https://youtu.be/QbxyS9FrUqc?t=2616)

「接下來的推導並不困難，但前提是上學期的數學工具部分要學得好。」

**Step 1：$\nabla'$ 恆等式**（[▶ 44:40](https://youtu.be/QbxyS9FrUqc?t=2680)–[▶ 45:12](https://youtu.be/QbxyS9FrUqc?t=2712)）：$\nabla'$ 是對源點 $\vec{r}\,'$ 的三個分量取偏微分。上學期推導過：

$$
\nabla'\left(\frac{1}{\mathscr{r}}\right) = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2} = -\nabla\left(\frac{1}{\mathscr{r}}\right)
$$

「後見之明」：為了接下來能推導，用帶撇的那個（因為積分變數是 $\vec{r}\,'$）：

$$
V_b = \frac{1}{4\pi\epsilon_0}\iiint_\Omega\vec{P}\cdot\nabla'\left(\frac{1}{\mathscr{r}}\right)d^3 r'
$$

**Step 2：乘積的散度**（[▶ 45:12](https://youtu.be/QbxyS9FrUqc?t=2712)、[▶ 45:42](https://youtu.be/QbxyS9FrUqc?t=2742)）：純量場乘向量場，括號取散度（上學期數學工具直接證明過，沒有投機取巧）：

$$
\nabla'\cdot\left(\frac{\vec{P}}{\mathscr{r}}\right) = \vec{P}\cdot\nabla'\left(\frac{1}{\mathscr{r}}\right) + \frac{1}{\mathscr{r}}\nabla'\cdot\vec{P}
\quad\Rightarrow\quad
\vec{P}\cdot\nabla'\left(\frac{1}{\mathscr{r}}\right) = \nabla'\cdot\left(\frac{\vec{P}}{\mathscr{r}}\right) - \frac{1}{\mathscr{r}}\nabla'\cdot\vec{P}
$$

**Step 3：散度定理**（[▶ 45:42](https://youtu.be/QbxyS9FrUqc?t=2742)–[▶ 47:18](https://youtu.be/QbxyS9FrUqc?t=2838)）：第二項不動；第一項用散度定理把體積分化為面積分。面是體積分空間區域的邊界 $\partial\Omega$，包住 $\Omega$ 的封閉曲面（例如材料畫成矩形體，$\partial\Omega$ 就是上下左右前後六個面）：

$$
V_b\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\oiint_{\partial\Omega}\frac{\vec{P}\left(\vec{r}\,'\right)\cdot\vec{n}'}{\mathscr{r}}dA' + \frac{1}{4\pi\epsilon_0}\iiint_\Omega\frac{-\nabla'\cdot\vec{P}\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r'
$$

（「故意拆開寫，合起來寫也可以，反正可線性疊加。」）

**Step 4：數學形式的比對**（[▶ 47:48](https://youtu.be/QbxyS9FrUqc?t=2868)–[▶ 53:29](https://youtu.be/QbxyS9FrUqc?t=3209)）：用物理觀點看。複習：位於 $\vec{r}\,'$、帶電 $q$ 的點電荷，在 $\vec{r}$ 產生 $V = \frac{1}{4\pi\epsilon_0}\frac{q}{\left|\vec{r} - \vec{r}\,'\right|}$ + 任意附加常數。積分就是求和，一大票點電荷的電位疊加在一起：

- **體積分那項**：剩下的部分 $-\nabla'\cdot\vec{P}\,d^3 r'$ 是位於 $\vec{r}\,'$ 那一點上的電荷量，所以 $-\nabla'\cdot\vec{P}$ 就是那一點的**體電荷密度**。可以看成材料被極化後在那一點極化出的**束縛體電荷密度**：

$$
\rho_b\left(\vec{r}\,'\right) \equiv -\nabla'\cdot\vec{P}\left(\vec{r}\,'\right)
$$

- **面積分那項**：面積分或體積分，積分都是求和。$\vec{n}'\cdot\vec{P}\,dA'$ 是位於表面 $\partial\Omega$ 上 $\vec{r}\,'$ 點的電量，除以面積就是**面電荷密度**（不是體電荷密度）。可以看成材料被極化後在表面（圖上的六個面）極化出的**束縛面電荷密度**：

$$
\sigma_b\left(\vec{r}\,'\right) \equiv \vec{n}'\cdot\vec{P}\left(\vec{r}\,'\right)
$$

其中 $\vec{n}'$ 是表面 $\vec{r}\,'$ 點上**外法線方向**的單位向量。

【口頭】老師講 $\sigma_b$ 時一度漏了 $\vec{n}'$：「不好意思，等等等等，不是講錯，而是講漏了一個地方……還好我馬上發現錯誤，立刻更正，免得下次上課一開始再更正，那個很尷尬。」（[▶ 52:28](https://youtu.be/QbxyS9FrUqc?t=3148)–[▶ 53:29](https://youtu.be/QbxyS9FrUqc?t=3209)）

> **極化物質產生的靜電位**
> $$
> V_b\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\oiint_{\partial\Omega}\frac{\sigma_b\left(\vec{r}\,'\right)}{\mathscr{r}}dA' + \frac{1}{4\pi\epsilon_0}\iiint_\Omega\frac{\rho_b\left(\vec{r}\,'\right)}{\mathscr{r}}d^3 r',\qquad \sigma_b = \vec{n}'\cdot\vec{P},\quad \rho_b = -\nabla'\cdot\vec{P}
> $$
> 極化物質的電位，等於表面上的束縛面電荷 $\sigma_b$ 加上內部的束縛體電荷 $\rho_b$ 產生的電位。

**到目前為止只是數學形式的比對**（[▶ 50:25](https://youtu.be/QbxyS9FrUqc?t=3025)、[▶ 53:59](https://youtu.be/QbxyS9FrUqc?t=3239)–[▶ 54:31](https://youtu.be/QbxyS9FrUqc?t=3271)）：還沒有真正講到物理意義。是不是真的有這樣的 $\rho_b$、$\sigma_b$，是不是真的有物理來源？下個禮拜要強調：**物理上也真的有這麼一回事**，可以解釋這兩者的物理來源。「下個禮拜見真章，今天講到這。」

【課本補充】Griffiths Eqs. (4.10)–(4.13)（p. 174）同一推導，得 $\sigma_b \equiv \vec{P}\cdot\hat{n}$（4.11）、$\rho_b \equiv -\nabla\cdot\vec{P}$（4.12），以及 $V = \frac{1}{4\pi\epsilon_0}\oint_{\mathcal{S}}\frac{\sigma_b}{\mathscr{r}}da' + \frac{1}{4\pi\epsilon_0}\int_{\mathcal{V}}\frac{\rho_b}{\mathscr{r}}d\tau'$（4.13）。課本接著做 Example 4.2：均勻極化的球，$\rho_b = 0$、$\sigma_b = P\cos\theta$，正好是第 045、048 集例題七特例的面電荷分佈，所以球內電場均勻 $\vec{E} = -\frac{1}{3\epsilon_0}\vec{P}$（Eq. 4.14），球外是位於球心、$\vec{p} = \frac{4}{3}\pi R^3\vec{P}$ 的理想電偶極（Eq. 4.15）。本集未講。

---

## 6. 一頁速查表

| 項目 | 公式／內容 | 關鍵一步 |
|---|---|---|
| 塊材 | $\vec{P} = \vec{P}\left(\vec{E}_{\text{total}}\right)$，$\vec{E}_{\text{total}} = \vec{E}_{\text{外}} + \vec{E}_b$ | 其他小電偶極的場也作用在這一點 |
| 破不了的圓圈 | $\vec{P} \leftrightarrow \vec{E}_b$ 互相依賴 | 只在宏觀存在；破法：QED（算不動）或實驗 → 宏觀參數 |
| $V_b$ 積分式 | $V_b = \frac{1}{4\pi\epsilon_0}\iiint_\Omega\frac{\vec{P}\cdot\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}d^3 r'$ | 每一小塊 $\vec{P}\,d^3 r'$ 視為理想電偶極（合理性下週） |
| 改寫 | $\vec{P}\cdot\nabla'\frac{1}{\mathscr{r}} = \nabla'\cdot\frac{\vec{P}}{\mathscr{r}} - \frac{1}{\mathscr{r}}\nabla'\cdot\vec{P}$ | $\nabla'\frac{1}{\mathscr{r}} = \frac{\vec{e}_{\mathscr{r}}}{\mathscr{r}^2}$；散度定理 |
| 束縛面電荷 | $\sigma_b = \vec{n}'\cdot\vec{P}$ | 面積分項與點電荷電位比對 |
| 束縛體電荷 | $\rho_b = -\nabla'\cdot\vec{P}$ | 體積分項與點電荷電位比對 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $\sigma_b$、$\rho_b$ 的物理來源 | 第 053 集（2-1 極化電荷的物理來源） |
| 每一小塊能否視為理想電偶極 | 下週（第 053 集之後）；Griffiths §4.2.3 |
| 宏觀參數（描述電性） | 第四章後續各集 |

---

## 附：本集一句話總結

> **塊材的 $\vec{P}$ 由總電場決定，而總電場又含 $\vec{P}$ 自己產生的 $\vec{E}_b$——這個「破不了的圓圈」只是宏觀假象，實務上靠實驗歸納出宏觀參數來破；把極化材料切成無窮多個理想電偶極、疊加後用散度定理改寫，極化物質的電位就等於束縛面電荷 $\sigma_b = \vec{n}'\cdot\vec{P}$ 與束縛體電荷 $\rho_b = -\nabla'\cdot\vec{P}$ 產生的電位。**

---

## ⚠️ 待確認清單

1. **講者姓名線索**（[▶ 28:20](https://youtu.be/QbxyS9FrUqc?t=1700)）：講者舉「我這個人不是一個點」的例子時，whisper 兩次轉寫為「我林立這個人」「你說我灵力位於空間的某一個點上」，依此推定為中興大學物理系林立教授，惟同音字須待人工最終確認（與[第 001 集](001-linear-independence-and-basis.md)一併核對）。

---

*筆記依據中興大學物理系「電磁學（二）」1-3 錄影逐字稿（whisper large-v3-turbo，55:02）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §4.2.1 整理。*
