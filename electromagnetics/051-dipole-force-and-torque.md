---
course: 電磁學（二）（中興大學物理系）
episode: 51
lecture: 電磁學（二）1-2 電偶極在外加電場之受力和受力矩
date: 2021-02-26（YouTube 上傳日）
video: https://youtu.be/T3zPxMDBPMY
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.1.3–4.1.4（pp. 170–173，Eqs. 4.4–4.6，Problem 4.7）（PDF pp. 189–192）
---

# 第 51 集 · 電磁學（二）1-2：電偶極在非均勻外電場中的受力、勢能與受力矩，以及宏觀極化強度向量 $\vec{P}\left(\vec{r}\right)$ 的定義 [▶ 影片](https://youtu.be/T3zPxMDBPMY)

← 上一集：[050（絕緣介質的極化）](050-polarization-of-dielectrics.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[052（極化物質所產生的靜電勢）](052-potential-of-polarized-object.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 51 集
> **講者**：中興大學物理系教授（姓名見第 1 集待確認）
> **來源**：YouTube 錄影逐字稿（49:49，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.1.3–4.1.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 常見聽錯包括「電偶極」→ 電偶器／電池機／電瘤器／電偶旗／電偶棋／電話題／電偶集／第二集／電路級、「間距 $d$」→ 小低／小地／小雞／小定、「合寫」→ 和諧、「領先項」→ 領弦項、「受力矩」→ 受力距／受力劇／受例句／壽命、「$\tau_+, \tau_-$」→ 凌正／超負、「靜電場」→ 進電場／靜電廠、「外加電場 $\vec{E}_{\text{外}}$」→ 1Y／EY、「極化強度向量 $\vec{P}$」→ 大皮／大P、「$\Delta V$（體積）」→ delta volume／delta volum、「亞佛加厥常數」→ 亞佛家絕常數、「旋度」→ 旋渡、「梯度」→ T度／七度、「家家酒」→ 加加9。板書安靜空檔（`14:25–15:40`、`19:15–21:20`、`26:03`、`31:15–35:19`、`43:20–45:08`）的雜訊與字幕組字樣為 whisper 靜音幻覺，正文略過。

> 這一集接續第 50 集完成電偶極在外加靜電場中受力的完整分析，並正式跨入宏觀電介質理論的核心物理量：前半段以三元函數泰勒展開完成**非均勻外電場中電偶極的淨受力** $\vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E}$，結合靜電無旋（$\nabla\times\vec{E}=\vec{0}$）與向量乘積偏微分公式改寫為 $\vec{F} = -\nabla\left(-\vec{p}\cdot\vec{E}\right)$ 以讀出勢能 $U = -\vec{p}\cdot\vec{E}$；隨後改以 $\vec{r}_-$ 為展開中心，一併導出非均勻外場中的**淨受力矩** $\vec{\tau} = \vec{p}\times\vec{E} + \vec{r}\times\vec{F}$，並彙整均勻／非均勻場、真實／理想電偶極的完整對照表；後半段定義去除體積相依性的宏觀強度量——**極化強度向量（polarization vector）$\vec{P}\left(\vec{r}\right)$**（單位體積內的電偶極矩），並以單原子模型 $\vec{P} = 3\epsilon_0\vec{E}_{\text{外}}$ 示範 $\vec{P}$ 與 $\vec{E}_{\text{外}}$ 的關係如何反映介質電性。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 電偶極在非均勻外電場中的受力與勢能 $U = -\vec{p}\cdot\vec{E}$](#1-電偶極在非均勻外電場中的受力與勢能-u---vecpcdotvece)
  - [1.1 三元函數泰勒展開與 $\left(\vec{p}\cdot\nabla\right)\vec{E}$](#11-三元函數泰勒展開與-leftvecpcdotnablarightvece)
  - [1.2 改寫為負梯度形式與電偶極勢能（Griffiths Problem 4.7）](#12-改寫為負梯度形式與電偶極勢能griffiths-problem-47)
- [2. 電偶極在非均勻外電場中的受力矩與完整整理表](#2-電偶極在非均勻外電場中的受力矩與完整整理表)
- [3. 宏觀極化強度向量 $\vec{P}\left(\vec{r}\right)$ 的定義與單原子電性範例](#3-宏觀極化強度向量-vecpleftrright-的定義與單原子電性範例)
- [4. 一頁速查表](#4-一頁速查表)
- [5. 與後續集數的連結](#5-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 非均勻場中真實與理想電偶極受力 $\vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E}$ 與勢能 $U = -\vec{p}\cdot\vec{E}$ | [▶ 00:00](https://youtu.be/T3zPxMDBPMY?t=0) | §4.1.3 Eqs. 4.5–4.6, Prob. 4.7（pp. 171–172） |
| 以 $\vec{r}_-$ 為中心展開求非均勻場受力矩 $\vec{\tau} = \vec{p}\times\vec{E} + \vec{r}\times\vec{F}$ 與完整對照表 | [▶ 15:40](https://youtu.be/T3zPxMDBPMY?t=940) | §4.1.3 Eq. 4.4 及 p. 171 附註 |
| 宏觀極化強度向量 $\vec{P}\left(\vec{r}\right)$ 的定義（去除體積因素、空間相依原因） | [▶ 29:44](https://youtu.be/T3zPxMDBPMY?t=1784) | §4.1.4（p. 172） |
| 以 $\vec{P}$ 與 $\vec{E}_{\text{外}}$ 關係刻畫材質電性：單原子模型 $\vec{P} = 3\epsilon_0\vec{E}_{\text{外}}$ | [▶ 45:08](https://youtu.be/T3zPxMDBPMY?t=2708) | §4.1.2 Ex. 4.1（pp. 168–169） |

---

## 1. 電偶極在非均勻外電場中的受力與勢能 $U = -\vec{p}\cdot\vec{E}$

[▶ 00:00](https://youtu.be/T3zPxMDBPMY?t=0)

### 1.1 三元函數泰勒展開與 $\left(\vec{p}\cdot\nabla\right)\vec{E}$

承接第 50 集，將一個真實的小電偶極（$+q$ 位於 $\vec{r}_+ = \vec{r}_{\text{中}} + \frac{1}{2}\vec{d}$，$-q$ 位於 $\vec{r}_- = \vec{r}_{\text{中}} - \frac{1}{2}\vec{d}$）放入非均勻外加靜電場 $\vec{E}\left(\vec{r}\right)$ 中。

- **對電場三個直角分量做三元函數泰勒展開**（以 $\left|\vec{d}\right|$ 為小參數）：
  以 $x$ 分量為例（$y, z$ 分量同理）：
  $$
  E_x\left(\vec{r}_{\text{中}} \pm \frac{1}{2}\vec{d}\right) = E_x\left(\vec{r}_{\text{中}}\right) \pm \frac{1}{2}\left(d_x\frac{\partial}{\partial x} + d_y\frac{\partial}{\partial y} + d_z\frac{\partial}{\partial z}\right)E_x\left(\vec{r}_{\text{中}}\right) + \mathcal{O}\left(d^2\right)
  $$
  將括號算符簡寫為 $\vec{d}\cdot\nabla$（提醒：見電磁學（一）第 11 集，$\left(\vec{d}\cdot\nabla\right)\vec{E}$ 此種簡記**僅定義於直角座標系**！），合寫為向量式：
  $$
  \vec{E}\left(\vec{r}_{\text{中}} \pm \frac{1}{2}\vec{d}\right) = \vec{E}\left(\vec{r}_{\text{中}}\right) \pm \frac{1}{2}\left(\vec{d}\cdot\nabla\right)\vec{E}\left(\vec{r}_{\text{中}}\right) + \mathcal{O}\left(d^2\right)
  $$
- **兩式相減得淨受力**（[▶ 04:14](https://youtu.be/T3zPxMDBPMY?t=254)）：
  $$
  \vec{F} = q\vec{E}\left(\vec{r}_+\right) - q\vec{E}\left(\vec{r}_-\right) = q\left(\vec{d}\cdot\nabla\right)\vec{E}\left(\vec{r}_{\text{中}}\right) + \mathcal{O}\left(d^3\right)
  $$
  零階項相消、一階項相加成倍（$\frac{1}{2} - \left(-\frac{1}{2}\right) = 1$）、二階偶次項亦相消，次領先高階項為三階項。將常數 $q$ 乘入得 $\vec{p} = q\vec{d}$：
  - **真實小電偶極**（中心於 $\vec{r}$）：忽略高階項後得**近似式**
    $$
    \vec{F} \approx \left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}\right)
    $$
  - **理想電偶極**（有方向性的點粒子，$d \to 0^+,\ q\to\infty,\ qd = p$，位於點 $\vec{r}$）：上式成為**確切（嚴格）公式**（[▶ 07:20](https://youtu.be/T3zPxMDBPMY?t=440)）：
    $$
    \vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}\right)
    $$
  - **思考題**：① 為何對理想電偶極是確切式？② 均勻靜電場中能否也用此式？（註：均勻場下導數為 $0$，自動給出 $\vec{F} = \vec{0}$！）

### 1.2 改寫為負梯度形式與電偶極勢能（Griffiths Problem 4.7）

[▶ 08:52](https://youtu.be/T3zPxMDBPMY?t=532)

套用電磁學（一）第 11–12 集證過的向量乘積偏微分公式（4）：
$$
\nabla\left(\vec{p}\cdot\vec{E}\right) = \left(\vec{p}\cdot\nabla\right)\vec{E} + \left(\vec{E}\cdot\nabla\right)\vec{p} + \vec{p}\times\left(\nabla\times\vec{E}\right) + \vec{E}\times\left(\nabla\times\vec{p}\right)
$$
1. 靜電場無旋：$\nabla\times\vec{E} = \vec{0} \implies$ 第三項為 $\vec{0}$。
2. $\vec{p}$ 是**單一常向量**（不是空間座標 $\left(x, y, z\right)$ 的向量場！），任何空間偏導作用其上皆為 $\vec{0} \implies$ 第二、四項皆為 $\vec{0}$。

因此恆有：
$$
\vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E} = \nabla\left(\vec{p}\cdot\vec{E}\right) = -\nabla\left(-\vec{p}\cdot\vec{E}\right) = -\nabla U
$$
對照保守力與勢能關係 $\vec{F} = -\nabla U$，立即讀出電偶極在外加電場中的勢能（Griffiths Eq. 4.6 / Problem 4.7）：
$$
U = -\vec{p}\cdot\vec{E}
$$
（真實小電偶極為近似式；理想電偶極為確切式。）
- `【課本補充】` Griffiths p. 171 腳註 2 提醒：未來推廣至連續極化介質時，$\vec{P}\left(\vec{r}\right)$ 會隨空間位置變化而不再是常向量，屆時仍須用原形 $\left(\vec{p}\cdot\nabla\right)\vec{E}$ 而不可隨意代換成 $\nabla\left(\vec{p}\cdot\vec{E}\right)$。

---

## 2. 電偶極在非均勻外電場中的受力矩與完整整理表

[▶ 15:40](https://youtu.be/T3zPxMDBPMY?t=940)

計算電偶極相對於任意選定原點的總受力矩（確切起始式）：
$$
\vec{\tau} = \vec{r}_+\times\left[q\vec{E}\left(\vec{r}_+\right)\right] + \vec{r}_-\times\left[-q\vec{E}\left(\vec{r}_-\right)\right]
$$
- **換展開中心至 $\vec{r}_-$**（[▶ 16:41](https://youtu.be/T3zPxMDBPMY?t=1001)）：
  寫 $\vec{r}_+ = \vec{r}_- + \vec{d}$（在理想電偶極極限 $d \to 0^+$ 下，$\vec{r}_+, \vec{r}_{\text{中}}, \vec{r}_-$ 三點合一無區別），以 $\vec{r}_-$ 為中心做泰勒展開：
  $$
  \vec{E}\left(\vec{r}_- + \vec{d}\right) = \vec{E}\left(\vec{r}_-\right) + \left(\vec{d}\cdot\nabla\right)\vec{E}\left(\vec{r}_-\right) + \mathcal{O}\left(d^2\right)
  $$
  代回力矩式展開：
  $$
  \vec{\tau} = \left(\vec{r}_- + \vec{d}\right)\times q\left[\vec{E}\left(\vec{r}_-\right) + \left(\vec{d}\cdot\nabla\right)\vec{E}\left(\vec{r}_-\right) + \cdots\right] - \vec{r}_-\times q\vec{E}\left(\vec{r}_-\right)
  $$
  - 零階項 $\vec{r}_-\times q\vec{E}\left(\vec{r}_-\right)$ 精確相消！
  - 一階項存活（代入 $\vec{p} = q\vec{d}$）：
    $$
    \vec{\tau} = \vec{r}_-\times\left[\left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}_-\right)\right] + \vec{p}\times\vec{E}\left(\vec{r}_-\right) + \underbrace{\vec{d}\times\left[\left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}_-\right)\right]}_{\mathcal{O}\left(d^2\right)\text{ 高階項，忽略}} + \cdots
    $$
  - 注意 $\left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}_-\right)$ 與 $\left(\vec{p}\cdot\nabla\right)\vec{E}\left(\vec{r}_{\text{中}}\right)$ 僅差高階小量，故可直接辨識為淨受力 $\vec{F}$：
    - **真實小電偶極**：$\vec{\tau} \approx \vec{p}\times\vec{E}\left(\vec{r}\right) + \vec{r}\times\vec{F}$
    - **理想電偶極**（位於 $\vec{r}$）：**確切式** $\vec{\tau} = \vec{p}\times\vec{E}\left(\vec{r}\right) + \vec{r}\times\vec{F}$

### 電偶極受力與受力矩完整整理表（[▶ 26:33](https://youtu.be/T3zPxMDBPMY?t=1593)）

| 外加靜電場 | 物理量 | 真實小電偶極 | 理想電偶極（位於 $\vec{r}$） |
|---|---|---|---|
| **均勻場**（第 50 集） | 淨受力 $\vec{F}$ | $\vec{0}$（確切） | $\vec{0}$（確切） |
| **均勻場**（第 50 集） | 受力矩 $\vec{\tau}$ | $\vec{p}\times\vec{E}$（確切） | $\vec{p}\times\vec{E}$（確切） |
| **非均勻場**（本集） | 淨受力 $\vec{F}$ | $\approx \left(\vec{p}\cdot\nabla\right)\vec{E} = -\nabla\left(-\vec{p}\cdot\vec{E}\right)$ | $= \left(\vec{p}\cdot\nabla\right)\vec{E} = -\nabla\left(-\vec{p}\cdot\vec{E}\right)$（確切） |
| **非均勻場**（本集） | 受力矩 $\vec{\tau}$ | $\approx \vec{p}\times\vec{E} + \vec{r}\times\vec{F}$ | $= \vec{p}\times\vec{E} + \vec{r}\times\vec{F}$（確切） |

---

## 3. 宏觀極化強度向量 $\vec{P}\left(\vec{r}\right)$ 的定義與單原子電性範例

[▶ 29:44](https://youtu.be/T3zPxMDBPMY?t=1784)、[▶ 35:19](https://youtu.be/T3zPxMDBPMY?t=2119)

一塊絕緣介質放入外加靜電場 $\vec{E}_{\text{外}}$ 後，不論其微觀分子是有極性還是無極性、極化機制是伸長還是轉動、熱擾動多劇烈，也不問中間複雜的時變暫態過程，只看它重新達到**靜電平衡**之後：在宏觀層面上，這塊介質整體呈現出非零電偶極矩，從而自身也會在空間各處產生靜電勢與靜電場（下一集求解）。

- **為何要定義「強度量」$\vec{P}\left(\vec{r}\right)$ 而非總電偶極矩？**（[▶ 36:55](https://youtu.be/T3zPxMDBPMY?t=2215)）：
  總電偶極矩會受介質塊體積大小影響（大塊大、小塊小），無法忠實刻畫材料本身的電性；將體積除掉後得到的**極化強度向量（polarization vector）**——即**單位體積內的宏觀電偶極矩**——才能剔除體積因素、忠實反映介質電性！
  - 量綱：$\left[\vec{P}\right] = \dfrac{\left[\text{電偶極矩}\right]}{L^3} = \dfrac{\text{C}\cdot\text{m}}{\text{m}^3} = \dfrac{\text{C}}{\text{m}^2}$（與面電荷密度 $\sigma$ 同量綱）。
- **為何 $\vec{P}$ 是空間位置 $\vec{r}$ 的函數（但不隨時間 $t$ 變）？**（[▶ 39:00](https://youtu.be/T3zPxMDBPMY?t=2340)）：
  靜電平衡下與時間無關；但隨 $\vec{r}$ 變化有兩個可能原因：（1）外加靜電場 $\vec{E}_{\text{外}}\left(\vec{r}\right)$ 本身非均勻；（2）即使 $\vec{E}_{\text{外}}$ 均勻，介質材質本身可能具有空間非均勻性。
- **數學定義式**（[▶ 41:02](https://youtu.be/T3zPxMDBPMY?t=2462)）：
  以點 $\vec{r}$ 為中心取一體積為 $\Delta V$ 的小矩形體，將其內所有分子偶極矩做向量和再除以 $\Delta V$，取體積趨近 $\left(0^+\right)^3$ 的極限：
  $$
  \vec{P}\left(\vec{r}\right) \equiv \lim_{\Delta V \to \left(0^+\right)^3} \frac{\sum_{i \in \Delta V} \vec{p}_i}{\Delta V}
  $$
- **以 $\vec{P}$ 與 $\vec{E}_{\text{外}}$ 關係刻畫電性：單原子模型範例**（[▶ 45:08](https://youtu.be/T3zPxMDBPMY?t=2708)）：
  把甲、乙兩種不同材料置於相同 $\vec{E}_{\text{外}}$ 下，極化出的 $\vec{P}$ 不同即反映其電性差異。
  - 回顧第 50 集（Griffiths Example 4.1）的單原子模型：半徑 $a$ 的均勻球形電子雲，$\vec{p} = \alpha\vec{E}_{\text{外}}$，極化率 $\alpha = 4\pi\epsilon_0 a^3$。
  - 除以原子體積 $v = \dfrac{4}{3}\pi a^3$，得單原子的極化強度向量：
    $$
    \vec{P} = \frac{\vec{p}}{v} = \frac{4\pi\epsilon_0 a^3}{\frac{4}{3}\pi a^3}\vec{E}_{\text{外}} = 3\epsilon_0\vec{E}_{\text{外}}
    $$
    這裡只是簡單的比例常數；但真實宏觀介質包含亞佛加厥常數（$\sim 10^{23}$）量級的大量分子彼此交互作用，$\vec{P}$ 與總場 $\vec{E}$ 的關係將遠比單原子模型豐富複雜！

---

## 4. 一頁速查表

| 項目 | 公式 / 結論 | 備註 |
|---|---|---|
| 非均勻場中電偶極受力 | $\vec{F} = \left(\vec{p}\cdot\nabla\right)\vec{E} = \nabla\left(\vec{p}\cdot\vec{E}\right)$ | 直角座標適用；真實為近似、理想為確切 |
| 電偶極勢能（Prob. 4.7） | $U = -\vec{p}\cdot\vec{E}$ | 由 $\vec{F} = -\nabla U$ 直接讀出 |
| 非均勻場中電偶極受力矩 | $\vec{\tau} = \vec{p}\times\vec{E} + \vec{r}\times\vec{F}$ | 相對任意原點；繞偶極自身中心時 $\vec{r}=\vec{0} \implies \vec{p}\times\vec{E}$ |
| 宏觀極化強度向量 | $\vec{P}\left(\vec{r}\right) \equiv \lim_{\Delta V \to \left(0^+\right)^3}\dfrac{\sum_{i\in\Delta V}\vec{p}_i}{\Delta V}$ | 單位體積電偶極矩（強度量，去體積效應） |
| 單原子模型極化關係 | $\vec{P} = 3\epsilon_0\vec{E}_{\text{外}}$ | 由 $\alpha = 4\pi\epsilon_0 a^3$ 除以 $v = \frac{4}{3}\pi a^3$ |

---

## 5. 與後續集數的連結

- **極化物質產生的靜電勢與束縛電荷（第 52–53 集）**：下一集（第 52 集）將把已知 $\vec{P}\left(\vec{r}'\right)$ 的極化介質無限細微分割成無窮多個理想微電偶極 $d\vec{p} = \vec{P}\left(\vec{r}'\right) d^3r'$，套用理想電偶極電勢積分並藉散度定理導出等價的**束縛體電荷 $\rho_b = -\nabla\cdot\vec{P}$** 與**束縛面電荷 $\sigma_b = \vec{P}\cdot\vec{n}$**！
