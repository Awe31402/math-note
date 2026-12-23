---
course: 理論力學（一）（中興大學物理系，林立）
episode: 15
lecture: 5-2（點粒子系統，續）
date: —
video: https://youtu.be/cYw6JG5zg1U
notes: 課本 `Thornton & Marion` Ch. 9 §9.4 Eqs. (9.19)–(9.33) (pp. 336–338)；內動能與剛體內動能時變率、質心系（含非慣性系）$\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$ 之嚴格證明為課堂補充
---

# 第 15 集 · 5-2：點粒子系統的內動能、剛體特例與質心系角動量方程 [▶ 影片](https://youtu.be/cYw6JG5zg1U)

← 上一集：[14 點粒子系統的動量與動能](14-systems-of-particles-momentum-and-kinetic-energy.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[16](16-supplements-and-three-problems.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 15 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（50:05，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§9.4, pp. 336–338
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「質心／質心系」聽成「直心／直行系／執行系／執行器」、「慣性系」聽成「冠性系／冠信系／斷性系統／貫心系／萬行系／亂信息」、「剛體」聽成「鋼體」、「聯心力」聽成「連心力」、「勢能」聽成「適能／飾能」、「時變率」聽成「識變率／實變率」、「力矩／外力矩」聽成「例句／外例句／總外定居」、「$\vec{\tau}$」聽成「桃／套／超／鈔／toy／TiYG」、「三重積」聽成「三重機」、「角動量」聽成「攪動量／角度量／角重量」、「點粒子」聽成「簡粒子／點微值／點地子」、「慣原（慣性系原點）」聽成「冠原」、「$d\mathrm{KE}_{\text{內}}/dt$」聽成「底K1內底7」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `13:20–18:23`、`26:10–29:15` 與 `36:30–39:48` 為擦黑板與寫板書空檔，字幕出現雜訊幻覺，略過。

> 這一集完整收官點粒子系統理論，最終回答「一般宏觀物體相對於慣性系的完整運動方程是什麼」。前半段承接總動能推導**內動能 $\mathrm{KE}_{\text{內}}$ 的時變率**，並在**剛體**特例下（結合「內力皆為聯心力」假設）證明 $\frac{d\mathrm{KE}_{\text{內}}}{dt} = \vec{\omega}\cdot\vec{\tau}_{\text{外}}'$（無相對於質心的外力矩時，剛體內動能守恆）；後半段分析第三個核心物理量——**角動量**，證明 $\vec{L}_{\text{tot}} = \vec{L}_{\text{CM}} + \vec{L}_{\text{內}}$、在慣性系下 $\frac{d\vec{L}_{\text{tot}}}{dt} = \vec{\tau}_{\text{外}}$，並嚴格證明最令人驚訝的結論：**即使質心系本身有加速度（是非慣性系），因為 $\sum_\alpha m_\alpha \vec{r}_\alpha{}' = \vec{0}$，內角動量方程 $\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$ 在質心系中依然永遠成立！**

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 內動能的動力學與剛體特例](#1-內動能的動力學與剛體特例)
  - [1.1 熱力學「內能」小插曲](#11-熱力學內能小插曲)
  - [1.2 一般點粒子系統的內動能時變率](#12-一般點粒子系統的內動能時變率)
  - [1.3 特例：剛體的定義、聯心力內力假設與內動能守恆](#13-特例剛體的定義聯心力內力假設與內動能守恆)
- [2. 總角動量的內容分解](#2-總角動量的內容分解)
- [3. 角動量的動力學（慣性系）](#3-角動量的動力學慣性系)
  - [3.1 複習：單一點粒子的角動量方程](#31-複習單一點粒子的角動量方程)
  - [3.2 點粒子系統總角動量與聯心力內力假設](#32-點粒子系統總角動量與聯心力內力假設)
- [4. 質心系的奇蹟：非慣性質心系下的內角動量方程](#4-質心系的奇蹟非慣性質心系下的內角動量方程)
- [5. 終極答案：一般物體的完整運動方程](#5-終極答案一般物體的完整運動方程)
- [6. 一頁速查表](#6-一頁速查表)
- [7. 與後續集數的連結](#7-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 熱力學內能對應與一般系統內動能時變率 $\frac{d\mathrm{KE}_{\text{內}}}{dt}$ | [▶ 00:30](https://youtu.be/cYw6JG5zg1U?t=30) | 課堂補充 |
| 剛體定義、聯心力假設與 $\frac{d\mathrm{KE}_{\text{內}}}{dt} = \vec{\omega}\cdot\vec{\tau}_{\text{外}}'$ | [▶ 05:43](https://youtu.be/cYw6JG5zg1U?t=343) | 課堂補充（預告理論力學二 16-1） |
| 總角動量分解：$\vec{L}_{\text{tot}} = \vec{L}_{\text{CM}} + \vec{L}_{\text{內}}$ | [▶ 18:24](https://youtu.be/cYw6JG5zg1U?t=1104) | §9.4 Eqs. (9.19)–(9.23) (pp. 336–337) |
| 單粒子與點粒子系統在慣性系下的 $\frac{d\vec{L}_{\text{tot}}}{dt} = \vec{\tau}_{\text{外}}$ | [▶ 23:06](https://youtu.be/cYw6JG5zg1U?t=1386) | §9.4 Eqs. (9.24)–(9.33) (pp. 337–338) |
| 嚴格證明：非慣性質心系中 $\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$ 永遠成立 | [▶ 33:26](https://youtu.be/cYw6JG5zg1U?t=2006) | 課堂核心補充 |
| 總結：一般物體相對於慣性系的兩條運動方程 | [▶ 47:01](https://youtu.be/cYw6JG5zg1U?t=2821) | 整合 §§9.3–9.4 |

---

## 1. 內動能的動力學與剛體特例

### 1.1 熱力學「內能」小插曲

[▶ 00:30](https://youtu.be/cYw6JG5zg1U?t=30)

【口頭】承接上一集點粒子系統的總能量 $E_{\text{系}} = \mathrm{KE}_{\text{CM}} + \mathrm{KE}_{\text{內}} + U$（其中 $U = \sum_{\alpha < \beta} U_{\alpha\beta}$）：大一普物熱力學第一定律中極為重要的「**內能**」，從微觀點粒子系統的角度看，簡言之就是總能量扣掉整體質心平動動能後剩下的部分：

$$
\text{熱力學內能} = E_{\text{系}} - \mathrm{KE}_{\text{CM}} = \mathrm{KE}_{\text{內}} + U
$$

### 1.2 一般點粒子系統的內動能時變率

[▶ 02:03](https://youtu.be/cYw6JG5zg1U?t=123)

為了替日後剛體轉動鋪路，特別檢討**內動能 $\mathrm{KE}_{\text{內}}$ 對時間的導數**。由定義 $\mathrm{KE}_{\text{內}} = \mathrm{KE}_{\text{tot}} - \mathrm{KE}_{\text{CM}}$ 以及 $\mathrm{KE}_{\text{tot}} = E_{\text{系}} - U$：

$$
\begin{aligned}
\frac{d\mathrm{KE}_{\text{內}}}{dt}
&= \frac{d\mathrm{KE}_{\text{tot}}}{dt} - \frac{d}{dt}\left(\frac{1}{2}M\left|\dot{\vec{R}}_{\text{CM}}\right|^2\right) \\
&= \frac{dE_{\text{系}}}{dt} - \frac{dU}{dt} - M\dot{\vec{R}}_{\text{CM}} \cdot \ddot{\vec{R}}_{\text{CM}}
\end{aligned}
$$

代入上一集（第 14 集）推得的兩條結果——$\frac{dE_{\text{系}}}{dt} = P_{\text{外}} = \sum_\alpha \dot{\vec{r}}_\alpha \cdot \vec{F}_{\alpha,\text{外}}$ 與 $M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}} = \sum_\alpha \vec{F}_{\alpha,\text{外}}$：

$$
\frac{d\mathrm{KE}_{\text{內}}}{dt} = -\frac{dU}{dt} + \sum_\alpha \dot{\vec{r}}_\alpha \cdot \vec{F}_{\alpha,\text{外}} - \dot{\vec{R}}_{\text{CM}} \cdot \left(\sum_\alpha \vec{F}_{\alpha,\text{外}}\right)
$$

把 $\dot{\vec{r}}_\alpha = \dot{\vec{r}}_\alpha{}' + \dot{\vec{R}}_{\text{CM}}$ 代入中間項，其中的 $\dot{\vec{R}}_{\text{CM}} \cdot \vec{F}_{\alpha,\text{外}}$ 與最後一項正好完全抵消，得出一般點粒子系統的內動能動力學方程（[▶ 04:40](https://youtu.be/cYw6JG5zg1U?t=280)）：

$$
\boxed{\frac{d\mathrm{KE}_{\text{內}}}{dt} = -\frac{dU}{dt} + \sum_\alpha \dot{\vec{r}}_\alpha{}' \cdot \vec{F}_{\alpha,\text{外}}}
$$

### 1.3 特例：剛體的定義、聯心力內力假設與內動能守恆

[▶ 05:43](https://youtu.be/cYw6JG5zg1U?t=343)

考慮一類極為重要的特例：該點粒子系統構成一個**剛體（rigid body）**。

1. **剛體的數學定義**（白話：「不會形變的物體」）：任意兩個點粒子之間的**距離**恆定，不隨時間改變：
   $$
   \left|\vec{r}_\alpha - \vec{r}_\beta\right| = \text{恆定} \qquad \left(\forall\,\alpha \ne \beta\right)
   $$
2. **關鍵假設（黑板紅筆標記）**：進一步假設**剛體的所有內力皆為聯心力（central force）**（【口頭】聯心力必定是保守力，但保守力未必是聯心力；聯心力是保守力集合裡更嚴格的子集）。
   - 先前空間平移不變性已保證 $U_{\alpha\beta} = U_{\beta\alpha} = U_{\alpha\beta}\left(\vec{r}_\alpha - \vec{r}_\beta\right)$；
   - 加上聯心力假設後，勢能與方向無關、只依賴兩點間的距離標量：$U_{\alpha\beta} = U_{\alpha\beta}\left(\left|\vec{r}_\alpha - \vec{r}_\beta\right|\right)$；
   - 結合剛體兩點距離恆定 $\implies$ 系統總內勢能 $U = \text{恆定} \implies \dfrac{dU}{dt} = 0$！
3. **剛體內所有粒子共用同一瞬時角速度 $\vec{\omega}$**（[▶ 09:20](https://youtu.be/cYw6JG5zg1U?t=560)）：
   - 剛體不形變意味著每個點粒子到質心的距離 $\left|\vec{r}_\alpha{}'\right|$ 皆恆定；
   - 由第 06 集「質點的瞬時轉動」結論，每個點粒子相對於質心必滿足 $\dot{\vec{r}}_\alpha{}' = \vec{\omega}_\alpha \times \vec{r}_\alpha{}'$；
   - 進一步由剛體定義可證所有點粒子在該瞬間的轉動角速度相同（將足標 $\alpha$ 去掉，記為統一的 $\vec{\omega}$）：$\dot{\vec{r}}_\alpha{}' = \vec{\omega} \times \vec{r}_\alpha{}'$。
4. **推導剛體內動能時變率**（[▶ 10:52](https://youtu.be/cYw6JG5zg1U?t=652)）：將 $\frac{dU}{dt} = 0$ 與 $\dot{\vec{r}}_\alpha{}' = \vec{\omega} \times \vec{r}_\alpha{}'$ 代入 1.2 式，並運用三重積「點與叉互換」性質把與 $\alpha$ 無關的 $\vec{\omega}$ 提出求和外：
   $$
   \frac{d\mathrm{KE}_{\text{內}}}{dt}
   = \sum_\alpha \vec{\omega} \times \vec{r}_\alpha{}' \cdot \vec{F}_{\alpha,\text{外}}
   = \sum_\alpha \vec{\omega} \cdot \vec{r}_\alpha{}' \times \vec{F}_{\alpha,\text{外}}
   = \vec{\omega} \cdot \left(\sum_\alpha \vec{r}_\alpha{}' \times \vec{F}_{\alpha,\text{外}}\right)
   = \vec{\omega} \cdot \vec{\tau}_{\text{外}}'
   $$
   其中 $\vec{\tau}_{\text{外}}' \equiv \sum_\alpha \vec{r}_\alpha{}' \times \vec{F}_{\alpha,\text{外}}$ 為所有外力**相對於剛體質心**的總外力矩。

> **重大推論**（[▶ 11:54](https://youtu.be/cYw6JG5zg1U?t=714)）：不論剛體是否受外力，只要其**相對於質心的總外力矩 $\vec{\tau}_{\text{外}}' = \vec{0}$**，剛體的**內動能 $\mathrm{KE}_{\text{內}}$ 必然守恆**。（【口頭】老師指出，此處正好補齊了《理論力學（二）》16-1 影片中直接引用但當時未附的證明。）

---

## 2. 總角動量的內容分解

[▶ 18:24](https://youtu.be/cYw6JG5zg1U?t=1104)

談論角動量（angular momentum）時，**必須明確指定基準點**（此處先取某慣性系的原點）。點粒子系統的總角動量定義為各點粒子相對於該原點之角動量總和：

$$
\vec{L}_{\text{tot}} \equiv \sum_\alpha \vec{L}_\alpha = \sum_\alpha \vec{r}_\alpha \times \vec{p}_\alpha = \sum_\alpha m_\alpha \vec{r}_\alpha \times \dot{\vec{r}}_\alpha
$$

代入 $\vec{r}_\alpha = \vec{r}_\alpha{}' + \vec{R}_{\text{CM}}$ 與 $\dot{\vec{r}}_\alpha = \dot{\vec{r}}_\alpha{}' + \dot{\vec{R}}_{\text{CM}}$ 展開為四項：

$$
\begin{aligned}
\vec{L}_{\text{tot}}
&= \sum_\alpha m_\alpha \left(\vec{r}_\alpha{}' + \vec{R}_{\text{CM}}\right) \times \left(\dot{\vec{r}}_\alpha{}' + \dot{\vec{R}}_{\text{CM}}\right) \\
&= \left(\sum_\alpha m_\alpha\right) \vec{R}_{\text{CM}} \times \dot{\vec{R}}_{\text{CM}}
+ \sum_\alpha m_\alpha \vec{r}_\alpha{}' \times \dot{\vec{r}}_\alpha{}'
+ \vec{R}_{\text{CM}} \times \underbrace{\left(\sum_\alpha m_\alpha \dot{\vec{r}}_\alpha{}'\right)}_{\vec{0}}
+ \underbrace{\left(\sum_\alpha m_\alpha \vec{r}_\alpha{}'\right)}_{\vec{0}} \times \dot{\vec{R}}_{\text{CM}}
\end{aligned}
$$

兩項交叉項再次因質心系的重大特色 $\sum_\alpha m_\alpha \vec{r}_\alpha{}' = \vec{0}$（及其微分 $\sum_\alpha m_\alpha \dot{\vec{r}}_\alpha{}' = \vec{0}$）而精準消失，得到（`Thornton & Marion` §9.4 Eq. (9.23), p. 337）：

$$
\boxed{\vec{L}_{\text{tot}} = \underbrace{\vec{R}_{\text{CM}} \times M\dot{\vec{R}}_{\text{CM}}}_{\vec{L}_{\text{CM}}} + \underbrace{\sum_\alpha m_\alpha \vec{r}_\alpha{}' \times \dot{\vec{r}}_\alpha{}'}_{\vec{L}_{\text{內}}}}
$$

- **質心角動量 $\vec{L}_{\text{CM}}$**：把質心看成質量為 $M$ 的虛擬點粒子，其相對於慣性系原點的角動量（繼動量與動能之後，**第三次**展現「質心如同一質量 $M$ 的虛擬點粒子」的特徵）；
- **內角動量 $\vec{L}_{\text{內}}$**：所有點粒子**相對於質心**的角動量總和。

---

## 3. 角動量的動力學（慣性系）

### 3.1 複習：單一點粒子的角動量方程

[▶ 23:06](https://youtu.be/cYw6JG5zg1U?t=1386)

對單一點粒子 $\vec{L} = \vec{r} \times m\dot{\vec{r}}$ 取時間微分（利用 $\dot{\vec{r}} \times \dot{\vec{r}} = \vec{0}$）：

$$
\frac{d\vec{L}}{dt} = \underbrace{\dot{\vec{r}} \times m\dot{\vec{r}}}_{\vec{0}} + \vec{r} \times m\ddot{\vec{r}} \overset{\text{慣性系}}{=} \vec{r} \times \vec{F} = \vec{\tau}
$$

【口頭】檢視整個推導立刻看出：**$\frac{d\vec{L}}{dt} = \vec{\tau}$ 骨子裡不是什麼新定律，只是 $\vec{F} = m\vec{a}$ 的改頭換面**；正因推導中用到慣性系才成立的 $m\ddot{\vec{r}} = \vec{F}$，這個式子照理**只能在慣性系中使用**。

### 3.2 點粒子系統總角動量與聯心力內力假設

[▶ 29:20](https://youtu.be/cYw6JG5zg1U?t=1760)

將上述步驟推廣到 $N$ 粒子系統（在慣性系下對每個粒子代入 $m_\alpha \ddot{\vec{r}}_\alpha = \vec{F}_\alpha = \vec{F}_{\alpha,\text{外}} + \sum_{\beta \ne \alpha}\vec{F}_{\alpha\beta}$）：

$$
\frac{d\vec{L}_{\text{tot}}}{dt} = \sum_\alpha m_\alpha \vec{r}_\alpha \times \ddot{\vec{r}}_\alpha = \sum_\alpha \vec{r}_\alpha \times \vec{F}_{\alpha,\text{外}} + \sum_{\alpha \ne \beta} \vec{r}_\alpha \times \vec{F}_{\alpha\beta}
$$

- 第一項即所有外力相對於慣性系原點的總外力矩 $\vec{\tau}_{\text{外}} \equiv \sum_\alpha \vec{r}_\alpha \times \vec{F}_{\alpha,\text{外}}$。
- 第二項內力矩仿照上一集兩兩配對為 $\alpha < \beta$（配對練習留作課後習題，可先試 $N = 2, 3$），並代入已證得的牛頓第三定律 $\vec{F}_{\beta\alpha} = -\vec{F}_{\alpha\beta}$：

$$
\sum_{\alpha \ne \beta} \vec{r}_\alpha \times \vec{F}_{\alpha\beta}
= \sum_{\alpha < \beta} \left(\vec{r}_\alpha \times \vec{F}_{\alpha\beta} + \vec{r}_\beta \times \vec{F}_{\beta\alpha}\right)
= \sum_{\alpha < \beta} \left(\vec{r}_\alpha - \vec{r}_\beta\right) \times \vec{F}_{\alpha\beta}
$$

**關鍵一步**（[▶ 31:53](https://youtu.be/cYw6JG5zg1U?t=1913)）：單靠「大小相等、方向相反」還不足以讓此項為零；必須再次引入**所有內力皆為聯心力（沿兩粒子連線 $\vec{r}_\alpha - \vec{r}_\beta$ 方向）**的假設（課本 §9.4 p. 337 稱為牛頓第三定律的**強形式**），才能保證每一對的 $\left(\vec{r}_\alpha - \vec{r}_\beta\right) \times \vec{F}_{\alpha\beta} = \vec{0}$！由此得出（`Thornton & Marion` §9.4 Eqs. (9.29)–(9.31), p. 337）：

$$
\boxed{\frac{d\vec{L}_{\text{tot}}}{dt} = \vec{\tau}_{\text{外}} \qquad \text{（限慣性系）}}
$$

只要推導裡有一處用到 $m_\alpha \ddot{\vec{r}}_\alpha = \vec{F}_\alpha$，結論就受限於慣性系。然而接下來關於**質心系內角動量**的推導，將出現驚人的例外！

---

## 4. 質心系的奇蹟：非慣性質心系下的內角動量方程

[▶ 33:26](https://youtu.be/cYw6JG5zg1U?t=2006)

先問一個先前未反省的關鍵問題：**質心系是不是慣性系？**
- 答案：**不一定！** 質心系是否為慣性系，取決於質心相對於慣性系是否有加速度 $\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}} / M$。只要系統受淨外力（$\vec{F}_{\text{外}} \ne \vec{0}$），質心就有加速度，**質心系就不是慣性系**！

（[▶ 40:19](https://youtu.be/cYw6JG5zg1U?t=2419) 【口頭】老師順便修正上節畫圖小瑕疵：標記「點粒子系統」的黃圈應只圈住 $N$ 個點粒子本身，不要把慣性系原點誤圈進去。）

現在我們假設**質心系真的不是慣性系**（$\ddot{\vec{R}}_{\text{CM}} \ne \vec{0}$），嚴格計算內角動量 $\vec{L}_{\text{內}} = \sum_\alpha m_\alpha \vec{r}_\alpha{}' \times \dot{\vec{r}}_\alpha{}'$ 對時間的導數（[▶ 41:23](https://youtu.be/cYw6JG5zg1U?t=2483)）：

$$
\frac{d\vec{L}_{\text{內}}}{dt} = \sum_\alpha m_\alpha \vec{r}_\alpha{}' \times \ddot{\vec{r}}_\alpha{}'
$$

**千萬不可**在此把 $m_\alpha \ddot{\vec{r}}_\alpha{}'$ 直接寫成 $\vec{F}_\alpha$（因為質心系不是慣性系！）。正確做法是迂迴代換回慣性系加速度 $\ddot{\vec{r}}_\alpha{}' = \ddot{\vec{r}}_\alpha - \ddot{\vec{R}}_{\text{CM}}$：

$$
\begin{aligned}
\frac{d\vec{L}_{\text{內}}}{dt}
&= \sum_\alpha \vec{r}_\alpha{}' \times m_\alpha \left(\ddot{\vec{r}}_\alpha - \ddot{\vec{R}}_{\text{CM}}\right) \\
&= \sum_\alpha \vec{r}_\alpha{}' \times m_\alpha \ddot{\vec{r}}_\alpha - \sum_\alpha \vec{r}_\alpha{}' \times m_\alpha \ddot{\vec{R}}_{\text{CM}}
\end{aligned}
$$

第一項中的 $m_\alpha \ddot{\vec{r}}_\alpha$ 是相對於慣性系的，可合法代入 $\vec{F}_{\alpha,\text{外}} + \sum_{\beta \ne \alpha} \vec{F}_{\alpha\beta}$；展開後共得三項（[▶ 42:53](https://youtu.be/cYw6JG5zg1U?t=2573)）：

$$
\frac{d\vec{L}_{\text{內}}}{dt}
= \underbrace{\sum_\alpha \vec{r}_\alpha{}' \times \vec{F}_{\alpha,\text{外}}}_{\vec{\tau}_{\text{外}}'}
+ \underbrace{\sum_\alpha \vec{r}_\alpha{}' \times \sum_{\beta \ne \alpha}\vec{F}_{\alpha\beta}}_{\vec{0}}
- \underbrace{\left(\sum_\alpha m_\alpha \vec{r}_\alpha{}'\right)}_{\vec{0}} \times \ddot{\vec{R}}_{\text{CM}}
$$

逐項檢查後兩項為何雙雙歸零：
1. **內力矩項為零**：因為 $\vec{r}_\alpha{}' - \vec{r}_\beta{}' = \left(\vec{r}_\alpha - \vec{R}_{\text{CM}}\right) - \left(\vec{r}_\beta - \vec{R}_{\text{CM}}\right) = \vec{r}_\alpha - \vec{r}_\beta$，配對後與 3.2 節完全相同，在聯心力內力假設下兩兩相消為 $\vec{0}$。
2. **非慣性附加項為零**（[▶ 45:27](https://youtu.be/cYw6JG5zg1U?t=2727)）：$\ddot{\vec{R}}_{\text{CM}}$ 與足標 $\alpha$ 無關，可提出求和號之外；留下的 $\sum_\alpha m_\alpha \vec{r}_\alpha{}'$ 憑**質心系的重大特色恆等於 $\vec{0}$**！

因此，**不論 $\ddot{\vec{R}}_{\text{CM}}$ 是否為零**（就算質心系是加速中的非慣性系），我們都嚴格證得：

$$
\boxed{\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}' \qquad \text{（在質心系中永遠適用！）}}
$$

【口頭】修正前面那句「$\frac{d\vec{L}}{dt} = \vec{\tau}$ 只能用在慣性系」的說法：**一般非慣性系確實不能用，但質心系是唯一例外！**（當然，若在有加速的質心系中改問單一點粒子或對其他非質心點取矩，就不成立。）

---

## 5. 終極答案：一般物體的完整運動方程

[▶ 47:01](https://youtu.be/cYw6JG5zg1U?t=2821)

至此，第 14 集開場提出的根本問題——「**一般宏觀物體相對於慣性系的運動方程是什麼？**」——終於有了完整且系統化的兩步答案：

$$
\begin{cases}
M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}} & \text{（第一步：把質心當作質量 } M \text{ 的虛擬點粒子，解質心相對於慣性系的平動）} \\[6pt]
\dfrac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}' & \text{（第二步：解整個物體相對於質心的運動，且不必擔心質心系是否為慣性系）}
\end{cases}
$$

兩條方程聯立，就完整決定了任何一般物體（特別是剛體）在慣性系中的全部運動。

---

## 6. 一頁速查表

| 概念 / 公式 | 表達式 | 關鍵推導 / 物理意義 |
|---|---|---|
| 熱力學內能（微觀對應） | $\mathrm{KE}_{\text{內}} + U = E_{\text{系}} - \mathrm{KE}_{\text{CM}}$ | 總能量扣除質心整體平動動能 |
| 一般系統內動能時變率 | $\frac{d\mathrm{KE}_{\text{內}}}{dt} = -\frac{dU}{dt} + \sum_\alpha \dot{\vec{r}}_\alpha{}'\cdot\vec{F}_{\alpha,\text{外}}$ | 由 $\mathrm{KE}_{\text{內}} = \mathrm{KE}_{\text{tot}} - \mathrm{KE}_{\text{CM}}$ 展開並消去 $\dot{\vec{R}}_{\text{CM}}\cdot\vec{F}_{\text{外}}$ |
| 剛體內動能時變率 | $\frac{d\mathrm{KE}_{\text{內}}}{dt} = \vec{\omega}\cdot\vec{\tau}_{\text{外}}'$ | 剛體 $\lvert\vec{r}_\alpha - \vec{r}_\beta\rvert = \text{常數}$＋內力為聯心力 $\Rightarrow \frac{dU}{dt}=0$；$\dot{\vec{r}}_\alpha{}' = \vec{\omega}\times\vec{r}_\alpha{}'$＋三重積互換 |
| 總角動量分解 | $\vec{L}_{\text{tot}} = \vec{R}_{\text{CM}}\times M\dot{\vec{R}}_{\text{CM}} + \sum_\alpha m_\alpha \vec{r}_\alpha{}'\times\dot{\vec{r}}_\alpha{}'$ | 交叉項因 $\sum_\alpha m_\alpha \vec{r}_\alpha{}' = \vec{0}$ 與其導數為零而消去 |
| 慣性系總角動量方程 | $\frac{d\vec{L}_{\text{tot}}}{dt} = \vec{\tau}_{\text{外}}$ | 須假設內力為**聯心力**（強形式牛三律）使 $\left(\vec{r}_\alpha-\vec{r}_\beta\right)\times\vec{F}_{\alpha\beta} = \vec{0}$ |
| 質心系內角動量方程 | $\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$（**永遠適用**） | 附加項 $-\left(\sum_\alpha m_\alpha\vec{r}_\alpha{}'\right)\times\ddot{\vec{R}}_{\text{CM}} \equiv \vec{0}$，質心系就算是非慣性系亦成立 |
| 一般物體兩條運動方程 | $M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}}$ 與 $\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$ | 質心平動＋相對於質心的轉動／內部運動完整刻畫物體運動 |

---

## 7. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 一般物體兩條運動方程與質心系角動量 | 第 16 集（5-3）：補充說明與三個經典習題實戰演練 |
| 剛體定義 $\lvert\vec{r}_\alpha - \vec{r}_\beta\rvert = \text{恆定}$、$\dot{\vec{r}}_\alpha{}' = \vec{\omega}\times\vec{r}_\alpha{}'$ 與內動能守恆 | 第 80–97 集（理論力學二 11-2 ~ 16-2）：剛體的內動能、內角動量、轉動慣量與陀螺運動（特別是 16-1 直接引用本集結果） |
| 聯心力內力假設與空間轉動不變性 | 第 46 集（15-3）：由空間轉動對稱性推導孤立系統角動量守恆 |

---

## 附：本集一句話總結

> **在內力皆為聯心力的假設下，點粒子系統不僅在剛體特例滿足 $\frac{d\mathrm{KE}_{\text{內}}}{dt} = \vec{\omega}\cdot\vec{\tau}_{\text{外}}'$，更因質心系特色 $\sum_\alpha m_\alpha\vec{r}_\alpha{}' = \vec{0}$ 自動消去質心加速度項，使 $\frac{d\vec{L}_{\text{內}}}{dt} = \vec{\tau}_{\text{外}}'$ 即使在非慣性質心系也永遠適用，與 $M\ddot{\vec{R}}_{\text{CM}} = \vec{F}_{\text{外}}$ 共同構成一般物體的完整運動方程。**

---

*筆記依據林立教授「理論力學（一）」5-2 錄影逐字稿（whisper large-v3-turbo，50:05）、黑板影格與 `Thornton & Marion`（5th ed.）§9.4 整理。*
