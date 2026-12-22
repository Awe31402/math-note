---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 2
lecture: Lec02（第一週 1/2）
date: Week 1
video: https://youtu.be/1EZj0rEXVjw
notes: 課本 `Khalil` 3rd ed. §1.1–1.2.1（pp. 1–6）、Ch. 2（pp. 35–37, 40）
---

# 第 2 集 · 第一週 (1/2)：線性系統回顧、相平面圖與自治／非自治系統 [▶ 影片](https://youtu.be/1EZj0rEXVjw)

← 上一集：[01](01-course-introduction.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[03](03-equilibrium-stability-phase-portraits-and-controllability.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 2 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（13:27，whisper large-v3-turbo）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §1.1–1.2.1（pp. 1–6）、Ch. 2（pp. 35–37, 40）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：片頭前 15 秒與片尾音樂觸發幻覺字幕（「理論的文化」、「优优独播剧场」等，已忽略）；whisper 將「phase portrait」常聽成「fast portrait／face portrait」、「equilibrium point」聽成「Equivian Point／equalient point」、「linear」聽成「Ninearly／Ninerely」、「nonlinear」聽成「飛線性／飛行性／拿年齡的」、「time invariant」聽成「Pi Invariant」、「solution」聽成「手頭血／神奴旋／商道俊主義／手指血位」、「undamped pendulum」聽成「Undamped Pandurum」、「單擺」聽成「單白」、「sine function」聽成「Sign Function」、「initial condition」聽成「Eleach condition」、「non-autonomous」於 12:15 處聽成「Aautonomous」。以下正文均已依投影片、黑板畫面與控制術語還原。

> 這一集正式進入第一週正課（1/2）：先從「代數方程式的解是點 vs. 微分方程的解是隨時間演變的軌跡」建立**相平面圖（phase portrait）**的幾何直覺，展示加入控制輸入 $u$ 如何改造整個向量場並把原本無法收斂回原點的系統拉回原點；接著區分 **LTI 與 LTV 系統**；再透過多平衡點示意與**無阻尼單擺（undamped pendulum）**對比線性與非線性系統在平衡點個數及**局部／全域穩定性**上的本質差異；最後定義**自治（autonomous）與非自治（non-autonomous）系統**。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 從代數方程式到微分方程：動態系統與相平面圖（Phase Portrait）](#1-從代數方程式到微分方程動態系統與相平面圖phase-portrait)
  - [1.1 代數方程式的解（點）vs. 微分方程的解（軌跡）](#11-代數方程式的解點vs-微分方程的解軌跡)
  - [1.2 相平面圖、穩定性與加入控制輸入 $u$ 的效果](#12-相平面圖穩定性與加入控制輸入-u-的效果)
- [2. 線性非時變（LTI）與線性時變（LTV）系統](#2-線性非時變lti與線性時變ltv系統)
- [3. 為什麼需要非線性控制？多重平衡點與局部／全域穩定性](#3-為什麼需要非線性控制多重平衡點與局部全域穩定性)
  - [3.1 多重平衡點與局部（Local）vs. 全域（Global）穩定性](#31-多重平衡點與局部localvs-全域global穩定性)
  - [3.2 實例對比：線性系統 vs. 無阻尼單擺（Undamped Pendulum）](#32-實例對比線性系統-vs-無阻尼單擺undamped-pendulum)
- [4. 自治系統（Autonomous）與非自治系統（Non-Autonomous）](#4-自治系統autonomous與非自治系統non-autonomous)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本 |
|---|---|---|
| 單元預告：線性回顧、相平面圖、非線性動機、自治／非自治 | [▶ 00:00](https://youtu.be/1EZj0rEXVjw?t=0) | `Khalil` §1.1（pp. 1–4） |
| 代數方程式 vs. 微分方程、相平面圖與控制輸入 $u$ 的作用 | [▶ 01:02](https://youtu.be/1EZj0rEXVjw?t=62) | `Khalil` Ch. 2（pp. 35–36） |
| LTI 與 LTV 系統定義與物理例子 | [▶ 05:11](https://youtu.be/1EZj0rEXVjw?t=311) | `Khalil` §1.1（p. 3） |
| 為什麼要學非線性控制：多平衡點、局部 vs. 全域穩定性 | [▶ 06:05](https://youtu.be/1EZj0rEXVjw?t=365) | `Khalil` §1.1（pp. 3–4） |
| 線性系統 vs. 無阻尼單擺相平面對比 | [▶ 08:44](https://youtu.be/1EZj0rEXVjw?t=524) | `Khalil` §1.2.1（pp. 5–6）、Fig. 2.2（p. 37） |
| 自治系統與非自治系統 | [▶ 12:00](https://youtu.be/1EZj0rEXVjw?t=720) | `Khalil` §1.1（pp. 2–3） |

---

## 1. 從代數方程式到微分方程：動態系統與相平面圖（Phase Portrait）

[▶ 00:25](https://youtu.be/1EZj0rEXVjw?t=25)

**相平面圖（phase portrait）**是用來視覺化系統所有**狀態（state）**隨時間演變軌跡的圖形工具。在實際系統中，狀態 $x$ 往往不是純量（scalar），而是向量（例如包含位置與速度兩個狀態變數）；把這些狀態隨時間共同演化的路徑畫在同一張狀態空間座標圖上，就能直觀看出系統行為與穩定性。

### 1.1 代數方程式的解（點）vs. 微分方程的解（軌跡）

[▶ 01:02](https://youtu.be/1EZj0rEXVjw?t=62) 投影片依序列出三組方程式，說明為何加入時間導數（上方的點 $\dot{\phantom{x}}$）後，解的幾何意義會完全改變：

1. **一維代數方程式（algebraic equation）**：
   $$
   x_1 = -x_1 + 5 \implies 2x_1 = 5 \implies x_1 = 2.5
   $$
   其解畫在一維 $x_1$ 數線上，只是**一個靜止的點**（$x_1 = 2.5$）。

2. **二維聯立代數方程式**：
   $$
   \begin{cases}
   x_1 = -x_2 + 5 \\
   x_2 = x_1
   \end{cases}
   \implies x_1 = 2.5,\quad x_2 = 2.5
   $$
   其解畫在二維 $x_1\text{–}x_2$ 平面上，依然只是**一個靜止的點** $\left(2.5, 2.5\right)$。

3. **二維一階微分方程組（ODE）**：
   $$
   \begin{cases}
   \dot{x}_1 = -x_2 + 5 \\
   \dot{x}_2 = x_1
   \end{cases}
   $$
   一旦出現對時間的導數 $\dot{x}_1 = \dfrac{dx_1}{dt}$、$\dot{x}_2 = \dfrac{dx_2}{dt}$，只要導數不恆為 $0$，狀態就絕不會停在單一點，而是**時間的函數** $\left(x_1\left(t\right), x_2\left(t\right)\right)$——這就是為什麼車輛、機器人等會隨時間運動的物理系統，都必須以微分方程來描述其動態（dynamics）。

### 1.2 相平面圖、穩定性與加入控制輸入 $u$ 的效果

[▶ 02:39](https://youtu.be/1EZj0rEXVjw?t=159)

- **穩定性（stability）的直覺**：就像裝滿水的臉盆拔掉塞子後形成漩渦，無論一開始把物體放在哪個**初始條件（initial condition）**，軌跡最後都會收斂回原點（中心點），這就是穩定的相平面圖。
- **控制輸入 $u$ 的物理與幾何意義**（[▶ 03:13](https://youtu.be/1EZj0rEXVjw?t=193)）：
  - 在馬達控制等實際系統中，控制輸入 $u$ 就是外加的電壓、電流或外力，用來**改寫原系統的微分方程**，進而重塑整張相平面圖的向量場。
  - 以投影片中的系統為例：原無控系統
    $$
    \begin{cases}
    \dot{x}_1 = -x_2 + 5 \\
    \dot{x}_2 = x_1
    \end{cases}
    $$
    老師口頭稱此圖為「不穩定」：因為常數項 $+5$ 存在，在投影片所顯示的座標範圍內箭頭大致都指向右方（例如原點 $\left(0, 0\right)$ 的速度為 $\left(5, 0\right)$ 指向正右方；$x_1 < 0$ 時 $\dot{x}_2 < 0$ 則略偏右下），狀態無法收斂回原點 $\left(0, 0\right)$。
  - 若在第一式加入狀態回授控制 $u = -x_1 - 5$（抵銷 $+5$ 並引入 $-x_1$）：
    $$
    \begin{cases}
    \dot{x}_1 = -x_2 + 5 + \underbrace{\left(-x_1 - 5\right)}_{u} \\
    \dot{x}_2 = x_1
    \end{cases}
    \quad\Longrightarrow\quad
    \begin{cases}
    \dot{x}_1 = -x_2 - x_1 \\
    \dot{x}_2 = x_1
    \end{cases}
    $$
    整個向量場立刻被改造成向原點螺旋收斂的穩定系統——無論從平面上哪個初始點出發，軌跡最終都會盤旋回到原點 $\left(0, 0\right)$。

> 以下**不是逐字稿內容**，是依上述兩組微分方程推論的：
> - 原無控系統 $\dot{x}_1 = -x_2 + 5,\ \dot{x}_2 = x_1$ 的平衡點其實在 $\left(0, 5\right)$，線性部分矩陣 $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ 的特徵值為純虛數 $\pm j$，依 `Khalil` §2.1（p. 40）屬於中心點（center）——軌跡其實是繞著 $\left(0, 5\right)$ 的封閉圓，並不發散，只是在原點附近不會收斂回 $\left(0, 0\right)$（老師口頭從「是否收斂回原點」的角度將它稱為不穩定）。
> - 控制項 $u = -x_1 - 5$ 的兩個分量各司其職：$-5$ 負責抵銷常數項，把平衡點由 $\left(0, 5\right)$ 移回原點 $\left(0, 0\right)$（若只減 $5$，系統仍是 $\dot{x}_1 = -x_2,\ \dot{x}_2 = x_1$，只會繞原點畫圓而不會收斂）；$-x_1$ 則提供阻尼，使閉迴路矩陣 $\begin{bmatrix} -1 & -1 \\ 1 & 0 \end{bmatrix}$ 的特徵方程式成為 $\lambda^2 + \lambda + 1 = 0$，特徵值 $\lambda = -\dfrac{1}{2} \pm j\dfrac{\sqrt{3}}{2}$ 實部皆為負（依 `Khalil` §2.1, p. 40 為穩定焦點 stable focus），軌跡才會螺旋收斂至原點。完整二階線性相平面分類將於第 03 集講授。

#### 沒有解析解時，如何畫出相平面圖？

[▶ 04:08](https://youtu.be/1EZj0rEXVjw?t=248) 對於線性系統，固然可以先解出 $x\left(t\right)$ 再描點繪圖；但即使 ODE **解不出來**，仍然可以直接從微分方程畫出相平面圖（向量場法）：

1. 在狀態平面上任選一個位置 $\left(x_1, x_2\right)$（例如原點 $\left(0, 0\right)$），直接代入微分方程右端算出 $\left(\dot{x}_1, \dot{x}_2\right)$。
2. 向量 $\left(\dot{x}_1, \dot{x}_2\right)$ 即為狀態在該點的**速度方向與大小**，在該處畫出對應箭頭。
3. 狀態沿箭頭方向移動一小步到下一個位置，再依新位置算出新的速度箭頭；串連起每個點的切線方向，即可勾勒出整張相平面軌跡。

【口頭】[▶ 04:48](https://youtu.be/1EZj0rEXVjw?t=288) **相平面圖的定位**：看圖非常適合用來**觀察與理解穩定性**，但實務上**很難直接「看圖設計」控制器**——設計控制器仍必須回到微分方程本身（例如上述觀察到 $+5$ 阻礙收斂到原點，因此直接設計 $u = -x_1 - 5$ 來抵銷並加阻尼）。

> 【課本補充】`Khalil` Ch. 2（pp. 35–37）定義由每個點畫出向量 $f\left(x\right)$ 所構成的圖為**向量場圖（vector field diagram）**（其中 Fig. 2.1 p. 36 示範單一點的向量表示，Fig. 2.2 p. 37 展示無摩擦單擺的完整向量場圖），並將所有軌跡（trajectories / solution curves）組成的族稱為**相平面圖（phase portrait）**；課本亦提醒因軌跡圖消去了時間參數 $t$，它提供的是系統的**定性（qualitative）**行為而非精確的定量時間歷程 $x\left(t\right)$。

---

## 2. 線性非時變（LTI）與線性時變（LTV）系統

[▶ 05:11](https://youtu.be/1EZj0rEXVjw?t=311)

回顧線性控制中的兩類線性系統（其中 $x$ 為狀態向量，例如位置與速度；$u$ 為控制輸入；矩陣 $A, B$ 與系統物理參數如質量、阻尼等有關）：

| 類別 | 狀態方程式 | 係數矩陣特性 | 投影片範例 | 物理直覺【口頭】 |
|---|---|---|---|---|
| **線性非時變（LTI, Linear Time-Invariant）** | $\dot{x} = Ax + Bu$ | $A, B$ 為常數矩陣（time-invariant） | $\dot{x}_1 = -x_1 + u$ | 控制一台**質量固定不變**的車 |
| **線性時變（LTV, Linear Time-Varying）** | $\dot{x} = A\left(t\right)x + B\left(t\right)u$ | $A\left(t\right), B\left(t\right)$ 為時間的函數（time-varying） | $\dot{x}_1 = -t^2 x_1 + t u$ | 控制一台**邊開邊漏油、質量持續減少**的車 |

> ⚠️ 逐字稿缺字：[▶ 05:35](https://youtu.be/1EZj0rEXVjw?t=335) 老師口頭講解第二類時，whisper 誤記「Ninerely time variant 就是說我這個質量是不變的，AB 是 constant，在這邊呢 variant 就是說它這個參數會時間變」，結合投影片（`02/00330.jpg`）可知老師前半句是在指著上方 LTI 補充「質量不變、$A, B$ 是常數」，後半句才指向下方 LTV 說明參數隨時間變化，控制問題相對更困難。

---

## 3. 為什麼需要非線性控制？多重平衡點與局部／全域穩定性

[▶ 06:05](https://youtu.be/1EZj0rEXVjw?t=365)

既然線性系統工具簡單好用，為何還需要學習非線性控制系統？本集重點指出線性與非線性系統的兩大本質差異：**平衡點（equilibrium points）**與**局部／全域性質（local / global properties）**。

### 3.1 多重平衡點與局部（Local）vs. 全域（Global）穩定性

[▶ 06:15](https://youtu.be/1EZj0rEXVjw?t=375)

1. **平衡點個數差異**：
   - **線性系統**：一般只有**唯一一個**孤立平衡點（通常在原點）；一旦設計好控制器證明該平衡點穩定，整個問題就結束了。
   - **非線性系統**：往往同時存在**多個平衡點**，而且每個平衡點的穩定性可能完全不同——有些穩定（軌跡向內收斂）、有些不穩定（軌跡向外發散）。
2. **局部穩定（Local Stability）vs. 全域穩定（Global Stability）**（[▶ 06:42](https://youtu.be/1EZj0rEXVjw?t=402)）：
   - 老師在黑板上畫出具有三個平衡點的二維相平面：其中一個為穩定平衡點（越轉越小、螺旋向內收斂），另外兩個為不穩定平衡點（其一為螺旋向外發散、老師口頭形容「越轉越大」，另一則為箭頭直接從該點向外發散）。
   - **全域穩定（global stability）**：不論系統從狀態空間中**任何初始條件**出發，都能保證最終收斂至目標平衡點。
   - **局部穩定（local stability）**：只有在目標平衡點附近的特定區域內出發才會被吸引而穩定；一旦初始狀態落入不穩定區域就可能發散。
3. **無解析解帶來的實務安全風險**（[▶ 07:38](https://youtu.be/1EZj0rEXVjw?t=458)）：
   - 【口頭】若設計一台車的控制器只具備局部穩定，當車輛從某個初始位置與速度出發時，由於非線性 ODE 通常解不出來，你根本無法直接預測 1 秒或 2 秒後狀態會不會飄進不穩定區域造成危險。若無法透過控制讓所有平衡點都穩定，就必須精確掌握穩定區域並避開危險的平衡點，這使得非線性控制器的分析與設計遠比線性系統困難。

> 【課本補充】`Khalil` §1.1（pp. 3–4）指出線性化（linearization）只能預測操作點附近的「局部」行為，無法保證「全域」行為；除多重孤立平衡點外，課本另列出有限時間逃逸、極限環、次諧波／幾乎週期振盪、混沌與多重行為模式等本質非線性現象，本集未展開。

### 3.2 實例對比：線性系統 vs. 無阻尼單擺（Undamped Pendulum）

[▶ 08:44](https://youtu.be/1EZj0rEXVjw?t=524) 投影片並排比較兩個二階系統的方程式與相平面圖：

1. **線性系統**：
   $$
   \begin{cases}
   \dot{x}_1 = -x_2 - x_1 \\
   \dot{x}_2 = x_1
   \end{cases}
   $$
   - 右端對 $x_1, x_2$ 皆滿足線性關係（狀態變兩倍，右端亦變兩倍）。
   - 相平面上只有**唯一一個平衡點 $\left(0, 0\right)$**，無論從何處出發皆螺旋收斂至原點。

2. **非線性系統——無阻尼單擺（Undamped Pendulum）**：
   $$
   \begin{cases}
   \dot{x}_1 = x_2 \\
   \dot{x}_2 = -\sin\left(x_1\right)
   \end{cases}
   $$
   - 狀態物理意義：$x_1$ 為擺桿與鉛垂向下方向的夾角（弧度），$x_2 = \dot{x}_1$ 為角速度。
   - 因出現非線性函數 $\sin\left(x_1\right)$（$x_1$ 加倍時 $\sin\left(x_1\right)$ 不會跟著加倍），不再滿足線性性質。
   - **多重平衡點與物理直覺**（[▶ 09:30](https://youtu.be/1EZj0rEXVjw?t=570)）：
     - $\left(x_1, x_2\right) = \left(0, 0\right)$（自然下垂靜止）：**穩定平衡點**。
       - 老師在 [▶ 10:24](https://youtu.be/1EZj0rEXVjw?t=624)–[▶ 10:57](https://youtu.be/1EZj0rEXVjw?t=657) 口頭解釋：稍微撥動給一個小角度偏移，單擺會產生角速度 $x_2$，「最後還是會回到原點」。
       - **來源補充對照**：就投影片所列的**無阻尼（undamped）**模型與相平面圖而言，實際軌跡是繞著 $\left(0, 0\right)$ 的封閉圓環／橢圓，單擺會持續來回擺盪、不會停在原點（屬於穩定但不漸近穩定）；必須存在摩擦阻尼才會真正收斂回原點（參見下方 `Khalil` p. 6 eq. 1.7–1.8 補充）。
     - $\left(x_1, x_2\right) = \left(\pi, 0\right)$（直立朝上 $180^\circ$ 倒擺）：**不穩定平衡點**。理論上精準立在頂點可維持平衡，但「**平衡不代表穩定**」——只要給極微小的擾動偏移，單擺就會倒下，不再回到 $\left(\pi, 0\right)$。
     - $\left(x_1, x_2\right) = \left(2\pi, 0\right)$（轉一整圈回到下垂位置，$2\pi \approx 6.28$）：與 $x_1 = 0$ 物理位置相同，再次為**穩定平衡點**（依週期性共有無窮多個平衡點 $x_1 = n\pi,\ x_2 = 0,\ n \in \mathbb{Z}$）。

> ⚠️ 逐字稿缺字：[▶ 09:45](https://youtu.be/1EZj0rEXVjw?t=585) 老師指向橫軸 $x_1 \approx 6.28$ 處說明 $2\pi$，whisper 漏字寫成「大概 6.28 大概 $\pi$ 的位置」，實際由前句與投影片橫軸座標可知 $6.28 \approx 2\pi$。

> 【課本補充】`Khalil` §1.2.1（pp. 5–6, eq. 1.5–1.6）由牛頓第二定律推導完整含阻尼單擺方程式 $m l \ddot{\theta} = -m g \sin\theta - k l \dot{\theta}$，令 $x_1 = \theta,\ x_2 = \dot{\theta}$ 得：
> $$
> \dot{x}_1 = x_2, \qquad \dot{x}_2 = -\frac{g}{l}\sin x_1 - \frac{k}{m} x_2
> $$
> 當忽略摩擦阻尼（$k = 0$）時即為 `Khalil` p. 6 eq. (1.7)–(1.8)：$\dot{x}_1 = x_2,\ \dot{x}_2 = -\dfrac{g}{l}\sin x_1$（再正規化取 $\dfrac{g}{l} = 1$ 即為本集投影片方程式）。課本明確指出無摩擦單擺為**保守系統（conservative system）**：給予初始推動後，會在動能與位能之間無耗散交換而**永遠持續振盪**（不會停在原點），須有摩擦係數 $k > 0$ 才會收斂。

---

## 4. 自治系統（Autonomous）與非自治系統（Non-Autonomous）

[▶ 12:00](https://youtu.be/1EZj0rEXVjw?t=720)

不論系統是線性或非線性，皆可依微分方程右端是否**顯式（explicitly）包含時間 $t$** 分為兩類：

### 定義與投影片範例

1. **自治系統（Autonomous System）**（可為線性或非線性）：
   - **定義**：動態方程式**不顯式依賴時間 $t$**（does NOT explicitly depend on time），記為：
     $$
     \dot{x} = f\left(x\right)
     $$
   - 雖然狀態 $x = x\left(t\right)$ 本身是時間的函數，但只要函數 $f$ 裡沒有直接出現獨立變數 $t$，皆屬自治系統。
   - **投影片範例**：
     $$
     \dot{x} = -x, \qquad \dot{x} = -x^2, \qquad \dot{x} = -\cos\left(x\right)
     $$

2. **非自治系統（Non-Autonomous System）**：
   - **定義**：動態方程式**顯式依賴時間 $t$**（explicitly depends on time）。
   - **記號說明**：本集投影片簡寫為 $\dot{x} = f\left(x\left(t\right)\right)$（並將 $t$ 標紅強調）；依課本 `Khalil` §1.1（p. 2, eq. 1.3）標準記號，非自治系統應寫為：
     $$
     \dot{x} = f\left(t, x\right)
     $$
     以清楚區分「狀態 $x$ 隱含隨時間變」與「向量場 $f$ 顯式隨時間 $t$ 變」。
   - **投影片範例**：
     $$
     \dot{x} = -x + t, \qquad \dot{x} = -\sin\left(t\right) x^2, \qquad \dot{x} = -\cos\left(t\right)\cos\left(x\right)
     $$

### 相平面圖的關鍵差異

[▶ 12:40](https://youtu.be/1EZj0rEXVjw?t=760)

- **自治系統**：給定微分方程後，整個狀態空間的向量場固定不變，因此有**唯一一張靜止不變的相平面圖**。
- **非自治系統**：因為動態本身隨時間 $t$ 改變，**相平面圖會隨時間「飄移」**，每個時刻 $t$ 的相平面都不一樣，因此控制器設計會更加困難。

> 【課本補充】`Khalil` §1.1（pp. 2–3）指出自治系統又稱**非時變（time-invariant）**系統，其行為對時間原點平移 $t \to \tau = t - a$ 具有不變性；非自治系統又稱**時變（time-varying）**系統，對照本集第 2 節，LTI 是線性的自治系統（無控時），LTV 則是線性的非自治系統。

---

## 5. 一頁速查表

### 方程式類型與幾何解對照

| 類型 | 範例 | 解的幾何意義 |
|---|---|---|
| 代數方程式（1D / 2D） | $x_1 = -x_1 + 5$；$\begin{cases} x_1 = -x_2 + 5 \\ x_2 = x_1 \end{cases}$ | 靜止的單一點（$2.5$ 或 $\left(2.5, 2.5\right)$） |
| 微分方程組（ODE） | $\begin{cases} \dot{x}_1 = -x_2 + 5 \\ \dot{x}_2 = x_1 \end{cases}$ | 隨時間演變的曲線軌跡；每點代入右端即得速度向量 $\left(\dot{x}_1, \dot{x}_2\right)$ |
| 加入狀態回授控制 $u$ | $u = -x_1 - 5 \implies \dot{x}_1 = -x_2 - x_1,\ \dot{x}_2 = x_1$ | 直接改寫向量場，將原點改造成全域穩定收斂點 |

### 系統分類核心定義與關鍵特徵

| 對照組 | 數學形式 | 關鍵判別一步與核心特徵 |
|---|---|---|
| **LTI vs. LTV** | $\dot{x} = Ax + Bu$ vs. $\dot{x} = A\left(t\right)x + B\left(t\right)u$ | 看係數矩陣 $A, B$ 是否為常數（固定質量車 vs. 漏油變質量車） |
| **線性 vs. 非線性** | $\dot{x} = Ax$ vs. $\dot{x} = f\left(x\right)$（如無阻尼單擺 $\dot{x}_2 = -\sin x_1$） | 線性通常僅單一孤立平衡點且具全域性；非線性常有**多重平衡點**（如 $x_1 = 0, \pi, 2\pi$），穩定性各異且多為**局部穩定** |
| **平衡 vs. 穩定** | 單擺 $\left(\pi, 0\right)$ 滿足 $\dot{x}_1 = \dot{x}_2 = 0$ | 平衡點只代表速度為零可停住，**平衡不代表穩定**（微小擾動即倒下） |
| **自治 vs. 非自治** | $\dot{x} = f\left(x\right)$ vs. $\dot{x} = f\left(t, x\right)$（投影片記 $f\left(x\left(t\right)\right)$） | 看右端是否**顯式**含 $t$；自治相平面固定不變，非自治相平面隨時間飄移 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 平衡點與穩定性直覺 | 第 03 集（第一週 2/2）：嚴格定義平衡點 $f\left(x_e\right) = 0$、一維偏導數 $\partial f / \partial x$ 判別法與二階線性系統四類特徵值相平面 |
| 自治 vs. 非自治相平面隨時間飄移 | 第 03 集（第一週 2/2）：實際比較 $\dot{x} = f\left(x\right)$ 與 $\dot{x} = f\left(t, x\right)$ 在 $t = 0, 1, 2$ 時相平面的移動；第 09–11 集（第五至六週）：非自治系統 Lyapunov 穩定性分析 |
| 局部（Local）vs. 全域（Global）穩定性 | 第 06–09 集（第三至五週）：Lyapunov 定理、徑向無界（radially unbounded）條件與全域漸近穩定（GAS） |
| 加入控制項 $u$ 消去不良項（如 $u = -x_1 - 5$） | 第 12 集（第七週）：回授線性化（Feedback Linearization）透過回授抵銷非線性項並指定閉迴路動態 |

---

## 附：本集一句話總結

> **相平面圖把微分方程的解視覺化為狀態空間中的向量場與軌跡，而控制器的本質就是透過 $u$ 改寫向量場；與單一平衡點的線性系統不同，非線性系統常伴隨多重平衡點與局部／全域穩定性差異，若系統又顯式依賴時間成為非自治系統，相平面更會隨時間飄移，大幅提升分析與控制難度。**

---

*筆記依據程登湖教授「非線性控制系統」Lec02 第一週 (1/2) 錄影逐字稿（whisper large-v3-turbo，13:27）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §1.1–1.2.1、Ch. 2 整理。*
