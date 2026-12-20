---
course: 電磁學（四）（中興大學物理系）
episode: 155
lecture: 電磁學（四）1-1 電磁學規律的羅倫茲協變性
date: 2021-06-16（YouTube 上傳日）
video: https://youtu.be/ZYoIpUwl_pg
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §12.3.3–12.3.5（pp. 562–571，Eqs. 12.118–12.137）（PDF pp. 581–590）。講者用 $x_4 = ict$ 的虛時間記法，Griffiths 用實的 $x^0 = ct$ 與 Minkowski 度規，兩邊公式的正負號與 $i$ 因子不同
---

# 第 155 集 · 電磁學（四）1-1：電磁學規律的羅倫茲協變性——電荷是 Lorentz 不變量、$\rho$ 是四維電流密度的第四分量、電荷守恆的協變式、電磁勢組成四維向量場、Lorenz 規範的協變性、電磁場強度張量 $F_{\mu\nu}$、Maxwell 方程與 Lorentz 力的協變式：古典電磁學自動合乎特殊相對論 [▶ 影片](https://youtu.be/ZYoIpUwl_pg)

← 上一集：[154（天線和天線陣列的電磁輻射）](154-antennas-and-antenna-arrays.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[156（電磁場的變換性質）](PROGRESS.md) →

> **課程**：電磁學（四）（Electromagnetism IV），國立中興大學物理學系 — 第 155 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（1:19:00，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §12.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> **背景**：本集上傳日（2021-06-16）早於電磁學（三）各集。講者多次說「我們前面講過」的四維速度、固有時間、長度收縮、四維向量場與張量場的定義、Lorentz 變換係數 $a_{\mu\nu}$ 等，都是特殊相對論課程的內容，不在本播放清單裡。本筆記沿用講者的記法：$x_\mu = \left(x_1, x_2, x_3, x_4\right) = \left(x, y, z, ict\right)$，所有指標都寫在下面，重複指標自動求和。小寫英文字母指標取 1–3，希臘字母取 1–4。四維向量不加箭頭。

> ⚠️ 逐字稿缺字（整集通用）：本集沒有靜音幻覺，但聽錯的字很多：「Einstein」→ 安因斯坦／阿因斯坦；「Lorentz 協變性」→ 罗伦兹斜变性／斜并性／写变性／鞋变性；「Lorentz 協變式」→ 罗伦兹写便是；「Lorentz 力」→ 罗伦兹利／罗伦之力；「質子」→ 直子；「粒子」→ 例子；「夸克」→ 款课；「零階張量」→ 凌阶账量／零接张量；「Lorentz 不變量」→ 罗伦子不变量／螺伦自不变量；「推導」→ 吹倒／推倒；「往下講」→ 往下降；「靜止」→ 禁止；「體積元」→ 体积一圆／体机缘／体积源；「乘」→ 呈／成；「慣性系」→ 冠信息／惯性性；「Jacobian」→ 亚扣变因子；「行列式取絕對值」→ 行列是在取决对峙；「表達式」→ 表达事实／表达师；「選取」→ 选举；「四維電流密度」→ 四维电四维号／电流密柱；「搞混」→ 告换；「求微分」→ 权为分；「向量場」→ 向量长／向两场；「量綱」→ 量刚／量缸；「固有電荷密度 $\rho_0$」→ Rolling；「純量」→ 存量／纯亮；「算符」→ 算幅；「偏微分」→ 偏为分／偏尾分／偏位分；「電磁勢」→ 电磁市场／电磁式；「磁荷」→ 磁壳；「有源、無源」→ 有缘、无缘／有原、无原／有元、无元；「代回」→ 盖回；「推導」→ 推动；「共振腔」→ 共振枪；「電場」→ 电厂；「輕忽、輕視」→ 侵蚀；「期中考」→ 其中考；「規範變換」→ 规范变幻；「$\psi$」→ 普希；「場」→ 场次；「依賴」→ 赖；「鑑於」→ 倦于；「取值」→ 曲值／取直；「恆等於」→ 横等于；「反對稱」→ 反对上；「張量場」→ 张量厂／张样场；「分量」→ 酸量；「交織」→ 缴获；「安培定律」→ 安推定律；「磁會生電」→ 磁汇升电；「內積」→ 内程；「縮並」→ 缩币／说并；「Maxwell 方程」→ max real function／Maxwell Function／Maxio方程；「互為表裡」→ 互差的（推定）；「合寫」→ 和谐／和显；「三同、二同一異、三異」→ 三同、二同一亿、三亿；「階乘」→ 阶层；「磁高斯定律」→ 茨高斯定律／斯高斯定律；「自洽」→ 自强；「伽瑪」→ 钢吗；「內項」→ 内向；「同伴」→ 铜蛋；「腳標」→ 脚镖；「古典電磁學自動合乎」→ 国典电磁学自动合合。

> 兌現電磁學（一）第 6 週「電磁學概論」的承諾：古典電磁學的「古典」只是「非量子」，**不是非相對論**——它自動合乎 Einstein 特殊相對論，不需任何修正。證法：把五個方程式（四個 Maxwell 方程＋Lorentz 力）寫成 **Lorentz 協變式**。出發點是實驗事實：**電荷與運動狀態無關，是 Lorentz 不變量**（四維純量）。體積元會長度收縮，所以 $\rho$ 不是不變量；由 $dq\,dx_4 = \rho\,d^4x$ 知 $\rho$ 的變換和 $x_4$ 一樣，是某四維向量場的第四分量。電荷守恆暗示這個向量場的前三分量是 $\vec{J}$；不能用 $\rho U_\mu$（$\rho$ 不是純量），要乘**固有電荷密度** $\rho_0$：$J_\mu = \rho_0U_\mu = \left(\vec{J}, ic\rho\right)$。電荷守恆寫成 $\partial_\mu J_\mu = 0$。接著以電磁勢為中介：Lorenz 規範中 $\square A_\mu = -\mu_0J_\mu$，所以 $A_\mu = \left(\vec{A}, \frac{i}{c}\phi\right)$ 也是四維向量場，Lorenz 條件 $\partial_\mu A_\mu = 0$ 也是協變式——一個慣性系取 Lorenz 規範，其他慣性系也是。由 $\vec{E}$、$\vec{B}$ 的勢表示式引入二階反對稱的**電磁場強度張量** $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$：六個獨立分量，三個是 $\vec{E}$、三個是 $\vec{B}$——電與磁不是各自的向量場，難怪電生磁、磁生電、在 Lorentz 變換下互相交織。有源的兩式合成 $\partial_\mu F_{\nu\mu} = \mu_0J_\nu$；無源的兩式合成 $\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0$（64 個式子只有 4 個有用）。Lorentz 力乘 $\gamma$ 成四維力 $K_\mu = qF_{\mu\nu}U_\nu$，力密度 $f_\mu = F_{\mu\nu}J_\nu$。承諾兌現。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 承諾與策略](#1-承諾與策略)
- [2. 電荷是 Lorentz 不變量，ρ 不是](#2-電荷是-lorentz-不變量ρ-不是)
- [3. 四維電流密度與電荷守恆](#3-四維電流密度與電荷守恆)
- [4. 電磁勢組成四維向量場](#4-電磁勢組成四維向量場)
- [5. 電磁場強度張量](#5-電磁場強度張量)
- [6. Maxwell 方程的協變式](#6-maxwell-方程的協變式)
- [7. Lorentz 力的協變式](#7-lorentz-力的協變式)
- [8. 一頁速查表](#8-一頁速查表)
- [9. 與後續集數的連結](#9-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 承諾、策略 | [▶ 00:00](https://youtu.be/ZYoIpUwl_pg?t=0) | §12.3（p. 550） |
| 電荷不變、$\rho$ 的變換 | [▶ 01:04](https://youtu.be/ZYoIpUwl_pg?t=64) | Eqs. 12.121–12.122（p. 565） |
| 四維電流密度、守恆 | [▶ 10:28](https://youtu.be/ZYoIpUwl_pg?t=628) | Eqs. 12.123–12.126（pp. 566–567） |
| 電磁勢四維向量 | [▶ 26:10](https://youtu.be/ZYoIpUwl_pg?t=1570) | §12.3.5、Eqs. 12.132–12.137（pp. 569–571） |
| 場強張量 | [▶ 44:03](https://youtu.be/ZYoIpUwl_pg?t=2643) | §12.3.3、Eqs. 12.118、12.133（p. 562） |
| Maxwell 協變式 | [▶ 51:54](https://youtu.be/ZYoIpUwl_pg?t=3114) | Eqs. 12.127、12.130（pp. 567–568） |
| Lorentz 力 | [▶ 1:11:06](https://youtu.be/ZYoIpUwl_pg?t=4266) | Eqs. 12.128–12.129（p. 568） |

---

## 1. 承諾與策略

[▶ 00:00](https://youtu.be/ZYoIpUwl_pg?t=0)

**承諾**（[▶ 00:00](https://youtu.be/ZYoIpUwl_pg?t=0)–[▶ 01:04](https://youtu.be/ZYoIpUwl_pg?t=64)）：電磁學（一）前五週介紹數學工具，第六週講三節課的電磁學概論時提過：古典電磁學的「古典」**僅僅只是非量子**，並沒有非相對論——古典電磁學自動合乎 Einstein 特殊相對論，不需要任何修正。當時說會證明，現在來證明。

**策略**（[▶ 01:04](https://youtu.be/ZYoIpUwl_pg?t=64)）：把古典電磁學的規律——五個方程式：四個 Maxwell 方程與一個 Lorentz 力方程——寫成具有 **Lorentz 協變性**的形式（Lorentz 協變式）。做成功了，就證明了。

---

## 2. 電荷是 Lorentz 不變量，ρ 不是

[▶ 01:04](https://youtu.be/ZYoIpUwl_pg?t=64)

**實驗事實**（[▶ 01:04](https://youtu.be/ZYoIpUwl_pg?t=64)–[▶ 03:44](https://youtu.be/ZYoIpUwl_pg?t=224)）：大量實驗數據表明：任何帶電粒子——基本粒子（電子、正電子）或複合粒子（質子、中子）——的電荷量 $q$，與粒子相對實驗室參考系的運動狀態**無關**。例如中子由三個夸克組成，帶電量是零；它的 $q = 0$ 這件事與它相對做實驗的人怎麼運動無關。所以 **$q$ 是 Lorentz 不變量**（四維純量，即零階張量）。這是實驗結果，**推導不出來**，作為經驗定律往下講。

**Step 1：$dq$ 也不變**（[▶ 03:44](https://youtu.be/ZYoIpUwl_pg?t=224)–[▶ 05:16](https://youtu.be/ZYoIpUwl_pg?t=316)）：帶電粒子可能是複合粒子、有大小，或乾脆考慮空間中一坨電荷分布。把它虛擬地無限細分，每一小塊的電量 $dq$ 也是電荷，所以也是 Lorentz 不變量：

$$
q = \int dq,\qquad dq = \rho\,d^3x
$$

**Step 2：三維體積元不是不變量**（[▶ 05:16](https://youtu.be/ZYoIpUwl_pg?t=316)–[▶ 07:18](https://youtu.be/ZYoIpUwl_pg?t=438)）：一塊體積元相對慣性系 $S'$ 靜止，$S'$ 相對 $S$ 以 $v$ 等速運動。$S'$ 測到的是**固有體積**（相對靜止測得的量，右下角記 0）；$S$ 測到的，沿運動方向長度收縮，多一個 $\frac{1}{\gamma}$：

$$
d^3x = \frac{1}{\gamma}d^3x_0
$$

所以 $d^3x$ 不是不變量，$\rho$ 也不是。

**Step 3：$\rho$ 怎麼變換**（[▶ 07:18](https://youtu.be/ZYoIpUwl_pg?t=438)–[▶ 10:28](https://youtu.be/ZYoIpUwl_pg?t=628)）：$dq = \rho\,d^3x$ 兩邊乘 $dx_4$（$x_4 = ict$）：

$$
dq\,dx_4 = \rho\,dx_1dx_2dx_3dx_4 = \rho\,d^4x
$$

四維時空體積元 $d^4x$ 是 Lorentz 不變量。證明：從 $x'$ 換到 $x$ 在代數上只是變數變換，轉換因子是 Jacobian，而它剛好是 Lorentz 變換係數 $a_{\mu\nu}$ 組成的四階方陣的行列式取絕對值，等於 $+1$：

$$
d^4x' = \left|\det\left(a_{\mu\nu}\right)\right|d^4x = d^4x
$$

左邊 $dq$ 不變、$d^4x$ 不變，所以 $\rho$ 的變換性質和 $dx_4$（即 $x_4$）相同——**$\rho$ 是另一個四維向量場的第四分量**。

---

## 3. 四維電流密度與電荷守恆

[▶ 10:28](https://youtu.be/ZYoIpUwl_pg?t=628)

**電荷守恆的暗示**（[▶ 10:28](https://youtu.be/ZYoIpUwl_pg?t=628)–[▶ 12:07](https://youtu.be/ZYoIpUwl_pg?t=727)）：定義性的電荷守恆定律

$$
\nabla\cdot\vec{J} + \frac{\partial\rho}{\partial t} = 0
$$

觀察者可以選不同的慣性系觀察電荷是否守恆；那是物理事實，不應因慣性系的選取而不同（物理定律的客觀性）。這強烈暗示：$\rho$ 所在的四維向量場，前三分量是 $\vec{J}$。

**Step 1：不能乘 $\rho$**（[▶ 12:07](https://youtu.be/ZYoIpUwl_pg?t=727)–[▶ 15:14](https://youtu.be/ZYoIpUwl_pg?t=914)）：$\vec{J} = \rho\vec{v}$，所以想比照辦理：四維速度（前面講過）

$$
U_\mu = \frac{dx_\mu}{d\tau} = \gamma\left(\vec{v}, ic\right)
$$

（$\tau$ 是固有時間，轉成慣性系的 $t$ 多一個 $\gamma$。）但 $U_\mu$ 已是四維向量，要得到四維向量場，乘上去的必須是**純量**——$\rho$ 不是純量，不能乘。另一方面量綱要對：乘上去的東西必須有體電荷密度的量綱。

**Step 2：固有電荷密度**（[▶ 15:14](https://youtu.be/ZYoIpUwl_pg?t=914)–[▶ 18:52](https://youtu.be/ZYoIpUwl_pg?t=1132)）：一坨電荷在它自己的靜止系中測到的密度 $\rho_0 = \frac{dq}{d^3x_0}$。$dq$ 不變；固有體積元也不變——因為相對靜止時 $dx_4 = ic\,d\tau$，$d\tau$ 是 Lorentz 純量（前面證過），而 $d^3x_0\,ic\,d\tau = d^4x$ 不變。所以 $\rho_0$ 是四維純量場，$\rho_0 = \frac{\rho}{\gamma}$：

$$
J_\mu \equiv \rho_0U_\mu = \left(\vec{J}, ic\rho\right) = \left(J_x, J_y, J_z, ic\rho\right)
$$

量綱正確，而且是四維向量場——**四維電流密度向量場**。$\rho$ 果然不是 Lorentz 不變量，而是它的第四分量（除以 $ic$）。

**Step 3：前三分量也對**（[▶ 19:23](https://youtu.be/ZYoIpUwl_pg?t=1163)–[▶ 21:28](https://youtu.be/ZYoIpUwl_pg?t=1288)）：時段 $dt$ 內沿 $x$ 方向通過面積元 $dx_2dx_3$ 的電量：

$$
dq = J_1\,dx_2\,dx_3\,dt = J_1\,dx_2\,dx_3\frac{dx_4}{ic}
$$

$dq$ 與 $d^4x$ 都不變，所以 $J_1$ 的變換性質和 $dx_1$ 一樣——合理。

**Step 4：長度平方**（[▶ 22:00](https://youtu.be/ZYoIpUwl_pg?t=1320)–[▶ 23:01](https://youtu.be/ZYoIpUwl_pg?t=1381)）：任何四維向量場的長度平方是不變量：

$$
J_\mu J_\mu = \rho_0^2U_\mu U_\mu = -c^2\rho_0^2
$$

**Step 5：電荷守恆的協變式**（[▶ 23:01](https://youtu.be/ZYoIpUwl_pg?t=1381)–[▶ 25:08](https://youtu.be/ZYoIpUwl_pg?t=1508)）：$\frac{\partial\rho}{\partial t} = \frac{\partial\left(ic\rho\right)}{\partial\left(ict\right)} = \frac{\partial J_4}{\partial x_4}$：

$$
\frac{\partial J_\mu}{\partial x_\mu} = 0
$$

（$x$ 是「懶人符號」，總體代表 $x_1$–$x_4$。）左邊是向量場被向量偏微分算符作用、所有指標求和，是四維純量場；右邊是四維零純量場——Lorentz 協變式。所以一個慣性系有電荷守恆，轉到任何其他慣性系也有，理當如此。

---

## 4. 電磁勢組成四維向量場

[▶ 25:08](https://youtu.be/ZYoIpUwl_pg?t=1508)

**為什麼需要中介**（[▶ 25:08](https://youtu.be/ZYoIpUwl_pg?t=1508)–[▶ 26:41](https://youtu.be/ZYoIpUwl_pg?t=1601)）：有了好的開始，接著向電磁場進軍。直接處理電磁場數學稍複雜，需要中介：電磁勢 $\phi\left(\vec{r}, t\right)$、$\vec{A}\left(\vec{r}, t\right)$。

**快速複習**（[▶ 26:41](https://youtu.be/ZYoIpUwl_pg?t=1601)–[▶ 29:55](https://youtu.be/ZYoIpUwl_pg?t=1795)）：Maxwell 方程分兩組：兩個有源、兩個無源。無源是因為自然界至今沒找到磁荷——有的話，磁高斯定律右邊會有磁荷項、法拉第定律右邊會有磁流項。由磁高斯定律引入 $\vec{B} = \nabla\times\vec{A}$，代回法拉第定律得 $\vec{E} = -\nabla\phi - \partial_t\vec{A}$（比靜電學多一項；電磁學（一）的純量勢用 $V$，現在改用 $\phi$）。規範變換下 $\vec{E}$、$\vec{B}$ 不變——規範對稱，物理學中對稱性與不變性是同一詞。代入兩個有源式，在 Lorenz 規範中：

$$
\square\vec{A} = -\mu_0\vec{J},\qquad \square\phi = -\frac{\rho}{\epsilon_0},\qquad \square \equiv \nabla^2 - \frac{1}{c^2}\frac{\partial^2}{\partial t^2} = \frac{\partial^2}{\partial x_\mu\partial x_\mu}
$$

**Step 1：合寫**（[▶ 29:55](https://youtu.be/ZYoIpUwl_pg?t=1795)–[▶ 31:00](https://youtu.be/ZYoIpUwl_pg?t=1860)）：右邊的 $\vec{J}$、$ic\rho$ 合組成四維向量場，所以兩式合寫成

$$
\square A_\mu = -\mu_0J_\mu,\qquad A_\mu = \left(\vec{A}, \frac{i}{c}\phi\right)
$$

「這個式子太重要了」：Lorenz 規範中的向量勢與純量勢合在一起，也組成四維向量場（電磁勢場）。$\square$ 可證明是純量算符；左右兩邊都是四維向量場，所以是 Lorentz 協變式。

> 以下**不是逐字稿內容**，是驗算：第四分量 $\square\left(\frac{i}{c}\phi\right) = -\mu_0ic\rho$ ⇒ $\square\phi = -\mu_0c^2\rho = -\frac{\rho}{\epsilon_0}$，用 $\mu_0\epsilon_0 = \frac{1}{c^2}$。

【口頭】（[▶ 31:00](https://youtu.be/ZYoIpUwl_pg?t=1860)–[▶ 33:03](https://youtu.be/ZYoIpUwl_pg?t=1983)）從電磁學（一）學到（三），越是繁雜、艱深的古典電磁學問題，越依賴電磁勢。電磁學（三）講波導管、共振腔時直接用電場磁場，因為方程還不太複雜；講到電磁輻射就非得引入電磁勢不可。不要因為它們是輔助場、在古典範圍內可能沒什麼物理意義就輕忽它們，「我們將來要很依賴它們」。

**Step 2：Lorenz 規範也是協變的**（[▶ 35:13](https://youtu.be/ZYoIpUwl_pg?t=2113)–[▶ 39:25](https://youtu.be/ZYoIpUwl_pg?t=2365)）：

$$
\nabla\cdot\vec{A} + \frac{1}{c^2}\frac{\partial\phi}{\partial t} = 0\qquad\Longleftrightarrow\qquad \frac{\partial A_\mu}{\partial x_\mu} = 0
$$

左邊 $\mu$ 被求和掉，是四維純量場，等於零純量場。意思：相對某慣性系取 Lorenz 規範，相對其他慣性系也是——各慣性系地位平等，很合理。講者回顧電磁學（三）的一道期中考題：在某慣性系、$t = 0$ 取 Lorenz 規範，證明往後任何時刻 $\vec{A}$、$\phi$ 仍留在 Lorenz 規範（見第 140 集）。電磁學（一）到（三）始終停在一個慣性系（通常是實驗室參考系）講話，從不做慣性系之間的變換；講到特殊相對論才牽涉到。所以 Lorenz 規範要注意兩件事：**時間上**維持（期中考題），**慣性系之間**也維持（本式）。

**思考問題**（[▶ 39:25](https://youtu.be/ZYoIpUwl_pg?t=2365)–[▶ 40:57](https://youtu.be/ZYoIpUwl_pg?t=2457)）：規範變換的兩個式子是否也能寫成協變式？若能，表示在某慣性系做規範變換，相對其他慣性系也是在做相對應的規範變換。那麼 $\psi\left(\vec{r}, t\right)$ 應該是純量場，還是別的東西？

> 以下**不是逐字稿內容**，是推論的答案：$\vec{A}' = \vec{A} + \nabla\psi$、$\phi' = \phi - \partial_t\psi$ 可合寫為 $A'_\mu = A_\mu + \frac{\partial\psi}{\partial x_\mu}$（第四分量：$\frac{i}{c}\phi' = \frac{i}{c}\phi + \frac{1}{ic}\partial_t\psi$）。要讓兩邊都是四維向量場，$\frac{\partial\psi}{\partial x_\mu}$ 必須是四維向量場，所以 $\psi$ 應為四維**純量場**（Griffiths Eq. 12.135 同）。

**Step 3：變換式**（[▶ 40:57](https://youtu.be/ZYoIpUwl_pg?t=2457)–[▶ 44:03](https://youtu.be/ZYoIpUwl_pg?t=2643)）：$A_\mu A_\mu$ 是不變量。$A_\mu$ 是四維向量場，所以在 Lorentz 變換下 $A'_\mu\left(x'\right) = a_{\mu\nu}A_\nu\left(x\right)$，$x'$ 與 $x$ 是**同一個時空點**在兩個慣性系的座標——這是四維向量**場**的變換式，不是四維向量的。寫開來是四個式子（兩慣性系座標軸同向的特殊情形）；一般情形分成垂直與平行於相對速度的分量（講者補上漏寫的括號與 $\vec{v}\cdot\vec{A}$）。

> 以下**不是逐字稿內容**：板書的一般式字幕沒念出，依 $A_\mu = \left(\vec{A}, \frac{i}{c}\phi\right)$ 類比 $\left(\vec{r}, ict\right)$ 的 Lorentz 變換補出（$S'$ 相對 $S$ 以 $\vec{v}$ 運動）：
> $$\vec{A}'_\perp = \vec{A}_\perp,\qquad \vec{A}'_\parallel = \gamma\left(\vec{A}_\parallel - \frac{\vec{v}}{c^2}\phi\right),\qquad \phi' = \gamma\left(\phi - \vec{v}\cdot\vec{A}\right)$$

---

## 5. 電磁場強度張量

[▶ 44:03](https://youtu.be/ZYoIpUwl_pg?t=2643)

**暗示**（[▶ 44:03](https://youtu.be/ZYoIpUwl_pg?t=2643)–[▶ 45:36](https://youtu.be/ZYoIpUwl_pg?t=2736)）：$\vec{E} = -\nabla\phi - \partial_t\vec{A}$、$\vec{B} = \nabla\times\vec{A}$：一個向量偏微分算符作用在四維向量場 $A_\mu$ 上得到 $\vec{E}$ 與 $\vec{B}$——暗示 $\vec{E}$、$\vec{B}$ 是某個統一的量的不同面貌（不同分量），而那個量應該是**二階張量場**。例如

$$
E_1 = -\frac{\partial\phi}{\partial x} - \frac{\partial A_x}{\partial t},\qquad B_1 = \frac{\partial A_3}{\partial x_2} - \frac{\partial A_2}{\partial x_3}
$$

**Step 1：定義**（[▶ 45:36](https://youtu.be/ZYoIpUwl_pg?t=2736)–[▶ 47:11](https://youtu.be/ZYoIpUwl_pg?t=2831)）：

$$
F_{\mu\nu}\left(x\right) \equiv \frac{\partial A_\nu}{\partial x_\mu} - \frac{\partial A_\mu}{\partial x_\nu}
$$

可以證明是二階張量場（類似的證明課堂示範過、期中考考過，交給大家）。它是**反對稱**的。

**Step 2：獨立分量**（[▶ 47:11](https://youtu.be/ZYoIpUwl_pg?t=2831)–[▶ 47:41](https://youtu.be/ZYoIpUwl_pg?t=2861)）：16 個分量；對角 4 個（$F_{11}$–$F_{44}$）為零，剩 12 個；反對稱 $F_{21} = -F_{12}$ 等，只有 6 個獨立。

**Step 3：$F_{j4}$**（[▶ 47:41](https://youtu.be/ZYoIpUwl_pg?t=2861)–[▶ 48:41](https://youtu.be/ZYoIpUwl_pg?t=2921)）：$A_4 = \frac{i}{c}\phi$，$x_4 = ict$：

$$
F_{j4} = \frac{i}{c}\frac{\partial\phi}{\partial x_j} - \frac{1}{ic}\frac{\partial A_j}{\partial t} = \frac{i}{c}\left(\frac{\partial\phi}{\partial x_j} + \frac{\partial A_j}{\partial t}\right) = -\frac{i}{c}E_j
$$

除了一個 $-\frac{i}{c}$ 之外就是電場的第 $j$ 分量；$F_{4j} = -F_{j4}$。

**Step 4：$F_{ij}$**（[▶ 48:41](https://youtu.be/ZYoIpUwl_pg?t=2921)–[▶ 49:13](https://youtu.be/ZYoIpUwl_pg?t=2953)）：$i \neq j$，若 $i, j, k$ 是 1, 2, 3 的循環排列，$F_{ij} = B_k$。

**Step 5：方陣**（[▶ 49:13](https://youtu.be/ZYoIpUwl_pg?t=2953)–[▶ 49:46](https://youtu.be/ZYoIpUwl_pg?t=2986)）：任何二階張量都可寫成四階方陣：

$$
F_{\mu\nu} = \begin{pmatrix} 0 & B_3 & -B_2 & -\frac{i}{c}E_1 \\ -B_3 & 0 & B_1 & -\frac{i}{c}E_2 \\ B_2 & -B_1 & 0 & -\frac{i}{c}E_3 \\ \frac{i}{c}E_1 & \frac{i}{c}E_2 & \frac{i}{c}E_3 & 0 \end{pmatrix}
$$

稱為**電磁場強度張量**（簡稱場強張量），四維時空二階反對稱張量場。

**意義**（[▶ 49:46](https://youtu.be/ZYoIpUwl_pg?t=2986)–[▶ 51:54](https://youtu.be/ZYoIpUwl_pg?t=3114)）：原來**電場、磁場都不是向量場**，而是同一個二階反對稱張量場的不同分量。難怪電與磁有關聯：修正後的安培定律告訴我電生磁，法拉第定律告訴我磁生電；難怪在 Lorentz 變換下它們互相交織、變來變去。這種關聯是本質上的，絕對不是偶然。

【課本補充】Griffiths §12.3.3 用實的 $x^0 = ct$ 與 Minkowski 度規，場強張量寫成 $F^{\mu\nu}$（Eq. 12.118），並有對偶張量 $G^{\mu\nu}$（Eq. 12.120）；$F^{\mu\nu} = \partial^\mu A^\nu - \partial^\nu A^\mu$（Eq. 12.133）。

---

## 6. Maxwell 方程的協變式

[▶ 51:54](https://youtu.be/ZYoIpUwl_pg?t=3114)

**有源的兩式**（[▶ 52:25](https://youtu.be/ZYoIpUwl_pg?t=3145)–[▶ 1:00:40](https://youtu.be/ZYoIpUwl_pg?t=3640)）：$\rho$、$\vec{J}$ 合組成四維向量場，$\vec{E}$、$\vec{B}$ 是 $F_{\mu\nu}$ 的分量，所以有源的兩式看起來可寫成「$F$ 被偏微分、做恰當的縮並 = 常數 × $J$」。

- **高斯定律**（[▶ 54:33](https://youtu.be/ZYoIpUwl_pg?t=3273)–[▶ 56:04](https://youtu.be/ZYoIpUwl_pg?t=3364)）：$\frac{i}{c}E_j$ 分別是 $F_{41}$、$F_{42}$、$F_{43}$。$\nabla\cdot\vec{E} = \frac{\rho}{\epsilon_0}$ 兩邊乘 $\frac{i}{c}$，用 $\mu_0\epsilon_0 = \frac{1}{c^2}$，右邊變成 $\mu_0J_4$。故意加入 $\frac{\partial F_{44}}{\partial x_4}$（$F_{44}$ 恆為零函數，加一個零沒關係）：

$$
\frac{\partial F_{4\mu}}{\partial x_\mu} = \mu_0J_4
$$

- **修正後的安培定律**（[▶ 56:04](https://youtu.be/ZYoIpUwl_pg?t=3364)–[▶ 58:40](https://youtu.be/ZYoIpUwl_pg?t=3520)）：三個分量式。看第一個：故意加入恆為零的 $\frac{\partial F_{11}}{\partial x_1}$。講者途中正負號弄錯又更正：「對不起，這邊沒有負號，是正號，我剛才搞錯了」「大家回去自己再驗證一下這些符號」。第 $j$ 個分量式：

$$
\frac{\partial F_{j\mu}}{\partial x_\mu} = \mu_0J_j,\qquad j = 1, 2, 3
$$

> 以下**不是逐字稿內容**，是第一分量的驗算：$\frac{\partial F_{12}}{\partial x_2} + \frac{\partial F_{13}}{\partial x_3} + \frac{\partial F_{14}}{\partial x_4} = \frac{\partial B_3}{\partial y} - \frac{\partial B_2}{\partial z} + \frac{1}{ic}\frac{\partial}{\partial t}\left(-\frac{i}{c}E_1\right) = \left(\nabla\times\vec{B}\right)_1 - \frac{1}{c^2}\frac{\partial E_1}{\partial t} = \mu_0J_1$。

**合寫**（[▶ 58:40](https://youtu.be/ZYoIpUwl_pg?t=3520)–[▶ 1:00:40](https://youtu.be/ZYoIpUwl_pg?t=3640)）：一個式子代表四個：

$$
\frac{\partial F_{\nu\mu}}{\partial x_\mu} = \mu_0J_\nu
$$

$\nu = 4$ 是高斯定律，$\nu = 1, 2, 3$ 是修正後安培定律的三個分量。協變的理由：二階張量場被偏微分本是三階張量場，兩個指標縮並後成一階張量場（向量場）；向量場等於向量場。

**無源的兩式**（[▶ 1:00:40](https://youtu.be/ZYoIpUwl_pg?t=3640)–[▶ 1:02:11](https://youtu.be/ZYoIpUwl_pg?t=3731)）：它們當初幫我們引入電磁勢，和 $\vec{B} = \nabla\times\vec{A}$、$\vec{E} = -\nabla\phi - \partial_t\vec{A}$ 互為表裡；要用 $F_{\mu\nu}$ 的反對稱性質。磁高斯定律 1 個式子＋法拉第定律 3 個分量式，共 4 個，可合寫成（**沒有求和**，$\lambda, \mu, \nu$ 各自獨立地在 1–4 取值）：

$$
\frac{\partial F_{\mu\nu}}{\partial x_\lambda} + \frac{\partial F_{\nu\lambda}}{\partial x_\mu} + \frac{\partial F_{\lambda\mu}}{\partial x_\nu} = 0
$$

**為什麼協變**（[▶ 1:02:11](https://youtu.be/ZYoIpUwl_pg?t=3731)–[▶ 1:04:18](https://youtu.be/ZYoIpUwl_pg?t=3858)）：左邊每一項是三階張量場，相加仍是三階張量場；$F$ 本身反對稱、三個指標又循環排列，可以證明左邊是**全反對稱**的（交換任兩個指標出一個負號）。右邊是三階零張量場（所有分量都是零函數，換到任何慣性系也是）。三階全反對稱張量場等於三階零張量場，自洽，具 Lorentz 協變性。

**64 個式子裡只有 4 個有用**（[▶ 1:04:18](https://youtu.be/ZYoIpUwl_pg?t=3858)–[▶ 1:09:30](https://youtu.be/ZYoIpUwl_pg?t=4170)）：
- 三個指標各取 1–4，本來 $4^3 = 64$ 個方程式。
- 左邊全反對稱，所以三個指標「三同」或「二同一異」時，只給出 $0 = 0$——對，但沒用。
- 「三異」：$4 \times 3 \times 2 = 24$ 個；但 $\lambda\mu\nu$ 循環排列左邊形式不變，所以只有 $24 \div 3 = 8$ 個不同的方程式。$8 = 2 + 6$：
  - **6 個**含 4（另兩個取 12/21、23/32、31/13）：每對互換只差一個負號，只給 **3 個**方程式——法拉第定律的三個分量（習題）。
  - **2 個**不含 4（123 與 132）：互換差一個負號，只給 **1 個**方程式——磁高斯定律（習題）。

講者總結時說其餘 60 個中「56 個給 $0 = 0$、4 個給重複的訊息」。

> 以下**不是逐字稿內容**，是依上面的排列組合重算：有指標相同的是 $64 - 24 = 40$ 個（$0 = 0$）；三異的 24 個中，扣掉 4 個有用的，其餘 **20 個**是重複（循環排列或差一個負號）。所以應是「40 個 $0 = 0$、20 個重複」，講者口述的 56／4 是口誤；結論（只有 4 個有用）不變。

**結論**（[▶ 1:09:30](https://youtu.be/ZYoIpUwl_pg?t=4170)–[▶ 1:11:06](https://youtu.be/ZYoIpUwl_pg?t=4266)）：四個 Maxwell 方程都能寫成 Lorentz 協變式——有源的：一階張量場等於一階張量場；無源的：三階全反對稱張量場等於三階零張量場，一切自洽。Maxwell 方程組這部分自動合乎特殊相對論，不需修正。電、磁有內在本質的關聯，難怪 Lorentz 變換下會互相轉來轉去，也難怪電生磁、磁生電。

【課本補充】Griffiths Eqs. 12.127 與 12.130 用對偶張量寫無源的兩式：$\partial_\nu G^{\mu\nu} = 0$，與這裡的循環和等價。

---

## 7. Lorentz 力的協變式

[▶ 1:11:06](https://youtu.be/ZYoIpUwl_pg?t=4266)

**四維力**（[▶ 1:11:06](https://youtu.be/ZYoIpUwl_pg?t=4266)–[▶ 1:12:47](https://youtu.be/ZYoIpUwl_pg?t=4367)）：Lorentz 力是古典電磁學的第五個方程，同樣是推導不出來、由實驗歸納的經驗定律。要寫成協變式，它得是某個四維力向量的前三分量，還要找到第四個同伴。把牛頓第二定律 $\vec{F} = \frac{d\vec{p}}{dt}$ 做特殊相對論修正成 $\frac{dP_\mu}{d\tau} = K_\mu$ 後，四維力與三維力的關係是

$$
K_\mu = \gamma\left(\vec{F}, \frac{i}{c}\vec{F}\cdot\vec{v}\right)
$$

多出的 $\gamma$ 是從對固有時間微分轉成對慣性系 $t$ 微分來的——要小心這個 $\gamma$。

**Step 1：Lorentz 力的第四分量**（[▶ 1:13:17](https://youtu.be/ZYoIpUwl_pg?t=4397)–[▶ 1:14:19](https://youtu.be/ZYoIpUwl_pg?t=4459)）：代入 $\vec{F}_L = q\left(\vec{E} + \vec{v}\times\vec{B}\right)$；取內積時磁力與 $\vec{v}$ 的內積為零——**磁力不做功**：

$$
K_{L4} = \gamma\frac{i}{c}q\vec{E}\cdot\vec{v}
$$

**Step 2：合寫**（[▶ 1:14:19](https://youtu.be/ZYoIpUwl_pg?t=4459)–[▶ 1:15:21](https://youtu.be/ZYoIpUwl_pg?t=4521)）：$K_{L4}$ 可寫成 $qF_{4\nu}U_\nu$；第一分量代入一看也是這個形式：

$$
K_{L\mu} = qF_{\mu\nu}U_\nu
$$

二階張量場乘四維向量、對 $\nu$ 求和，剩一個指標，是四維向量場。$q$ 是 Lorentz 純量。Lorentz 力不需任何修正，乘上 $\gamma$ 就是四維 Lorentz 力的前三分量，第四個同伴也找到了。

> 以下**不是逐字稿內容**，是第一分量的驗算（$U_\nu = \gamma\left(\vec{v}, ic\right)$）：$q\left(F_{12}U_2 + F_{13}U_3 + F_{14}U_4\right) = q\gamma\left[B_3v_2 - B_2v_3 + \left(-\frac{i}{c}E_1\right)\left(ic\right)\right] = q\gamma\left[E_1 + \left(\vec{v}\times\vec{B}\right)_1\right]$。

**Step 3：力密度**（[▶ 1:15:21](https://youtu.be/ZYoIpUwl_pg?t=4521)–[▶ 1:17:59](https://youtu.be/ZYoIpUwl_pg?t=4679)）：點電荷受 Lorentz 力；一坨電荷分布則是 Lorentz 力密度 $\vec{f}_L = \rho\vec{E} + \vec{J}\times\vec{B}$。$\vec{F}_L = \int\vec{f}_L\,d^3x$；把 $d^3x$ 寫成固有體積元多一個 $\frac{1}{\gamma}$，乘過去發現 $\gamma\vec{F}_L = \int\vec{f}_L\,d^3x_0$。$d^3x_0$ 不變，$\gamma\vec{F}_L$ 是四維力的前三分量，所以**力密度本身不必乘 $\gamma$**，直接是四維 Lorentz 力密度的前三分量：

$$
f_{L\mu} = F_{\mu\nu}J_\nu,\qquad f_{L4} = \frac{i}{c}\vec{J}\cdot\vec{E}
$$

（第四分量大家自己驗證。）

**承諾兌現**（[▶ 1:17:59](https://youtu.be/ZYoIpUwl_pg?t=4679)–[▶ 1:19:00](https://youtu.be/ZYoIpUwl_pg?t=4740)）：整個古典電磁學的規律——四個 Maxwell 方程加 Lorentz 力方程——通通可以改寫成 Lorentz 協變式。所以古典電磁學自動合乎 Einstein 特殊相對論，不需任何修正；老早對學生許下的諾言現在兌現了。下節課看電磁場在 Lorentz 變換下的變換性質。

【課本補充】Griffiths Eq. 12.128 寫成 $K^\mu = q\eta_\nu F^{\mu\nu}$（$\eta$ 是固有速度），Eq. 12.129 是它的空間分量。

---

## 8. 一頁速查表

| 項目 | 公式（$x_4 = ict$） | 關鍵一步 |
|---|---|---|
| 電荷 | $q$、$dq$ 是 Lorentz 不變量 | 實驗事實 |
| 體積元 | $d^3x = d^3x_0/\gamma$，$d^4x$ 不變 | Jacobian $= 1$ |
| 四維電流密度 | $J_\mu = \rho_0U_\mu = \left(\vec{J}, ic\rho\right)$ | 乘 $\rho_0$ 不乘 $\rho$ |
| 長度平方 | $J_\mu J_\mu = -c^2\rho_0^2$ | |
| 電荷守恆 | $\partial_\mu J_\mu = 0$ | $\partial_t\rho = \partial_4J_4$ |
| 四維勢 | $A_\mu = \left(\vec{A}, \frac{i}{c}\phi\right)$，$\square A_\mu = -\mu_0J_\mu$ | Lorenz 規範 |
| Lorenz 條件 | $\partial_\mu A_\mu = 0$ | 各慣性系都成立 |
| 規範變換 | $A'_\mu = A_\mu + \partial_\mu\psi$ | $\psi$ 是純量場（推論） |
| 場強張量 | $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$，$F_{j4} = -\frac{i}{c}E_j$，$F_{ij} = \epsilon_{ijk}B_k$ | 反對稱，6 個獨立分量 |
| 有源 Maxwell | $\partial_\mu F_{\nu\mu} = \mu_0J_\nu$ | 加恆零項 $F_{44}$、$F_{11}$ |
| 無源 Maxwell | $\partial_\lambda F_{\mu\nu} + \partial_\mu F_{\nu\lambda} + \partial_\nu F_{\lambda\mu} = 0$ | 64 式中 4 式有用 |
| 四維 Lorentz 力 | $K_\mu = qF_{\mu\nu}U_\nu = \gamma\left(\vec{F}_L, \frac{i}{c}q\vec{E}\cdot\vec{v}\right)$ | 磁力不做功 |
| 力密度 | $f_\mu = F_{\mu\nu}J_\nu$ | 不必乘 $\gamma$ |

---

## 9. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| $F_{\mu\nu}$ 是二階張量場 | 第 156 集：電磁場的變換性質 |
| Lorenz 規範在時間上的維持 | 回顧第 140 集 |
| 電磁勢的重要性 | 回顧第 138–141 集 |

---

## 附：本集一句話總結

> **電荷是 Lorentz 不變量，所以 $\rho$ 與 $\vec{J}$ 合成四維電流密度 $J_\mu = \rho_0U_\mu$，$\phi$ 與 $\vec{A}$ 合成四維勢 $A_\mu$，$\vec{E}$ 與 $\vec{B}$ 則是二階反對稱場強張量 $F_{\mu\nu} = \partial_\mu A_\nu - \partial_\nu A_\mu$ 的六個分量；電荷守恆、Lorenz 條件、四個 Maxwell 方程（$\partial_\mu F_{\nu\mu} = \mu_0J_\nu$ 與循環和為零）和 Lorentz 力（$K_\mu = qF_{\mu\nu}U_\nu$）全都寫得成協變式——古典電磁學自動合乎特殊相對論。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（四）」1-1 錄影逐字稿（whisper large-v3-turbo，1:19:00）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §12.3 整理。*
