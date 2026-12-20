---
course: 電磁學（二）（中興大學物理系）
episode: 53
lecture: 電磁學（二）2-1 極化電荷的物理來源
date: 2021-03-05（YouTube 上傳日）
video: https://youtu.be/auICOhA6nqk
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.2（pp. 176–178，Figs. 4.11–4.14）、§4.2.3（pp. 179–181，Eqs. 4.17–4.19，Fig. 4.16）（PDF pp. 195–200）
---

# 第 53 集 · 電磁學（二）2-1：束縛面／體電荷的物理來源與介質內部「真實偶極代換為理想偶極」的假微觀空間平均論證 [▶ 影片](https://youtu.be/auICOhA6nqk)

← 上一集：[052（極化物質所產生的靜電勢）](052-potential-of-polarized-object.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[054（極化介質之靜電勢表示式中之問題與例題一）](054-polarized-potential-issues-example-1.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 53 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（56:18，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.2.2–4.2.3（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 課堂即時發問與釐清
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「束縛電荷／束縛體電荷」→ 速伏電荷／速伏起電荷、「極化強度向量 $\vec{P}$」→ 大皮／大批、「電偶極」→ 電偶機／電偶棋／電郵機／電偶旗／電偶集／變偶極／建有機、「橫截面」→ 恆結面／橫接面、「外法線」→ 外發線／外發現、「散度」→ 三度、「量綱」→ 量剛、「真有其事」→ 真有歧視／真有形式、「$\epsilon_0$」→ y0、「$\Omega_\ell$」→ Omega L／Omita L／歐米達L、「埃（angstrom）」→ Omstrang／Ostrum、「介觀尺度」→ 戒觀尺度、「場點／源點」→ 長點／遠點、「假微觀／真微觀」→ 假圍觀／真圍觀、「空間平均」→ 空間平均、「逃過一劫」→ 逃過一幾。板書空檔（`08:40–09:27`、`29:40–30:28`、`38:05–38:34`、`46:26–47:56`、`49:40–51:24`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集徹底解答第四章極化理論的兩大深層物理問題：前半段針對第 52 集單憑數學形式對比得到的束縛電荷 $\sigma_b = \vec{P}\cdot\vec{n}$ 與 $\rho_b = -\nabla\cdot\vec{P}$，先做量綱檢驗，再分別以**斜切均勻極化圓柱**與**非均勻極化＋束縛電荷守恆＋散度定理**，證明兩者在物理上是**真有其事的真實電荷累積**；後半段直擊最棘手的理論漏洞——既然真實介質由有限尺寸的**真實微觀電偶極**組成，憑什麼能用**理想電偶極**公式來寫極化介質的靜電勢？講者分「場點在介質外（直接宏觀遠場過關）」與「場點在介質內（挖出介觀小球 $\Omega_\ell$ 分拆）」兩步論證，祭出古典電磁學「**假微觀＝空間平均**」法寶，預告下節將證明的關鍵恆等式 $\left\langle\vec{E}_b\right\rangle_{\Omega_\ell} = -\frac{\vec{p}}{4\pi\epsilon_0\ell^3}$——結果只取決於球內總偶極矩 $\vec{p}$ 而與微觀細節無關，從而讓理想電偶極公式在介質內部也迂迴過關！

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習第 52 集數學比對與束縛電荷之量綱檢驗](#1-複習第-52-集數學比對與束縛電荷之量綱檢驗)
- [2. 束縛電荷的物理來源（Griffiths §4.2.2）](#2-束縛電荷的物理來源griffiths-422)
  - [2.1 束縛面電荷密度 $\sigma_b = \vec{P}\cdot\vec{n}$（斜切圓柱論證）](#21-束縛面電荷密度-sigma_b--vecpcdotvecn斜切圓柱論證)
  - [2.2 束縛體電荷密度 $\rho_b = -\nabla\cdot\vec{P}$（電荷守恆＋散度定理）](#22-束縛體電荷密度-rho_b---nablacdotvecp電荷守恆散度定理)
- [3. 深層難題：為何能將真實微觀電偶極當作理想電偶極？（Griffiths §4.2.3）](#3-深層難題為何能將真實微觀電偶極當作理想電偶極griffiths-423)
  - [3.1 場點在介質之外（$\vec{r} \notin \Omega$）：宏觀尺度直接過關](#31-場點在介質之外vecr-notin-omega宏觀尺度直接過關)
  - [3.2 場點在介質之內（$\vec{r} \in \Omega$）：介觀小球 $\Omega_\ell$ 與假微觀空間平均](#32-場點在介質之內vecr-in-omega介觀小球-omega_ell-與假微觀空間平均)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 複習極化電勢積分式、數學比對與 $\sigma_b, \rho_b$ 量綱驗證 | [▶ 00:00](https://youtu.be/auICOhA6nqk?t=0) | §4.2.1 Eqs. 4.9–4.13（pp. 173–174） |
| 束縛面電荷 $\sigma_b = \vec{P}\cdot\vec{n}$ 的物理來源（斜切均勻極化長條圓柱） | [▶ 09:27](https://youtu.be/auICOhA6nqk?t=567) | §4.2.2 Figs. 4.11–4.13（pp. 176–177） |
| 束縛體電荷 $\rho_b = -\nabla\cdot\vec{P}$ 的物理來源（電荷守恆＋散度定理＋課堂 Q&A） | [▶ 17:39](https://youtu.be/auICOhA6nqk?t=1059) | §4.2.2 Fig. 4.14（pp. 177–178） |
| 真實偶極 vs. 理想偶極難題：場點在介質外過關、介質內切出 $\Omega_\ell$ 與空間平均法寶 | [▶ 28:43](https://youtu.be/auICOhA6nqk?t=1723) | §4.2.3 Eqs. 4.17–4.19, Fig. 4.16（pp. 179–181） |

---

## 1. 複習第 52 集數學比對與束縛電荷之量綱檢驗

[▶ 00:00](https://youtu.be/auICOhA6nqk?t=0)

第 52 集由「把極化介質視為無窮多理想電偶極」出發，經由偏微分乘積公式與散度定理，將區域 $\Omega$（表面 $\partial\Omega$）內極化介質產生的靜電勢改寫為：
$$
V_b\left(\vec{r}\right) = \frac{1}{4\pi\epsilon_0}\iiint_\Omega \frac{\vec{P}\left(\vec{r}'\right)\cdot\vec{e}_{\mathscr{r}}}{\left|\vec{r}-\vec{r}'\right|^2} d^3r' = \frac{1}{4\pi\epsilon_0}\oiint_{\partial\Omega} \frac{\vec{P}\left(\vec{r}'\right)\cdot\vec{n}'}{\left|\vec{r}-\vec{r}'\right|} dA' + \frac{1}{4\pi\epsilon_0}\iiint_\Omega \frac{-\nabla'\cdot\vec{P}\left(\vec{r}'\right)}{\left|\vec{r}-\vec{r}'\right|} d^3r'
$$
（註：講者於 `01:48` 自我糾正分母不應有平方，並提醒隨時可用量綱檢查。）

憑純粹的數學形式對比（對照普通面電荷、體電荷的靜電勢公式），讀出**束縛面電荷密度**與**束縛體電荷密度**：
$$
\sigma_b = \vec{P}\cdot\vec{n}, \qquad \rho_b = -\nabla\cdot\vec{P}
$$
- **量綱檢驗**（[▶ 05:32](https://youtu.be/auICOhA6nqk?t=332)）：
  - $\left[\vec{P}\right] = \dfrac{\left[\text{電偶極矩}\right]}{L^3} = \dfrac{Q\cdot L}{L^3} = \dfrac{Q}{L^2}$，單位法向量 $\vec{n}$ 無量綱 $\implies \left[\sigma_b\right] = \dfrac{Q}{L^2}$（面電荷密度 ✓）。
  - 散度算符 $\nabla\cdot$ 再帶入 $L^{-1} \implies \left[\rho_b\right] = \dfrac{Q}{L^3}$（體電荷密度 ✓）。

---

## 2. 束縛電荷的物理來源（Griffiths §4.2.2）

### 2.1 束縛面電荷密度 $\sigma_b = \vec{P}\cdot\vec{n}$（斜切圓柱論證）

[▶ 09:27](https://youtu.be/auICOhA6nqk?t=567)

- **模型**：取一長度為 $d$ 的長條圓柱形介質，均勻極化強度向量 $\vec{P} = P\vec{e}_d$ 沿圓柱軸線方向；刻意讓兩端切面與軸線**不垂直**，端面面積為 $A$，端面外法線單位向量 $\vec{n}$ 與軸線（$\vec{P}$）夾角為 $\theta$（$\theta = 0$ 為正切特例）。
- **兩種獨立觀點計算這段圓柱的總電偶極矩 $\vec{p}$**：
  1. **觀點一（由定義 $\vec{p} = \vec{P}\times\text{體積}$）**：
     垂直於軸線的真正橫截面面積為 $A_\perp = A\cos\theta$，故圓柱體積為 $V_{\text{柱}} = A_\perp d = A d\cos\theta$，總電偶極矩為：
     $$
     \vec{p} = \vec{P}\left(A d\cos\theta\right) = \left(P A d\cos\theta\right)\vec{e}_d
     $$
  2. **觀點二（由兩端點累積的束縛電荷）**：
     內部首尾相接的正負電荷相互抵消，等效只在右端面推積 $+Q = \sigma_b A$、左端面留出 $-Q = -\sigma_b A$，相隔距離 $d$，故總電偶極矩為：
     $$
     \vec{p} = Q d\,\vec{e}_d = \left(\sigma_b A d\right)\vec{e}_d
     $$
- **兩式相等**，消去 $A d$ 即證實表面束縛電荷在物理上真有其事：
  $$
  \sigma_b = P\cos\theta = \vec{P}\cdot\vec{n}
  $$

### 2.2 束縛體電荷密度 $\rho_b = -\nabla\cdot\vec{P}$（電荷守恆＋散度定理）

[▶ 17:39](https://youtu.be/auICOhA6nqk?t=1059)

- 觀察公式 $\rho_b = -\nabla\cdot\vec{P}$：若 $\vec{P}$ 均勻，則內部不會出現淨束縛體電荷；欲產生 $\rho_b \neq 0$，**極化強度向量 $\vec{P}\left(\vec{r}\right)$ 必須是非均勻的**。
- **電荷守恆推導**：
  設一原為電中性、未極化的球形介質區域 $\Omega$，在外加場極化後呈現非均勻發散型 $\vec{P}\left(\vec{r}\right)$（正電荷被推向表面 $\partial\Omega$，內部必殘留等量異號負電荷）。由於**束縛電荷同樣嚴格遵守電荷守恆**，極化後整個介質仍須維持電中性：
  $$
  \iiint_\Omega \rho_b\,d^3r + \oiint_{\partial\Omega} \sigma_b\,dA = 0
  $$
  代入已證物理公式 $\sigma_b = \vec{P}\cdot\vec{n}$，再以散度定理將面積分化回體積分：
  $$
  \iiint_\Omega \rho_b\,d^3r + \oiint_{\partial\Omega} \vec{P}\cdot d\vec{A} = \iiint_\Omega \left(\rho_b + \nabla\cdot\vec{P}\right) d^3r = 0
  $$
- **由 $\Omega$ 的任意性推出點關係**：
  上述論證對空間中**任意位置、任意大小**（半徑可縮至 $0^+$ 只含單一點）的區域 $\Omega$ 皆成立，故被積函數必處處為零：
  $$
  \rho_b = -\nabla\cdot\vec{P}
  $$
- `【Q&A】`（[▶ 25:08](https://youtu.be/auICOhA6nqk?t=1508)）：學生針對體電荷與面電荷相加為零發問。講者再次釐清：極化前後沒有任何電荷進出整塊介質，只是正負電荷分離，因此內部淨體電荷與表面淨面電荷代數和必恆為 $0$；同時重申區域 $\Omega$ 為開集（不包含表面 $\partial\Omega$）。

---

## 3. 深層難題：為何能將真實微觀電偶極當作理想電偶極？（Griffiths §4.2.3）

[▶ 28:43](https://youtu.be/auICOhA6nqk?t=1723)

回到起始公式 $V_b\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\iiint_\Omega \dfrac{\vec{P}\left(\vec{r}'\right)\cdot\vec{e}_{\mathscr{r}}}{\mathscr{r}^2} d^3r'$：介質中每顆極化分子都是**真實電偶極**（長度屬微觀尺度 $\sim 1\text{–}100\text{ \AA}$），憑什麼套用**理想電偶極**的靜電勢公式？必須依場點 $\vec{r}$ 的位置分兩種情況論證！

### 3.1 場點在介質之外（$\vec{r} \notin \Omega$）：宏觀尺度直接過關

[▶ 32:00](https://youtu.be/auICOhA6nqk?t=1920)

- 當場點 $\vec{r}$ 選在介質外部（實驗量測處，排除離表面僅 $1\text{ \AA}$ 的抬槓情況），場點到介質內任意源點 $\vec{r}'$ 的距離 $\left|\vec{r} - \vec{r}'\right|$ 全是**宏觀尺度**，遠大於分子偶極的微觀長度。
- 因此將真實微觀偶極近似為理想電偶極完全合理（講者提醒：古典電磁學未經量子化，本來就是「假微觀」的近似理論，承認此處是近似絲毫不衝突）。

### 3.2 場點在介質之內（$\vec{r} \in \Omega$）：介觀小球 $\Omega_\ell$ 與假微觀空間平均

[▶ 38:34](https://youtu.be/auICOhA6nqk?t=2314)

- **真正的難關**：當場點 $\vec{r}$ 位於介質**內部**時，緊鄰 $\vec{r}$ 周圍的真實分子偶極與場點距離同為微觀尺度，絕不能再說「很遠」！
- **步驟一：切出介觀小球 $\Omega_\ell$ 將積分一分為二**（[▶ 39:34](https://youtu.be/auICOhA6nqk?t=2374)）：
  以場點 $\vec{r}$ 為球心，取一**介觀尺度（mesoscopic，宏觀小、微觀不可忽略，如 $100\text{–}1000\text{ \AA}$）**半徑 $\ell$ 的小球 $\Omega_\ell$，將積分區域拆成兩部：
  $$
  \Omega = \left(\Omega - \Omega_\ell\right) \cup \Omega_\ell
  $$
  - **外區 $\Omega - \Omega_\ell$**：所有偶極距場點皆已夠遠（遠大於分子尺度），理想電偶極公式**照樣過關**！
  - **內球 $\Omega_\ell$**：距離太近，理想電偶極公式暫時打上大問號。
- **步驟二：祭出唯一法寶——古典電磁學的「假微觀＝空間平均」**（[▶ 44:43](https://youtu.be/auICOhA6nqk?t=2683)）：
  - 古典電磁學在介質內任一點 $\vec{r}$ 宣稱求出的電場，實質上並非劇烈起伏的真微觀電場，而是真微觀電場在以 $\vec{r}$ 為中心的小球 $\Omega_\ell$ 內的**空間平均** $\left\langle \vec{E}_b \right\rangle_{\Omega_\ell}$！
  - 於是我們對問號區 $\Omega_\ell$ 不套理想偶極公式，改直接計算 $\Omega_\ell$ 內所有真實電荷在球內產生的靜電場之**空間平均**（下節第 54 集詳推，對應 Griffiths Eq. 3.105 / §4.2.3 p. 180），結果竟得到：
    $$
    \left\langle \vec{E}_b \right\rangle_{\Omega_\ell} = -\frac{\vec{p}}{4\pi\epsilon_0 \ell^3}
    $$
    其中 $\vec{p}$ 僅為小球 $\Omega_\ell$ 內的**總電偶極矩**（若 $\vec{P}$ 在小球內近似均勻，$\vec{p} = \frac{4}{3}\pi\ell^3\vec{P}$，上式即 $-\dfrac{\vec{P}}{3\epsilon_0}$）！
  - **迂迴過關的核心邏輯**（[▶ 53:25](https://youtu.be/auICOhA6nqk?t=3205)）：
    這個空間平均結果**完全與 $\Omega_\ell$ 內部的微觀細節無關**——不管球內裝的是真實分子偶極還是理想電偶極，只要它們加總後的總電偶極矩 $\vec{p}$ 相同，在假微觀層面上產生的空間平均場就**一模一樣**！因此我們得以心安理得地把球內真實偶極也代換成理想偶極，讓起始公式 $V_b\left(\vec{r}\right)$ 在介質內外全空間皆嚴格有效！

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 束縛面電荷密度物理來源 | $\sigma_b = \vec{P}\cdot\vec{n}$ | 斜切均勻極化圓柱（$A_\perp = A\cos\theta$），兩觀點求 $\vec{p}$ 比對 |
| 束縛體電荷密度物理來源 | $\rho_b = -\nabla\cdot\vec{P}$ | 束縛電荷守恆 $\iiint_\Omega\rho_b\,d^3r + \oiint_{\partial\Omega}\sigma_b\,dA = 0$＋散度定理＋$\Omega$ 任意 |
| 場點在介質外（$\vec{r}\notin\Omega$） | 場點到所有分子為宏觀距離 $\gg$ 分子長度 | 真實偶極可直接近似為理想偶極 |
| 場點在介質內（$\vec{r}\in\Omega$） | 切出介觀球 $\Omega_\ell$；球內平均場 $\left\langle\vec{E}_b\right\rangle_{\Omega_\ell} = -\dfrac{\vec{p}}{4\pi\epsilon_0 \ell^3}$ | 結果與球內微觀細節無關，只看總 $\vec{p}$，故假微觀層面理想偶極公式照樣成立 |

---

## 5. 與後續集數的連結

- **證明球內空間平均場定理與極化例題一（第 54 集）**：下一集將正式推導本集先寫出的關鍵公式 $\left\langle\vec{E}_b\right\rangle_{\Omega_\ell} = -\dfrac{\vec{p}}{4\pi\epsilon_0 \ell^3}$（Griffiths §3.4.4 / Problem 3.47, p. 163），並進入例題一（Problem 4.10，$\vec{P} = k\vec{r}$）。
- **電位移向量場 $\vec{D}$（第 55 集）**：確立 $\rho = \rho_f + \rho_b = \rho_f - \nabla\cdot\vec{P}$ 的物理真實性與介質內部場的合法性後，將把 $-\nabla\cdot\vec{P}$ 移入高斯定律左側，自然引出宏觀輔助場 $\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}$！
