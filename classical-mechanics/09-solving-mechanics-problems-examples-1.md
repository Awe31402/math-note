---
course: 理論力學（一）（中興大學物理系，林立）
episode: 9
lecture: 3-2（求解力學問題舉例）
date: —
video: https://youtu.be/lLShZge4-jA
notes: 課本 `Thornton & Marion` Ch. 2 §2.4 Examples 2.4–2.6 (pp. 58–66)；點粒子與宏觀系統矛盾的 Q&A、變數可分離習題與能量耗散直接檢驗為課堂補充
---

# 第 9 集 · 3-2：一維可積分推廣、古典點粒子意義與空氣阻力力學例題 [▶ 影片](https://youtu.be/lLShZge4-jA)

← 上一集：[08 牛頓力學概說](08-newtonian-mechanics-overview.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[10](10-charged-particle-in-uniform-magnetic-field.md) →

> **課程**：理論力學（一）（Classical Mechanics I），國立中興大學物理系 — 第 9 集
> **講者**：林立教授
> **來源**：YouTube 錄影逐字稿（41:52，whisper large-v3-turbo）＋ 黑板影格核對 ＋ 課本 `Thornton & Marion`（5th ed.）§2.4, pp. 58–66
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：whisper 將「微觀」聽成「圍觀」、「靜止質量」聽成「淨值質量」、「埃（$\text{\AA}$）」聽成「Omstrang」、「鉛直」聽成「牽直／牽局」、「音速／聲速」聽成「陰速／升速」、「常微分方程」聽成「長位分／常為分方程式」、「$\dot{y}$」聽成「y.／y'」、「耦合」聽成「偶合」、「常向量」聽成「長項量」、「動能」聽成「動囊」、「質點」聽成「值點／指點」、「$\left(0^+\right)^3$」聽成「零正的三次方」。以下正文皆已依黑板影格還原，不再逐處標註。另外 `09:00–11:26` 與 `30:00–32:24` 為擦黑板與寫板書空檔，字幕出現雜訊幻覺，略過。

> 這一集延續牛頓力學的微分方程解法：先收尾一維可積分情形 $F\left(\dot{x}\right)$ 並列出多變數力的「未必可積分」分類，接著回答學生關於「點粒子 vs. 宏觀系統是否矛盾」的犀利提問，釐清古典物理點粒子的極限分割意義；主體進入兩道含線性空氣阻力 $-k\vec{v}$ 的力學例題——**例題一（一維鉛直下落）**與**例題二（二維無耦合斜拋）**，不只示範定積分求速度與終端速度，更反覆運用「同乘 $\dot{y}$ 或與 $\dot{\vec{r}}$ 內積」的小撇步，在不求解方程的情況下直接檢驗耗散力導致的機械能遞減。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 一維可積分情形收尾與多變數力分類](#1-一維可積分情形收尾與多變數力分類)
- [2. 課堂 Q&A：「點粒子」與「宏觀系統」是否矛盾？](#2-課堂-qa點粒子與宏觀系統是否矛盾)
- [3. 例題一：一維鉛直下落（含線性空氣阻力）](#3-例題一一維鉛直下落含線性空氣阻力)
  - [3.1 座標設定與運動方程](#31-座標設定與運動方程)
  - [3.2 定積分求解速度與終端速度](#32-定積分求解速度與終端速度)
  - [3.3 一維向量的符號提醒](#33-一維向量的符號提醒)
  - [3.4 不求解方程直接檢驗能量不守恆](#34-不求解方程直接檢驗能量不守恆)
- [4. 例題二：二維斜拋運動（含線性空氣阻力）](#4-例題二二維斜拋運動含線性空氣阻力)
  - [4.1 向量運動方程、初始條件與無耦合分量](#41-向量運動方程初始條件與無耦合分量)
  - [4.2 向量內積法檢驗機械能耗散](#42-向量內積法檢驗機械能耗散)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Thornton & Marion 5th ed.） |
|---|---|---|
| 一維 $F\left(\dot{x}\right)$ 可積分與多變數力未必可積分清單 | [▶ 00:00](https://youtu.be/lLShZge4-jA?t=0) | §2.4 (p. 55) |
| Q&A：牛頓第二定律「點粒子」與「宏觀」是否矛盾 | [▶ 04:07](https://youtu.be/lLShZge4-jA?t=247) | 【Q&A】課堂補充 |
| 例題一：一維鉛直下落（線性阻力）求 $\dot{y}\left(t\right)$ 與終端速度 | [▶ 11:27](https://youtu.be/lLShZge4-jA?t=687) | §2.4 Example 2.5 (p. 62) |
| 例題一：乘 $\dot{y}$ 直接檢驗機械能耗散 | [▶ 23:08](https://youtu.be/lLShZge4-jA?t=1388) | 課堂補充 |
| 例題二：二維斜拋運動（線性阻力）與無耦合方程組 | [▶ 32:25](https://youtu.be/lLShZge4-jA?t=1945) | §2.4 Examples 2.4, 2.6 (pp. 61, 64–66) |
| 例題二：與 $\dot{\vec{r}}$ 內積直接檢驗機械能耗散 | [▶ 38:15](https://youtu.be/lLShZge4-jA?t=2295) | 課堂補充 |

---

## 1. 一維可積分情形收尾與多變數力分類

[▶ 00:00](https://youtu.be/lLShZge4-jA?t=0)

承接上一集（第 08 集）的一維可積分清單，補完第四種情況——**力只是速度的函數** $m\ddot{x} = F\left(\dot{x}\right)$：

把 $\ddot{x}$ 改寫為 $\frac{d\dot{x}}{dt}$，直接分離變數並對兩邊積分：

$$
m\frac{d\dot{x}}{dt} = F\left(\dot{x}\right) \quad\Longrightarrow\quad \frac{m\,d\dot{x}}{F\left(\dot{x}\right)} = dt \quad\Longrightarrow\quad \int_{\dot{x}\left(0\right)}^{\dot{x}\left(t\right)} \frac{m\,d\dot{x}}{F\left(\dot{x}\right)} = t
$$

原則上只要把左邊積出來，就能反解 $\dot{x}\left(t\right)$，再積分一次得 $x\left(t\right)$（至於具體函數好不好積另當別論，原則上皆**可積分**）。

### 多變數力：未必可積分

[▶ 01:35](https://youtu.be/lLShZge4-jA?t=95)

若一維外力同時依賴兩個以上的變數，一般而言**未必可積分**（注意用詞是「未必」，而非「一定不可」）：

| 一般形式（未必可積分） | 變數可分離特例（課後探討習題） |
|---|---|
| $m\ddot{x} = F\left(\dot{x}, t\right)$ | $f\left(\dot{x}\right)g\left(t\right)$（可否積分？） |
| $m\ddot{x} = F\left(x, \dot{x}\right)$ | $f\left(x\right)g\left(\dot{x}\right)$（可否積分？） |
| $m\ddot{x} = F\left(x, t\right)$ | $f\left(x\right)g\left(t\right)$（可否積分？） |
| $m\ddot{x} = F\left(x, \dot{x}, t\right)$ | $f\left(x\right)g\left(\dot{x}\right)h\left(t\right)$（可否積分？） |

> 以下**不是逐字稿內容**，是依分離變數法對前兩題習題的快速檢驗：
> - $m\frac{d\dot{x}}{dt} = f\left(\dot{x}\right)g\left(t\right) \implies \int \frac{m\,d\dot{x}}{f\left(\dot{x}\right)} = \int g\left(t\right)dt$，可分離變數積分；
> - $m\dot{x}\frac{d\dot{x}}{dx} = f\left(x\right)g\left(\dot{x}\right) \implies \int \frac{m\dot{x}\,d\dot{x}}{g\left(\dot{x}\right)} = \int f\left(x\right)dx$，亦可分離變數積分；
> - $m\ddot{x} = f\left(x\right)g\left(t\right)$ 與三變數乘積則一般仍不可直接用初等分離變數積分。

由此可見，即便是單純的一維力學問題也遠非高中公式所能應付，必須回到常微分方程來處理。

---

## 2. 課堂 Q&A：「點粒子」與「宏觀系統」是否矛盾？

[▶ 04:07](https://youtu.be/lLShZge4-jA?t=247)

【Q&A】下課時有同學提出一個相當犀利的問題：上一集說牛頓第二定律 $\vec{F} = m\vec{a}$ 的適用範圍同時要求「**單個點粒子**」與「**宏觀系統**」——這兩個條件難道不會互相矛盾嗎？
- 真正的幾何點粒子（沒有體積、實驗上尚未發現內在結構者）是電子、光子、夸克、微中子（大陸稱中微子）；
- 但這些全都是**微觀粒子**，受量子不確定性支配，不能用 $\vec{F} = m\vec{a}$（光子甚至靜止質量 $m = 0$，更無從代入）。

**老師的解答（古典物理點粒子的真正含義）**（[▶ 05:43](https://youtu.be/lLShZge4-jA?t=343)）：
1. 日常宏觀世界中（彈珠、BB 彈、鋼珠、甚至海灘上一粒直徑遠大於 $1\,\text{\AA}$ 的沙子）**沒有任何一個物體真的是點粒子**，它們都是具有形狀與體積的宏觀系統，量子效應可忽略。
2. 處理這類宏觀物體時，我們在數學上將它**虛擬地作無窮細微的分割**，分割成無窮多個體積趨近於 $\left(0^+\right)^3$ 的極小塊。
3. 每一小塊在極限下趨向一個點，但因為它隸屬於宏觀系統而忽略量子效應，因此牛頓第二定律所指的「點粒子」，是指這種**古典物理意義下的微元點粒子**，而非電子、夸克等基本微觀粒子——兩條適用條件並不矛盾。

---

## 3. 例題一：一維鉛直下落（含線性空氣阻力）

[▶ 11:27](https://youtu.be/lLShZge4-jA?t=687)

### 3.1 座標設定與運動方程

考慮一質量為 $m$ 的質點在地表附近（重力場均勻，地面參考系視為良好慣性系，忽略地球自轉與公轉的非慣性效應，[▶ 33:26](https://youtu.be/lLShZge4-jA?t=2006)）沿鉛直方向下落，同時受到重力與空氣阻力作用：
- **空氣阻力模型**：在低速（遠低於音速）實驗中，空氣阻力大小與速率一次方成正比、方向與速度相反，即 $-k\dot{y}$（其中阻力常數 $k > 0$）。
- **座標與初始條件**：取地表為原點、**鉛直向上為 $+y$ 軸**；初始時刻 $t = 0$ 時，$y\left(0\right) = h$、$\dot{y}\left(0\right) = 0$（老師另留 $\dot{y}\left(0\right) \ne 0$ 作為課後練習）。

列出一維 $y$ 方向的牛頓第二定律：

$$
m\ddot{y} = -mg - k\dot{y} \qquad \left(k > 0\right)
$$

（兩邊皆為負號：重力向下故為 $-mg$；阻力永遠與速度 $\dot{y}$ 反向故為 $-k\dot{y}$。）

> 【課本補充】`Thornton & Marion` §2.4 Eq. (2.20) (p. 59) 與 Example 2.5 Eq. (2.27) (p. 62) 把線性阻力寫成 $-mk v$（把質量 $m$ 吸收到係數裡使代數更短），因此課本的終端速率寫成 $g/k$；林立教授課堂維持阻力寫成 $-k\dot{y}$（不吸收 $m$），因此終端速度為 $-mg/k$。

### 3.2 定積分求解速度與終端速度

[▶ 13:32](https://youtu.be/lLShZge4-jA?t=812)

將方程兩邊同除以 $m$，並視 $\dot{y}$ 為未知變數分離變數：

$$
\ddot{y} = \frac{d\dot{y}}{dt} = -g - \frac{k}{m}\dot{y} \quad\Longrightarrow\quad \frac{d\dot{y}}{g + \dfrac{k}{m}\dot{y}} = -dt
$$

由 $t = 0$（$\dot{y}\left(0\right) = 0$）定積分至時刻 $t$（$\dot{y} = \dot{y}\left(t\right)$）：

$$
\int_{0}^{\dot{y}\left(t\right)} \frac{d\dot{y}}{g + \dfrac{k}{m}\dot{y}} = -\int_{0}^{t} dt = -t
$$

左邊積分得自然對數：

$$
\frac{m}{k}\ln\left|\frac{g + \dfrac{k}{m}\dot{y}\left(t\right)}{g}\right| = -t \quad\Longrightarrow\quad \ln\left|\frac{g + \dfrac{k}{m}\dot{y}\left(t\right)}{g}\right| = -\frac{k}{m}t
$$

兩邊取指數並整理（因初速為 $0$ 且阻力隨下落漸增至與重力平衡，過程中始終有 $g + \frac{k}{m}\dot{y}\left(t\right) > 0$，可去絕對值）：

$$
\frac{g + \dfrac{k}{m}\dot{y}\left(t\right)}{g} = e^{-\frac{k}{m}t} \quad\Longrightarrow\quad \dot{y}\left(t\right) = \frac{m}{k}\left(-g + g\,e^{-\frac{k}{m}t}\right) = -\frac{mg}{k}\left(1 - e^{-\frac{k}{m}t}\right)
$$

（再對 $t$ 定積分一次即可求得 $y\left(t\right)$，留作課後簡單練習。）

**終端速度（terminal velocity）**（[▶ 22:36](https://youtu.be/lLShZge4-jA?t=1356)）：取 $t \to +\infty$ 的極限，因 $k > 0, m > 0$，故 $e^{-\frac{k}{m}t} \to 0$：

$$
v_t \equiv \lim_{t \to +\infty} \dot{y}\left(t\right) = -\frac{mg}{k}
$$

負號代表向下運動；此時重力 $-mg$ 與向上的空氣阻力 $-k v_t = +mg$ 恰好抵消，加速度趨於零。

### 3.3 一維向量的符號提醒

[▶ 19:22](https://youtu.be/lLShZge4-jA?t=1162)

【口頭】$\dot{y}\left(t\right)$ 是**速度**而非速率，因為它可正可負（正代表向上、負代表向下）。一維運動中方向只有正反兩種，物理學習慣**不在一維向量上方畫箭頭，而以數值的正負號直接代表方向**；切勿因沒畫箭頭就誤以為 $m\ddot{y}, -mg, -k\dot{y}$ 是純量。

### 3.4 不求解方程直接檢驗能量不守恆

[▶ 23:08](https://youtu.be/lLShZge4-jA?t=1388)

再次示範上一集的小撇步：**不先解微分方程，直接對 $m\ddot{y} = -mg - k\dot{y}$ 兩邊同乘 $\dot{y}$**：

$$
m\dot{y}\ddot{y} = -mg\dot{y} - k\dot{y}^2
$$

將前兩項湊成對時間的全微分（因 $m, g$ 皆為常數）：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{y}^2\right) = -\frac{d}{dt}\left(mgy\right) - k\dot{y}^2
$$

移項合併：

$$
\frac{d}{dt}\left(\frac{1}{2}m\dot{y}^2 + mgy\right) = -k\dot{y}^2 \le 0
$$

- 括號內即質點的**總機械能**（動能 $\frac{1}{2}m\dot{y}^2$ ＋ 重力勢能 $mgy$）。
- 因 $k > 0$ 且 $\dot{y}^2 \ge 0$（下落時 $\dot{y} < 0$，平方後必為正），等號右邊 $-k\dot{y}^2$ 在質點運動時恆小於 $0$。
- **物理意義**：機械能不只**不守恆**，而且是**隨時間單調遞減**——因為空氣阻力是**耗散力（dissipative force）**。
- **是否違反能量守恆信念？**（[▶ 28:20](https://youtu.be/lLShZge4-jA?t=1700)）完全沒有！我們堅信的是**孤立系統**的能量守恆；此質點受空氣作用，並非孤立系統。質點損失的機械能轉化為周圍空氣分子的熱動能，整個宇宙（孤立系統）總能量依然守恆。

---

## 4. 例題二：二維斜拋運動（含線性空氣阻力）

[▶ 32:25](https://youtu.be/lLShZge4-jA?t=1945)

### 4.1 向量運動方程、初始條件與無耦合分量

質量為 $m$ 的質點在鉛直 $x\text{–}y$ 平面內以初速 $v_0$、仰角 $\alpha$ 自高度 $h$ 處斜拋，受重力與線性空氣阻力作用。因屬二維運動，必須寫回向量式：

$$
m\ddot{\vec{r}} = \vec{F} = m\vec{g} + \left(-1\right)k\dot{\vec{r}}
$$

（其中 $\vec{g} = -g\vec{e}_y$ 為常向量，$k > 0$。）初始條件為：

$$
\begin{cases}
x\left(0\right) = 0, \\
y\left(0\right) = h,
\end{cases}
\qquad
\begin{cases}
\dot{x}\left(0\right) = v_0\cos\alpha, \\
\dot{y}\left(0\right) = v_0\sin\alpha.
\end{cases}
$$

拆解為 $x, y$ 兩個分量方程組（[▶ 36:09](https://youtu.be/lLShZge4-jA?t=2169)）：

$$
\begin{cases}
m\ddot{y} = -mg - k\dot{y}, \\
m\ddot{x} = -k\dot{x}.
\end{cases}
$$

**核心觀察——無耦合（uncoupled）**：
- $y$ 方程右邊完全不含 $x$ 或 $\dot{x}$，$x$ 方程右邊完全不含 $y$ 或 $\dot{y}$；
- 在數學上完全等同於**兩個獨立的一維常微分方程**各自求解（$y$ 方向與例題一完全相同、僅初速改為 $v_0\sin\alpha$；$x$ 方向更單純，只需在例題一中令 $g = 0$ 即可）。具體積分留作課後練習。

> 【課本補充】`Thornton & Marion` §2.4 Example 2.6 (pp. 64–66) 完整求解了上述二維線性阻力斜拋的 $x\left(t\right), y\left(t\right)$ 與水平射程近似公式；若改為與速率平方成正比的阻力 $-k\left|\vec{v}\right|\vec{v}$，則 $x$ 與 $y$ 分量會透過 $\sqrt{\dot{x}^2 + \dot{y}^2}$ 產生耦合，無法分開解析求解。

### 4.2 向量內積法檢驗機械能耗散

[▶ 38:15](https://youtu.be/lLShZge4-jA?t=2295)

把一維「同乘 $\dot{y}$」推廣到二維／三維向量形式：對 $m\ddot{\vec{r}} = m\vec{g} - k\dot{\vec{r}}$ 兩邊同時與 $\dot{\vec{r}}$ **取內積**：

$$
m\dot{\vec{r}} \cdot \ddot{\vec{r}} = m\dot{\vec{r}} \cdot \vec{g} - k\left|\dot{\vec{r}}\right|^2
$$

利用 $\frac{d}{dt}\left(\frac{1}{2}m\left|\dot{\vec{r}}\right|^2\right) = m\dot{\vec{r}} \cdot \ddot{\vec{r}}$，以及地表附近 $\vec{g}$ 為常向量故 $m\dot{\vec{r}} \cdot \vec{g} = \frac{d}{dt}\left(m\vec{g}\cdot\vec{r}\right)$，移項合併得：

$$
\frac{d}{dt}\left(\frac{1}{2}m\left|\dot{\vec{r}}\right|^2 - m\vec{g} \cdot \vec{r}\right) = -k\left|\dot{\vec{r}}\right|^2 \le 0
$$

驗證第二項的物理意義（[▶ 40:53](https://youtu.be/lLShZge4-jA?t=2453)）：將 $\vec{g} = -g\vec{e}_y$ 與 $\vec{r} = x\vec{e}_x + y\vec{e}_y$ 代入，得

$$
-m\vec{g} \cdot \vec{r} = -m\left(-g\vec{e}_y\right)\cdot\left(x\vec{e}_x + y\vec{e}_y\right) = +mgy
$$

正是重力勢能！因此括號內依然是總機械能（動能＋重力勢能），其時間導數恆小於等於零，再次直接證明耗散力使機械能持續轉為周圍空氣分子的熱動能。

---

## 5. 一頁速查表

| 概念 / 例題 | 核心公式或結論 | 關鍵推導 / 物理意義 |
|---|---|---|
| 一維 $F\left(\dot{x}\right)$ 可積分 | $\int_{\dot{x}\left(0\right)}^{\dot{x}\left(t\right)} \frac{m\,d\dot{x}}{F\left(\dot{x}\right)} = t$ | 視 $\dot{x}$ 為變數分離積分；多變數力一般未必可積分 |
| 古典物理點粒子 | 宏觀物體無窮分割成體積 $\to \left(0^+\right)^3$ 之微元 | 消解「單個點粒子」與「宏觀系統」的矛盾，不同於微觀基本粒子 |
| 線性阻力鉛直下落 | $m\ddot{y} = -mg - k\dot{y} \implies \dot{y}\left(t\right) = -\frac{mg}{k}\left(1 - e^{-\frac{k}{m}t}\right)$ | 初速為 $0$、向上為正；終端速度 $v_t = -\frac{mg}{k}$ |
| 一維能量耗散檢驗 | $\frac{d}{dt}\left(\frac{1}{2}m\dot{y}^2 + mgy\right) = -k\dot{y}^2 \le 0$ | 方程兩邊同乘 $\dot{y}$ 湊全微分；損失機械能轉為空氣熱能 |
| 二維線性阻力斜拋 | $m\ddot{y} = -mg - k\dot{y}$、$m\ddot{x} = -k\dot{x}$ | $x, y$ 兩方程**無耦合**，等價於兩個獨立一維問題 |
| 向量形式能量耗散檢驗 | $\frac{d}{dt}\left(\frac{1}{2}m\lvert\dot{\vec{r}}\rvert^2 - m\vec{g}\cdot\vec{r}\right) = -k\lvert\dot{\vec{r}}\rvert^2 \le 0$ | 向量方程兩邊與 $\dot{\vec{r}}$ 取內積；$-m\vec{g}\cdot\vec{r} = +mgy$ 為重力勢能 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 宏觀物體分割為無窮多個點粒子微元 | 第 14–16 集（5-1 ~ 5-3）：點粒子系統之質心運動、總動量與總角動量定理 |
| 向量方程與 $\dot{\vec{r}}$ 取內積求能量變化 | 第 11–13 集（4-1 ~ 4-3）：一般三維保守力、功與勢能定理的嚴格推導 |
| 耗散力與非耦合常微分方程解法 | [第 10 集](10-charged-particle-in-uniform-magnetic-field.md)（3-3）：例題三——點電荷在均勻靜磁場中的耦合方程組求解 |

---

## 附：本集一句話總結

> **古典牛頓第二定律中的點粒子是指對宏觀物體作無窮細微分割的微元；面對含線性空氣阻力的運動方程，除了透過分離變數與無耦合拆解求解速度與終端速度外，對運動方程直接同乘 $\dot{y}$（或與 $\dot{\vec{r}}$ 取內積）即可免解方程直接看到耗散力造成的機械能單調遞減。**

---

*筆記依據林立教授「理論力學（一）」3-2 錄影逐字稿（whisper large-v3-turbo，41:52）、黑板影格與 `Thornton & Marion`（5th ed.）§2.4 整理。*
