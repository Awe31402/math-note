---
course: 電磁學（三）（中興大學物理系）
episode: 138
lecture: 電磁學（三）13-2 電磁勢與規範變換
date: 2021-12-30（YouTube 上傳日）
video: https://youtu.be/CV52KyNu5uA
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.1.1（pp. 436–439，Eqs. 10.1–10.3）、§10.1.2（pp. 439–440，Eq. 10.7）（PDF pp. 455–459）
---

# 第 138 集 · 電磁學（三）13-2：電磁勢與規範變換——第 137 集勘誤（負號、向量式 Fourier 變換）、為什麼要先講電磁勢、由兩個無源 Maxwell 方程引入向量勢 $\vec{A}$ 與純量勢 $\phi$、回到靜場、物理量與輔助量一對無限多、規範變換、規範不變性（規範對稱性）、圖示、選取規範 [▶ 影片](https://youtu.be/CV52KyNu5uA)

← 上一集：[137（共振腔的能量損耗）](137-energy-loss-in-resonant-cavities.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[139（羅倫茲規範）](139-lorenz-gauge.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 138 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（50:44，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §10.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：**靜音／板書時段的幻覺字幕**——`15:45` 句尾至 `16:38`、`19:14` 句尾至 `20:00`、`23:36` 句尾至 `26:23`（「中文字幕志愿者 李宗盛／请不吝点赞…」）、`32:01` 句尾至 `32:31`、`33:31` 句尾至 `37:29`（「1／10 15 13 15／打负有环菇」）。這些時段講者在寫板書或畫圖，沒有內容可還原。規範變換式的正負號字幕沒有念出，依「四項中正負號消掉」的口述與課本 Eq. 10.7 補出（第 3 節標明）。其餘：「電磁勢」→ 电磁式／电磁市场（「電磁勢場」）；「向量勢」→ 向量式／上量式；「純量勢」→ 纯量式／存量式；「純量勢場」→ 纯量市场／存量市场；「電場」→ 电厂；「共振腔」→ 共振枪；「頻譜」同前；「符號」→ 「負號」（推定，`01:02`「我這邊寫一個符號」）；「單元 Fourier 變換」→ 单元负利液变换／单元复利液变换／单元负力液变换；「角頻率」→ 脚频率／角平绿；「分量式」→ 上量式的第X个分量式（推定）；「糊里糊塗」→ 无理糊涂；「磁荷」→ 磁盒／磁壳；「靜磁場」→ 近磁场；「時變」→ 识变／十遍／实变；「旋度」→ 选度／旋渡／旋注；「靜磁學」→ 禁词学；「靜場」→ 进场；「向量勢」→ 向量式（「當初講靜磁學時的向量勢」）；「Maxwell 方程」→ max row方程；「Faraday 定律」→ 法拉基净率；「磁流」→ 磁流伤（推定「磁流項」）；「偏微分」→ 偏为分／片为分；「算符」→ 算幅；「梯度」→ T度；「負梯度」→ 附体度；「$\phi$」→ 非／费／C／P／V；「馬上」→ 哪上；「$\psi$」→ PuC／普C／普世／普希／PoC（推定為規範函數 $\psi$）；「撇」→ 片；「玩」→ 完；「零」→ 零按；「時間 $t$」→ 时间期；「無窮多」→ 无重多；「規範變換」→ 规范变化；「已知」→ 以知；「規範對稱性」→ 规范对称器；「關心」→ 关系；「下車」→ 坐下车（推定「趁下課前」）；「Lorenz 規範」→ 罗伦兹规范。

> 本集開始為**電磁輻射**做準備。先更正第 137 集：Fourier 變換式中一個不小心寫成的負號應是正號（被學生抓包），並解釋那個向量式的單元 Fourier 變換其實代表三個分量式。後見之明：直接算電磁輻射的 $\vec{E}$、$\vec{B}$ 極其可怕，所以退而求其次，引入中介的**電磁勢**，先算電磁勢再代公式得 $\vec{E}$、$\vec{B}$。四個 Maxwell 方程中有兩個無源：磁 Gauss 定律 ⇒ $\vec{B} = \nabla\times\vec{A}$（靜磁學向量勢推廣到時變）；Faraday 定律 ⇒ $\nabla\times\left(\vec{E} + \partial_t\vec{A}\right) = 0$ ⇒ $\vec{E} = -\nabla\phi - \partial_t\vec{A}$。$\vec{A}$（向量勢）與 $\phi$（純量勢）合稱電磁勢，都是場；回到靜場就是靜電勢與靜磁向量勢。古典電磁學中它們是**輔助量**、沒有物理意義（量子物理就不敢說了）。物理量與輔助量的對應**不是一對一，而是一對無限多**：任取行為良好的純量場 $\psi\left(x, y, z, t\right)$，$\vec{A}' = \vec{A} + \nabla\psi$、$\phi' = \phi - \partial_t\psi$ 描述同樣的 $\vec{E}$、$\vec{B}$。這四個分量式叫**規範變換**，$\psi$ 是它的生成函數；在規範變換下 $\vec{E}$、$\vec{B}$ 不變，叫**規範不變性**，也叫**規範對稱性**（物理學中不變性與對稱性是同一詞）。圖示：規範變換只能在同一組物理量對應的輔助場之間走來走去，跑不出去。實際計算前勢必要選定一組 $\vec{A}$、$\phi$，叫**選取規範**。下集介紹最有物理意義的 Lorenz 規範。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 第 137 集勘誤](#1-第-137-集勘誤)
- [2. 引入電磁勢](#2-引入電磁勢)
- [3. 一對無限多：規範變換](#3-一對無限多規範變換)
- [4. 規範不變性（規範對稱性）](#4-規範不變性規範對稱性)
- [5. 圖示](#5-圖示)
- [6. 選取規範](#6-選取規範)
- [7. 一頁速查表](#7-一頁速查表)
- [8. 與後續集數的連結](#8-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 第 137 集勘誤 | [▶ 00:30](https://youtu.be/CV52KyNu5uA?t=30) | — |
| 引入電磁勢 | [▶ 03:41](https://youtu.be/CV52KyNu5uA?t=221) | §10.1.1（pp. 436–437，Eqs. 10.2–10.3） |
| 規範變換、驗證 | [▶ 12:07](https://youtu.be/CV52KyNu5uA?t=727) | §10.1.2（pp. 439–440，Eq. 10.7） |
| 規範不變性、圖示 | [▶ 26:53](https://youtu.be/CV52KyNu5uA?t=1613) | — |
| 選取規範 | [▶ 47:02](https://youtu.be/CV52KyNu5uA?t=2822) | §10.1.3（pp. 440–441） |

---

## 1. 第 137 集勘誤

[▶ 00:30](https://youtu.be/CV52KyNu5uA?t=30)

**被學生抓包的負號**（[▶ 00:30](https://youtu.be/CV52KyNu5uA?t=30)–[▶ 01:33](https://youtu.be/CV52KyNu5uA?t=93)）：上節課講共振腔的共振品質——共振腔有能量損耗時，腔內電場、磁場振盪的頻譜分析——最後一個式子沒問題，但轉換到下一式時糊里糊塗寫了一個負號，應是正號（「是正的話就乾脆擦掉，不要寫」）。之後的正負號都對。

**向量式的 Fourier 變換**（[▶ 01:33](https://youtu.be/CV52KyNu5uA?t=93)–[▶ 03:41](https://youtu.be/CV52KyNu5uA?t=221)）：有學生對上面那個式子感到困惑。上節課說它是一個單元 Fourier 變換，把時間軸 $t$ 換成角頻率軸 $\omega$，這話沒錯；但左右兩邊都是向量，所以它是向量式，代表三個分量式：

$$
\tilde{E}_x\left(\omega\right) = \frac{1}{\sqrt{2\pi}}\int dt\,E_x\left(t\right)e^{i\omega t},\quad\text{以及 } y、z \text{ 分量}
$$

每一式都是一個單元 Fourier 變換，「那就恢復正常了」。

---

## 2. 引入電磁勢

[▶ 03:41](https://youtu.be/CV52KyNu5uA?t=221)

**為什麼**（[▶ 00:00](https://youtu.be/CV52KyNu5uA?t=0)、[▶ 03:41](https://youtu.be/CV52KyNu5uA?t=221)–[▶ 04:45](https://youtu.be/CV52KyNu5uA?t=285)）：終於要講電磁輻射。後見之明：直接算電場、磁場的數學式子極其複雜，所以退而求其次，引入中介的**電磁勢場**，先算電磁勢（稍微可以喘口氣，但也沒有太簡單），再代公式得物理量 $\vec{E}$、$\vec{B}$。

**Step 1：磁 Gauss 定律 ⇒ 向量勢**（[▶ 04:45](https://youtu.be/CV52KyNu5uA?t=285)–[▶ 06:21](https://youtu.be/CV52KyNu5uA?t=381)）：四個 Maxwell 方程中有兩個無源。自然界到目前沒找到磁荷，所以不管靜磁場還是時變磁場，$\nabla\cdot\vec{B} = 0$。數學上可以引入一個行為良好的向量場 $\vec{A}\left(\vec{r}, t\right)$：

$$
\vec{B}\left(\vec{r}, t\right) = \nabla\times\vec{A}\left(\vec{r}, t\right)
$$

這是靜磁學裡向量勢（那時都是靜場、與 $t$ 無關）推廣到時變的情況；時變情況當然包含靜場這個特例。$\vec{A}$ 的每個分量都是 $x, y, z, t$ 的函數，所以是場。

**Step 2：Faraday 定律 ⇒ 純量勢**（[▶ 06:21](https://youtu.be/CV52KyNu5uA?t=381)–[▶ 08:25](https://youtu.be/CV52KyNu5uA?t=505)）：Faraday 定律為什麼無源？沒有磁荷就沒有磁流，等式右側才是零（若有磁流，那裡應有一個磁流項）。把 $\vec{B} = \nabla\times\vec{A}$ 代入；$\vec{A}$ 行為良好，偏微分順序可以顛倒：

$$
\nabla\times\vec{E} = -\frac{\partial}{\partial t}\left(\nabla\times\vec{A}\right) = -\nabla\times\frac{\partial\vec{A}}{\partial t}
\quad\Rightarrow\quad
\nabla\times\left(\vec{E} + \frac{\partial\vec{A}}{\partial t}\right) = 0
$$

旋度為零的向量場可以寫成某個純量場的梯度；故意把負號拉出來，引入行為良好的純量場 $\phi\left(\vec{r}, t\right)$：

$$
\vec{E} + \frac{\partial\vec{A}}{\partial t} = -\nabla\phi
\quad\Rightarrow\quad
\boxed{\vec{E} = -\nabla\phi - \frac{\partial\vec{A}}{\partial t},\qquad \vec{B} = \nabla\times\vec{A}}
$$

四個 Maxwell 方程對任意空間點、任意時刻都成立，所以這兩個表達式也對任意空間點、任意時刻都成立。

**名詞**（[▶ 08:56](https://youtu.be/CV52KyNu5uA?t=536)–[▶ 10:01](https://youtu.be/CV52KyNu5uA?t=601)）：$\vec{A}$ 叫**向量勢**（向量勢場），$\phi$ 叫**純量勢**（純量勢場），合稱**電磁勢**（電磁勢場）；都是 $x, y, z, t$ 的函數。在求解電磁學問題時它們是**輔助量**、輔助場。

**回到靜場**（[▶ 10:01](https://youtu.be/CV52KyNu5uA?t=601)–[▶ 11:05](https://youtu.be/CV52KyNu5uA?t=665)）：所有量都不是時間的函數時 $\partial_t\vec{A} = 0$，$\vec{E} = -\nabla\phi$——就是電磁學（一）的靜電勢；$\vec{B} = \nabla\times\vec{A}$——就是電磁學（二）靜磁學的向量勢。

【口頭】**有沒有物理意義**（[▶ 11:05](https://youtu.be/CV52KyNu5uA?t=665)–[▶ 12:07](https://youtu.be/CV52KyNu5uA?t=727)）：在古典電磁學裡，$\vec{E}$、$\vec{B}$ 是物理量，兩個輔助量沒有物理意義。到了量子物理就不敢說了——那是蠻深刻的問題；這門課講古典電磁學，不牽涉量子化，那些繁難艱深的問題都可以迴避。

【課本補充】Griffiths §10.1.1（pp. 436–437）Eqs. 10.2–10.3 同樣由 $\nabla\cdot\vec{B} = 0$ 與 Faraday 定律引入 $\vec{A}$、$V$（課本用 $V$ 表示純量勢），並把另外兩個 Maxwell 方程改寫成 $\vec{A}$、$V$ 的方程（Eqs. 10.4–10.5）。

---

## 3. 一對無限多：規範變換

[▶ 12:07](https://youtu.be/CV52KyNu5uA?t=727)

**一對無限多**（[▶ 12:07](https://youtu.be/CV52KyNu5uA?t=727)–[▶ 13:12](https://youtu.be/CV52KyNu5uA?t=792)）：仔細看那兩個表達式，物理量與輔助量的對應不是一對一，而是一對多，而且這個多是**無限多**：一組特定的 $\vec{E}$、$\vec{B}$ 可以對應無窮多組 $\vec{A}$、$\phi$，代進表達式後都得到相同的 $\vec{E}$、$\vec{B}$。

**規範變換**（[▶ 13:12](https://youtu.be/CV52KyNu5uA?t=792)–[▶ 15:45](https://youtu.be/CV52KyNu5uA?t=945)）：可以引入**任何一個**行為良好的純量場 $\psi\left(x, y, z, t\right)$（有無窮多個），把原來選定的電磁勢（右上角沒有撇）轉換成新的電磁勢（右上角有撇）：

$$
\boxed{\vec{A}' = \vec{A} + \nabla\psi,\qquad \phi' = \phi - \frac{\partial\psi}{\partial t}}
$$

撇表示函數形式改變了。只要驗證新舊電磁勢描述的 $\vec{E}$、$\vec{B}$ 一模一樣，就證明了一對無限多。

> 以下**不是逐字稿內容**：規範變換式的正負號字幕沒有念出，這裡依講者「代進去四項，正號負號消掉」的口述，採用和 Griffiths Eq. 10.7 相同的寫法。

**Step 1：驗證磁場**（[▶ 17:08](https://youtu.be/CV52KyNu5uA?t=1028)–[▶ 18:43](https://youtu.be/CV52KyNu5uA?t=1123)）：

$$
\vec{B}' = \nabla\times\vec{A}' = \nabla\times\vec{A} + \nabla\times\nabla\psi = \nabla\times\vec{A} = \vec{B}
$$

旋度是線性運算，分成兩項；任何純量場梯度的旋度一定是零。

**Step 2：驗證電場**（[▶ 18:43](https://youtu.be/CV52KyNu5uA?t=1123)、[▶ 20:30](https://youtu.be/CV52KyNu5uA?t=1230)–[▶ 22:35](https://youtu.be/CV52KyNu5uA?t=1355)）：都是線性運算，展開成四項；$\psi$ 行為良好，偏微分順序可以顛倒，一正一負消掉：

$$
\vec{E}' = -\nabla\phi' - \frac{\partial\vec{A}'}{\partial t}
= -\nabla\phi + \nabla\frac{\partial\psi}{\partial t} - \frac{\partial\vec{A}}{\partial t} - \frac{\partial}{\partial t}\nabla\psi
= -\nabla\phi - \frac{\partial\vec{A}}{\partial t} = \vec{E}
$$

所以沒錯：物理量 $\vec{E}$、$\vec{B}$ 與輔助量電磁勢的對應是一對無限多。由此有**規範變換**、**規範對稱**與**選取規範**三個觀念（[▶ 22:35](https://youtu.be/CV52KyNu5uA?t=1355)–[▶ 23:36](https://youtu.be/CV52KyNu5uA?t=1416)）。

**名詞**（[▶ 26:53](https://youtu.be/CV52KyNu5uA?t=1613)–[▶ 30:28](https://youtu.be/CV52KyNu5uA?t=1828)）：
- 上面兩式叫**規範變換**（規範變換式）。嚴格來說向量勢那式有 $x, y, z$ 三個分量式，所以規範變換一共**四個式子**。
- $\psi$ 是生成規範變換的**生成函數**：隨便找一個行為良好的 $\psi$ 往裡面一填，就從舊的變到新的；選不一樣的 $\psi$ 得不一樣的新電磁勢。$\psi$ 有無窮多個，所以從一組特定的舊電磁勢可以變出無窮多組新的，描述的都是同一組 $\vec{E}$、$\vec{B}$。

【課本補充】Griffiths §10.1.2（pp. 439–440）：先問「$\vec{A}' = \vec{A} + \vec{\alpha}$、$V' = V + \beta$ 要描述同樣的場，$\vec{\alpha}$、$\beta$ 必須滿足什麼」，推得 $\vec{\alpha} = \nabla\lambda$、$\beta = -\partial\lambda/\partial t$（Eq. 10.7：$\vec{A}' = \vec{A} + \nabla\lambda$、$V' = V - \partial\lambda/\partial t$），稱為規範變換。課本的 $\lambda$ 即本課的 $\psi$。

---

## 4. 規範不變性（規範對稱性）

[▶ 30:28](https://youtu.be/CV52KyNu5uA?t=1828)

**同一詞**（[▶ 30:28](https://youtu.be/CV52KyNu5uA?t=1828)–[▶ 31:31](https://youtu.be/CV52KyNu5uA?t=1891)）：請注意，以前可能沒強調過：**在物理學中，不變性與對稱性是同一詞**，以後兩個名詞混著用。所以規範對稱（規範對稱性）就是規範不變（規範不變性）。講者認為解說時用「不變性」比較好。

**定義**（[▶ 31:31](https://youtu.be/CV52KyNu5uA?t=1891)–[▶ 33:31](https://youtu.be/CV52KyNu5uA?t=2011)）：不同的電磁勢若以規範變換相關聯，它們描述的 $\vec{E}$、$\vec{B}$ 一樣、不變。簡單來講：

$$
\text{在電磁勢的規範變換之下，電場與磁場不變。}
$$

這叫規範不變性；因為不變性與對稱性同一詞，也叫規範對稱性。

---

## 5. 圖示

[▶ 37:59](https://youtu.be/CV52KyNu5uA?t=2279)

用一個展示方法再複習一次（[▶ 37:59](https://youtu.be/CV52KyNu5uA?t=2279)–[▶ 46:29](https://youtu.be/CV52KyNu5uA?t=2789)）：

```
物理量：      (E₁, B₁)                 (E₂, B₂)          (E₃, B₃) …
                ↑ 一對無限多              ↑
輔助場：  (A₁,φ₁) ⇄ (A₁′,φ₁′)        (A₂,φ₂) ⇄ (A₂′,φ₂′)
              ⇅   ↘                      ⇅   ↘
          (A₁″,φ₁″)  …               (A₂″,φ₂″)  …
          └── 規範變換只在這一格裡 ──┘ └── 這一格 ──┘
```

- 最上面一欄是物理量：電磁學課最重要的物理量 $\vec{E}$、$\vec{B}$，隨時間推移會變化，所以有一組 $\left(\vec{E}_1, \vec{B}_1\right)$，也有另一組 $\left(\vec{E}_2, \vec{B}_2\right)$；長得不一樣就是物理量不一樣。
- 下面是輔助場：對應每一組特定的 $\vec{E}$、$\vec{B}$ 有無窮多組輔助場，其中任何兩組之間的變換都叫規範變換。例如以 $\psi_1'$ 把 $\left(\vec{A}_1, \phi_1\right)$ 變到 $\left(\vec{A}_1', \phi_1'\right)$，以 $\psi_1''$ 變到 $\left(\vec{A}_1'', \phi_1''\right)$。

**心算習題**（[▶ 40:10](https://youtu.be/CV52KyNu5uA?t=2410)–[▶ 41:48](https://youtu.be/CV52KyNu5uA?t=2508)）：「不要用手算，用心算。」已知 $\psi_1'$ 生成 $\left(\vec{A}_1, \phi_1\right) \to \left(\vec{A}_1', \phi_1'\right)$、$\psi_1''$ 生成 $\left(\vec{A}_1, \phi_1\right) \to \left(\vec{A}_1'', \phi_1''\right)$，證明 $\left(\vec{A}_1', \phi_1'\right) \to \left(\vec{A}_1'', \phi_1''\right)$ 也是規範變換，並找出生成函數。「這真的是一個白痴的習題，不會做就太丟臉了。」講者心算說「看起來好像是 $\psi_1' - \psi_1''$，頂多差一個符號」。

> 以下**不是逐字稿內容**，是依規範變換式推論的：$\vec{A}_1'' = \vec{A}_1 + \nabla\psi_1'' = \vec{A}_1' + \nabla\left(\psi_1'' - \psi_1'\right)$，純量勢同理，所以生成函數是 $\psi_1'' - \psi_1'$（就是講者說的「差一個符號」），仍然行為良好。

**規範變換跑不出去**（[▶ 41:48](https://youtu.be/CV52KyNu5uA?t=2508)–[▶ 46:29](https://youtu.be/CV52KyNu5uA?t=2789)）：
- 第二組 $\left(\vec{E}_2, \vec{B}_2\right)$ 也有無窮多組輔助場，兩兩之間也以規範變換聯繫（生成函數如 $\psi_2'$、$\psi_2''$，兩組之間是 $\psi_2'$ 與 $\psi_2''$ 之差）。
- 規範變換「沒有那麼厲害」，不會把 $\vec{E}$、$\vec{B}$ 都改變掉：因為要遵守規範對稱性，**規範變換只能在同一組物理量對應的輔助場之間走來走去，跑不出去**。
- 從 $\left(\vec{E}_1, \vec{B}_1\right)$ 那一格走到 $\left(\vec{E}_2, \vec{B}_2\right)$ 那一格，物理量改變了，對應的輔助場當然也改變——但那個變換**不是規範變換**，是別的。那是什麼樣的變換？現在不關心，以後需要時再計較。
- 第三組、第四組……可以類推。

---

## 6. 選取規範

[▶ 47:02](https://youtu.be/CV52KyNu5uA?t=2822)

第三個名詞：**規範選取**，或**選取規範**（[▶ 47:02](https://youtu.be/CV52KyNu5uA?t=2822)–[▶ 49:09](https://youtu.be/CV52KyNu5uA?t=2949)）。如果真的要引入輔助場 $\vec{A}$、$\phi$ 來表示 $\vec{E}$、$\vec{B}$、幫助計算，實際計算之前勢必要先打定主意選一組特定的 $\vec{A}$、$\phi$：描述同一組物理量的有無窮多組，總要選其中特定的一組——這叫選取規範。在實際操作中逃不了：不選好 $\vec{A}$、$\phi$ 就沒辦法計算。

**本集複習**（[▶ 49:09](https://youtu.be/CV52KyNu5uA?t=2949)–[▶ 50:12](https://youtu.be/CV52KyNu5uA?t=3012)）：引入輔助場（向量勢、純量勢合稱電磁勢）描述 $\vec{E}$、$\vec{B}$；兩者的對應一對無限多，中間是規範變換；規範變換下物理量不變——規範對稱、規範不變；實際計算時一定要選一組特定的電磁勢——選取規範。

**預告**（[▶ 50:12](https://youtu.be/CV52KyNu5uA?t=3012)）：下一節介紹在電磁學計算、尤其電磁輻射計算中最常用、最受重視、大家最喜歡、也最有物理意義的規範——**Lorenz 規範**。

【課本補充】Griffiths §10.1.3（pp. 440–441）介紹兩種常用規範：Coulomb 規範 $\nabla\cdot\vec{A} = 0$（Eq. 10.8）與 Lorenz 規範 $\nabla\cdot\vec{A} = -\mu_0\epsilon_0\,\partial V/\partial t$（Eq. 10.12）。

---

## 7. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| 向量勢 | $\vec{B} = \nabla\times\vec{A}$ | $\nabla\cdot\vec{B} = 0$（無磁荷） |
| 純量勢 | $\vec{E} = -\nabla\phi - \partial_t\vec{A}$ | Faraday：$\nabla\times\left(\vec{E} + \partial_t\vec{A}\right) = 0$ |
| 靜場 | $\vec{E} = -\nabla\phi$，$\vec{B} = \nabla\times\vec{A}$ | $\partial_t\vec{A} = 0$ |
| 規範變換 | $\vec{A}' = \vec{A} + \nabla\psi$，$\phi' = \phi - \partial_t\psi$ | 四個分量式；$\psi$ 是生成函數 |
| $\vec{B}$ 不變 | $\nabla\times\nabla\psi = 0$ | 梯度的旋度為零 |
| $\vec{E}$ 不變 | $\nabla\partial_t\psi - \partial_t\nabla\psi = 0$ | 偏微分順序可交換 |
| 對應關係 | 物理量 : 輔助量 = 1 : ∞ | $\psi$ 任意 |
| 規範不變性 | 規範變換下 $\vec{E}$、$\vec{B}$ 不變 | 不變性 = 對稱性 |
| 合成 | $\left(\vec{A}', \phi'\right) \to \left(\vec{A}'', \phi''\right)$ 的生成函數 $\psi'' - \psi'$ | 心算 |
| 選取規範 | 計算前選定一組 $\vec{A}$、$\phi$ | 逃不了 |

---

## 8. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| Lorenz 規範 | 第 139 集（Lorenz 規範） |
| 以電磁勢計算電磁輻射 | 之後的電磁輻射各集 |

---

## 附：本集一句話總結

> **為了計算電磁輻射，由兩個無源 Maxwell 方程引入電磁勢：$\vec{B} = \nabla\times\vec{A}$、$\vec{E} = -\nabla\phi - \partial_t\vec{A}$；任取行為良好的 $\psi$，規範變換 $\vec{A}' = \vec{A} + \nabla\psi$、$\phi' = \phi - \partial_t\psi$ 不改變 $\vec{E}$、$\vec{B}$（規範不變性＝規範對稱性），所以物理量對輔助量是一對無限多，規範變換只在同一組物理量的輔助場之間走動，而實際計算前必須選取規範。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」13-2 錄影逐字稿（whisper large-v3-turbo，50:44）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §10.1 整理。*
