---
course: 電磁學（二）（中興大學物理系）
episode: 56
lecture: 電磁學（二）3-1 描述介質電性的宏觀參數
date: 2021-03-11（YouTube 上傳日）
video: https://youtu.be/uiArHHHgPh4
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3.2（A Deceptive Parallel, p. 184，Eq. 4.25）、§4.4.1（Susceptibility, Permittivity, Dielectric Constant, pp. 185–187，Eqs. 4.30–4.34，Table 4.2）（PDF pp. 203–206）
---

# 第 56 集 · 電磁學（二）3-1：描述介質電性的宏觀參數——D 與 E 沒有一對一的對應、電極化率 χe、電容率 ε、介電常數 εr、線性／均勻／各向同性 [▶ 影片](https://youtu.be/uiArHHHgPh4)

← 上一集：[055（例題二與電位移向量場）](055-example-2-and-electric-displacement.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[057（最一般的靜電學方程）](057-general-electrostatic-equations-in-media.md) →

> **課程**：電磁學（二）（Electromagnetism II），國立中興大學物理學系 — 第 56 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（53:55，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §4.3–4.4（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【Q&A】` 學生主動提問與回答
> - `【課本補充】` 課本有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：「介質」→ 戒指／界值／界持／介持／借持／鉴石、「絕緣介質」→ 绝缘戒指／绝约戒指／绝缘界值、「輔助場」→ 輔助廠／幅度厂、「電位移向量場」→ 電位移向量廠／电位一向量场／电位仪向量场／電位儀上料場、「時變場」→ 石變廠／十變電場／十遍場、「旋度」→ 全度／旋渡／旋徒、「極化強度向量場」→ 极化强度上量场、「靜電場」→ 进电厂／静电厂／静电草、「$\vec{D}$」→ 大低／大地／大梯（「$\vec{P}$ 的旋度」→ 大梯的旋徒）、「Helmholtz 定理」→ Helm-Holtz／Helm Hosting／Helm Hose／Helm Holtz定律、「恆等式」→ 横等式、「面積分」→ 面积上、「純量場的負梯度」→ 纯亮场的附体度、「上學期」→ 上五学期、「靜電荷密度」→ 静电和密度、「靜電荷」（論證對稱性時指電場）→ 静电荷、「高斯定律」→ 高次定律、「微分形式」→ 维分形式、「比照辦理」→ 比照断领、「$\vec{D}\left(\vec{r}\right)$」→ 大低奥巴尔、「為零」→ 鱼鳞（「剛好那一項為零」）、「式子」→ 柿子、「圓圈」→ 人圈、「$\chi_e$」→ 开E／开1／开一、「靜磁學」→ 进词学、「磁性」→ 词性、「電性」→ 电信、「$\vec{E}_{\text{外}}$、$\vec{E}_b$」→ EY、EB／EBB、「$\epsilon$、$\epsilon_0$、$\epsilon_r$」→ Y、Y0、YR／Y2、「定義式」→ 定义室／定义层、「量綱」→ 量钢／量刚／量缸、「電容率」→ 电容率（正確）、「相對電容率」→ 相对电容力、「介電常數」→ 借电长数、「電磁學三」→ 电子学三、「實數值」→ 十数值、「各向同性／異性」→ 各项同性／各项异性／各項統性、「圖像上」→ 负血上、「空間非均勻」→ 空间非居宇、「顯寫」→ 显写、「時空均勻」→ 通緝均勻（不確定，略）、「二階張量」→ 二階章那樣、「比例常數」→ 比例强数、「施加」→ 加珠、「我加的電場」→ 我家电厂／我家的静电厂、「極化」→ 计划／即化、「其他」→ 另外（「還是要讓另外六個元素為零」）、「$\vec{P}$」→ 批号（「極化出來的 $\vec{P}$」）。`07:14–08:13`、`18:45–22:15`、`35:54–36:24`、`42:12–43:01` 為擦黑板、下課空檔的 whisper 靜音幻覺字幕，正文略過。

> 前半堂複習並強調：引入 $\vec{D}$ 後高斯定律寫成 $\nabla\cdot\vec{D} = \rho_f$，右邊只剩可以控制的自由電荷；**但 $\nabla\times\vec{D} = \nabla\times\vec{P}$ 先天上不一定為零**。用 Helmholtz 定理分別寫出 $\vec{E}$ 與 $\vec{D}$：$\vec{E}$ 完全由 $\rho$ 決定，$\vec{D}$ 的第一項由 $\rho_f$ 決定、**第二項由 $\nabla\times\vec{P}$（介質性質）決定**——所以 $\vec{D}$ 與 $\vec{E}$ 的方程式**沒有一對一的對應**，不可以機械地把求 $\vec{E}$ 的技巧（例如高斯定律積分形式加對稱性）套在 $\vec{D}$ 身上。後半堂介紹實驗物理學家幫忙打破「破不了的圓圈」所總結出的三個**宏觀參數**：電極化率 $\chi_e$（$\vec{P} = \epsilon_0\chi_e\vec{E}_{\text{total}}$，無量綱）、電容率 $\epsilon = \epsilon_0\left(1 + \chi_e\right)$（$\vec{D} = \epsilon\vec{E}$）、相對電容率（介電常數）$\epsilon_r = \epsilon/\epsilon_0 = 1 + \chi_e$；真空看成「很無聊的介質」，$\chi_e = 0$、$\epsilon = \epsilon_0$、$\epsilon_r = 1$。三個其實只有一個：$\chi_e$。最後分類介質的電性：**線性／非線性**（$\chi_e$ 與 $\vec{E}_{\text{total}}$ 無關／有關）、**均勻／非均勻**（與 $\vec{r}$ 無關／有關）、**各向同性／各向異性**（$\chi_e$ 是純數／二階張量），共八種組合；各向異性材料「才有意思」。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 複習：D 的高斯定律與旋度](#1-複習d-的高斯定律與旋度)
- [2. Helmholtz 定理：E 與 D 沒有一對一的對應](#2-helmholtz-定理e-與-d-沒有一對一的對應)
  - [2.1 靜電場](#21-靜電場)
  - [2.2 電位移向量場](#22-電位移向量場)
  - [2.3 警告：高斯定律積分形式不能亂套](#23-警告高斯定律積分形式不能亂套)
- [3. 三個宏觀參數](#3-三個宏觀參數)
  - [3.1 電極化率 χe](#31-電極化率-χe)
  - [3.2 電容率 ε](#32-電容率-ε)
  - [3.3 相對電容率（介電常數）εr；真空](#33-相對電容率介電常數εr真空)
  - [3.4 其實只有一個；導電介質預告](#34-其實只有一個導電介質預告)
- [4. 介質電性的分類](#4-介質電性的分類)
  - [4.1 線性與非線性](#41-線性與非線性)
  - [4.2 均勻與非均勻](#42-均勻與非均勻)
  - [4.3 各向同性與各向異性](#43-各向同性與各向異性)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應課本（Griffiths 4th Ed.） |
|---|---|---|
| 複習 $\vec{D}$；$\nabla\times\vec{D} = \nabla\times\vec{P}$ | [▶ 00:00](https://youtu.be/uiArHHHgPh4?t=0) | §4.3.1–4.3.2 Eq. (4.25)（p. 184） |
| Helmholtz 定理比較 $\vec{E}$、$\vec{D}$ | [▶ 04:08](https://youtu.be/uiArHHHgPh4?t=248) | §4.3.2（p. 184） |
| 三個宏觀參數 | [▶ 22:45](https://youtu.be/uiArHHHgPh4?t=1365) | §4.4.1 Eqs. (4.30)–(4.34)（pp. 185–186） |
| 線性／均勻／各向同性 | [▶ 36:54](https://youtu.be/uiArHHHgPh4?t=2214) | §4.4.1（p. 186，footnote 7） |

---

## 1. 複習：D 的高斯定律與旋度

[▶ 00:00](https://youtu.be/uiArHHHgPh4?t=0)

為了求解介質中的靜電學問題、實際操作方便，引入輔助場**電位移向量場** $\vec{D}$（第 055 集）。因為是靜電學，它不是 $t$ 的顯函數；時變場的情況下就會是。

$$
\vec{D} \equiv \epsilon_0\vec{E} + \vec{P}
$$

**介質中的靜電學理論基礎（第二種說法）**（[▶ 00:31](https://youtu.be/uiArHHHgPh4?t=31)–[▶ 01:31](https://youtu.be/uiArHHHgPh4?t=91)）：

$$
\nabla\cdot\vec{E} = \frac{\rho}{\epsilon_0} = \frac{\rho_f + \rho_b}{\epsilon_0},\qquad \nabla\times\vec{E} = \vec{0}
$$

- $\rho_f$：自由電荷（free charge），「名詞不恰當」（第 055 集）。$\rho_b = -\nabla\cdot\vec{P}$：束縛電荷，數學上、物理來源上都已經看到了（第 052–054 集）。
- 根據 $\vec{D}$ 的定義，高斯定律改寫成 $\nabla\cdot\vec{D} = \rho_f$。等式右邊只剩事先可以擺弄、控制、給定已知的量。這就是引入輔助場的原因：形式上這樣寫，實際求解問題也許比較方便。

**但旋度不一定為零**（[▶ 01:31](https://youtu.be/uiArHHHgPh4?t=91)–[▶ 02:35](https://youtu.be/uiArHHHgPh4?t=155)）：

$$
\nabla\times\vec{D} = \epsilon_0\underbrace{\nabla\times\vec{E}}_{= \vec{0}} + \nabla\times\vec{P} = \nabla\times\vec{P}
$$

$\nabla\times\vec{P}$ 不知道，沒有理由一定要等於零：可能等於零，可能不等於零。所以先天上**不可以寫 $\nabla\times\vec{D} = \vec{0}$**。

**數學形式上沒有一對一的對應**（[▶ 02:35](https://youtu.be/uiArHHHgPh4?t=155)–[▶ 04:08](https://youtu.be/uiArHHHgPh4?t=248)）：單看高斯定律，$\nabla\cdot\vec{E} = \rho/\epsilon_0$ 與 $\nabla\cdot\vec{D} = \rho_f$ 好像有對應：把 $\rho/\epsilon_0$ 換成 $\rho_f$、$\vec{E}$ 換成 $\vec{D}$ 就行。「對不起，你還要注意看第二個式子。」根據 Helmholtz 定理，第二個式子很重要，而它並沒有改寫成 $\nabla\times\vec{D} = \vec{0}$。所以 $\vec{E}$ 和 $\vec{D}$ 滿足的方程式在數學形式上**沒有對照關係，不可以盲目替換**。經由理論檢驗確定可以，才可以替換。

---

## 2. Helmholtz 定理：E 與 D 沒有一對一的對應

[▶ 04:08](https://youtu.be/uiArHHHgPh4?t=248)

### 2.1 靜電場

[▶ 04:08](https://youtu.be/uiArHHHgPh4?t=248)

Helmholtz 定理用在靜電場上：如果 $\vec{E}$ 在無窮遠處以夠快的速度趨於零，則（推導這個恆等式之前那一步的兩項面積分，因為這個前提條件而不見了）（[▶ 04:08](https://youtu.be/uiArHHHgPh4?t=248)–[▶ 05:38](https://youtu.be/uiArHHHgPh4?t=338)）：

$$
\vec{E}\left(\vec{r}\right) = -\nabla\left[\frac{1}{4\pi}\iiint\frac{\nabla'\cdot\vec{E}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'\right] + \nabla\times\left[\frac{1}{4\pi}\iiint\frac{\nabla'\times\vec{E}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'\right]
$$

靜電場旋度為零，第二項不見；代入 $\nabla'\cdot\vec{E} = \rho/\epsilon_0$：

- 靜電場一定可以寫成某個純量場的負梯度，那個純量場就是對應的**靜電位**。
- 把 $\nabla$ 向右作用進去，得到 $\vec{E}\left(\vec{r}\right) = \dfrac{1}{4\pi\epsilon_0}\displaystyle\iiint\rho\left(\vec{r}\,'\right)\frac{\vec{r} - \vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3 r'$——靜電學理論基礎的第二種說法（第三種說法是高斯定律加旋度為零）。

所以靜電場**完全由 $\rho$ 的空間分佈決定**。$\rho$ 有某種對稱性的話，可以先充分利用對稱性論證，再用高斯定律的積分形式計算靜電場（上學期第二章的例題）（[▶ 05:38](https://youtu.be/uiArHHHgPh4?t=338)–[▶ 06:43](https://youtu.be/uiArHHHgPh4?t=403)）。

【Q&A】學生指出板書這個式子分母漏了三次方。「很好，有專心聽講。」（[▶ 17:10](https://youtu.be/uiArHHHgPh4?t=1030)）

### 2.2 電位移向量場

[▶ 08:43](https://youtu.be/uiArHHHgPh4?t=523)

Helmholtz 定理先天上是一個**數學定理**，不是物理定理。所以只要是向量場，就可以用它的觀點來看。輔助場 $\vec{D}$ 雖然沒有物理意義，但畢竟是數學上的向量場，一樣滿足 Helmholtz 定理（[▶ 08:43](https://youtu.be/uiArHHHgPh4?t=523)、[▶ 09:14](https://youtu.be/uiArHHHgPh4?t=554)）。代入 $\nabla'\cdot\vec{D} = \rho_f$、$\nabla'\times\vec{D} = \nabla'\times\vec{P}$：

$$
\vec{D}\left(\vec{r}\right) = \underbrace{-\nabla\left[\frac{1}{4\pi}\iiint\frac{\rho_f\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'\right]}_{\text{第一項：由自由電荷決定}} + \underbrace{\nabla\times\left[\frac{1}{4\pi}\iiint\frac{\nabla'\times\vec{P}\left(\vec{r}\,'\right)}{\left|\vec{r} - \vec{r}\,'\right|}d^3 r'\right]}_{\text{第二項：不一定為零}}
$$

- **第一項**：把 $\nabla$ 向右作用進去，得 $\frac{1}{4\pi}\iiint\rho_f\frac{\vec{r} - \vec{r}\,'}{\left|\vec{r} - \vec{r}\,'\right|^3}d^3 r'$。只看第一項，和靜電場的表達式**的確**有對應關係：把 $\rho/\epsilon_0$ 換成 $\rho_f$ 就行（[▶ 10:19](https://youtu.be/uiArHHHgPh4?t=619)）。
- **第二項**：$\nabla\times\vec{P}$ 先天上沒有一定，「你不可以大剌剌地把這項拿掉」，先天上拿不掉（[▶ 09:46](https://youtu.be/uiArHHHgPh4?t=586)、[▶ 10:49](https://youtu.be/uiArHHHgPh4?t=649)）。

> **警告**（[▶ 10:49](https://youtu.be/uiArHHHgPh4?t=649)–[▶ 14:04](https://youtu.be/uiArHHHgPh4?t=844)）：數學形式上，$\vec{D}$ 與 $\vec{E}$ 之間**沒有完整的一對一對應**。求解 $\vec{E}$ 的技巧，不可以機械化、不假思索、連檢驗都不檢驗地套用在求解 $\vec{D}$ 上。
> **$\vec{D}$ 不是只由自由電荷的空間分佈決定**：自由電荷只決定 $\vec{D}$ 的第一項；第二項由**介質的性質**決定——$\vec{P}$ 長什麼樣子，除了和外加電場有關，還和介質本身的性質有關，根本不是 $\rho_f$ 能決定的。第二項真的為零的話才是。

### 2.3 警告：高斯定律積分形式不能亂套

[▶ 14:04](https://youtu.be/uiArHHHgPh4?t=844)

散度定理是數學定理，不管物理，當然也可以用在 $\vec{D}$ 上（[▶ 14:04](https://youtu.be/uiArHHHgPh4?t=844)–[▶ 15:39](https://youtu.be/uiArHHHgPh4?t=939)）：

$$
\oiint_{\partial\Omega}\vec{D}\cdot d\vec{A} = \iiint_\Omega\rho_f\,d^3 r = Q_{f,\text{enc}}
$$

這和靜電場滿足的積分形式在數學形式上仍有對應。乍看之下似乎可以比照辦理：「一時糊塗」發現自由電荷有某種對稱分佈（例如球對稱），就用高斯定律積分形式算 $\vec{D}$——**很危險很危險**（[▶ 16:10](https://youtu.be/uiArHHHgPh4?t=970)–[▶ 17:10](https://youtu.be/uiArHHHgPh4?t=1030)）：

- 這種做法完全忽略了第二項。
- 如果那一項剛好為零，「瞎貓碰到死耗子，算你碰對了」。萬一那一項不為零，「你這樣做就完蛋了」。
- 接下來講第四章例題時，還會用力強調這件事。

> 以下**不是逐字稿內容**，是依上式推論的補充：用高斯定律積分形式求 $\vec{D}$，除了 $\rho_f$ 要有對稱性，**介質**（也就是 $\vec{P}$）也要有同樣的對稱性，才能論證 $\vec{D}$ 的方向與大小只依賴對應的座標，使得 $\nabla\times\vec{P} = \vec{0}$ 的貢獻消失。例如點電荷放在一個以它為中心的均勻線性介質球裡，兩者都球對稱，才可以這樣算。

【課本補充】Griffiths §4.3.2「A Deceptive Parallel」（p. 184）：「這個推理很誘人，但結論是錯的；特別是，$\vec{D}$ **沒有『庫侖定律』**。」散度不足以決定一個向量場，還需要旋度；而 $\nabla\times\vec{D} = \nabla\times\vec{P}$（Eq. 4.25）一般不為零。課本舉 Prob. 4.11 的棒狀駐極體（bar electret）為例：那裡完全沒有自由電荷，如果相信 $\vec{D}$ 的唯一來源是 $\rho_f$，就會推出 $\vec{D} = 0$ 處處成立，這顯然是錯的。也因為 $\nabla\times\vec{D} \ne \vec{0}$，$\vec{D}$ 不能寫成某個純量的梯度，**沒有 $\vec{D}$ 的「電位」**。

---

## 3. 三個宏觀參數

[▶ 22:45](https://youtu.be/uiArHHHgPh4?t=1365)

這是實驗物理學家介入、幫我們打破那個「破不了的圓圈」（第 052 集）所總結出的**描述絕緣介質電性的宏觀參數**：一共三個，事實上只有一個（[▶ 22:45](https://youtu.be/uiArHHHgPh4?t=1365)、[▶ 23:16](https://youtu.be/uiArHHHgPh4?t=1396)）。

- 這些宏觀參數其實**也可以描述導電介質**的電性。但這門課還在講第四章介質中的靜電學，先限制範圍，只講絕緣介質。

### 3.1 電極化率 χe

[▶ 23:16](https://youtu.be/uiArHHHgPh4?t=1396)

最重要的是第一個：**電極化率**（electric susceptibility）$\chi_e$。下標 $e$ 代表 electric；將來第六章講磁介質中的靜磁學，會有對應的 $\chi_m$（magnetic），描述磁性（[▶ 23:46](https://youtu.be/uiArHHHgPh4?t=1426)）。

$$
\vec{P} = \epsilon_0\chi_e\vec{E}\qquad\text{（$\chi_e$ 的定義式）}
$$

- **再次提醒**：這裡的 $\vec{E}$ 是**總靜電場** $\vec{E}_{\text{total}} = \vec{E}_{\text{外}} + \vec{E}_b$。$\vec{E}_{\text{外}}$ 是做實驗的人可以擺弄、控制、製造的；$\vec{E}_b$ 是介質被極化後的束縛電荷產生的靜電場。為什麼是總電場，講過了（第 052 集）（[▶ 24:18](https://youtu.be/uiArHHHgPh4?t=1458)、[▶ 24:48](https://youtu.be/uiArHHHgPh4?t=1488)）。
- **為什麼放一個 $\epsilon_0$**：唯一的目的，「沒什麼了不起的目的」，是讓 $\chi_e$ 成為**無量綱**的量。請回去自己驗證：$\vec{P}$ 和 $\epsilon_0\vec{E}$ 量綱相同（不管是靜電場還是時變電場），相同量綱之間的比例常數沒有量綱（[▶ 25:19](https://youtu.be/uiArHHHgPh4?t=1519)）。
- 無量綱量的好處：數值是多少就是多少，跟圓周率 $\pi$ 一樣，和用什麼單位去測量電荷、電場強度無關（[▶ 25:49](https://youtu.be/uiArHHHgPh4?t=1549)）。

> 以下**不是逐字稿內容**，是依量綱推論的驗證：$\left[\vec{P}\right] = \mathrm{C\cdot m}/\mathrm{m^3} = \mathrm{C/m^2}$；$\left[\epsilon_0\vec{E}\right] = \frac{\mathrm{C^2}}{\mathrm{N\cdot m^2}}\cdot\frac{\mathrm{N}}{\mathrm{C}} = \mathrm{C/m^2}$。兩者相同，所以 $\chi_e$ 無量綱。

### 3.2 電容率 ε

[▶ 25:49](https://youtu.be/uiArHHHgPh4?t=1549)

第二個宏觀參數：介質的**電容率**（permittivity）（[▶ 26:20](https://youtu.be/uiArHHHgPh4?t=1580)–[▶ 27:52](https://youtu.be/uiArHHHgPh4?t=1672)）：

$$
\epsilon \equiv \epsilon_0\left(1 + \chi_e\right)
$$

$1 + \chi_e$ 是無量綱的數目字，所以 $\epsilon$ 和 $\epsilon_0$ 量綱相同。在這個定義下：

$$
\vec{D} = \epsilon_0\vec{E} + \vec{P} = \epsilon_0\vec{E} + \epsilon_0\chi_e\vec{E} = \epsilon_0\left(1 + \chi_e\right)\vec{E} = \epsilon\vec{E}
$$

數學上也可以反過來，以 $\vec{D} = \epsilon\vec{E}$ 作為 $\epsilon$ 的定義式，從而看出 $\epsilon$ 和 $\epsilon_0$ 同量綱，並反推出 $\epsilon = \epsilon_0\left(1 + \chi_e\right)$。這裡採用前者作為定義式。

### 3.3 相對電容率（介電常數）εr；真空

[▶ 27:52](https://youtu.be/uiArHHHgPh4?t=1672)

第三個宏觀參數：**相對電容率**（relative permittivity）$\epsilon_r$，$r$ 是 relative。相對於誰？相對於**真空**。

**真空作為一個介質**（[▶ 28:23](https://youtu.be/uiArHHHgPh4?t=1703)–[▶ 31:08](https://youtu.be/uiArHHHgPh4?t=1868)）：

- 這門課是古典電磁學，古典物理的觀念裡，真空果真是**啥都沒有**，就是純空間。言下之意，在量子物理裡，真空的內容非常豐富，「小心」。
- 但仍然可以把真空看待成一個介質，「很無聊的一個介質，裡面啥都沒有的介質」。
- 真空作為介質的重大特色：**不可能被極化**。真空中處處 $\vec{P} = \vec{0}$，所以真空的 $\chi_e = 0$，從而真空的 $\epsilon = \epsilon_0$。
- 所以 $\epsilon_0$ 是什麼？**真空的電容率**。$\epsilon$ 是我要研究電性的那個介質的電容率；$\epsilon_0$ 是被看待成介質的真空的電容率。

$$
\epsilon_r \equiv \frac{\epsilon}{\epsilon_0},\qquad \text{真空：}\epsilon_r = \frac{\epsilon_0}{\epsilon_0} = 1
$$

真空的相對電容率為什麼是 1？因為「相對」就是相對於真空，真空相對於它自己，當然是 1。

**介電常數**（[▶ 31:40](https://youtu.be/uiArHHHgPh4?t=1900)、[▶ 32:10](https://youtu.be/uiArHHHgPh4?t=1930)）：$\epsilon_r$ 還有一個比較常用的名稱，老師比較喜歡：**介電常數**（dielectric constant）。它無量綱。根據定義 $\epsilon = \epsilon_0\epsilon_r$，所以 $\vec{D} = \epsilon_0\epsilon_r\vec{E}$。（也可以反過來以此作為 $\epsilon_r$ 的定義。）

【課本補充】Griffiths Eq. (4.33)–(4.34)（p. 186）同樣定義 $\epsilon \equiv \epsilon_0\left(1 + \chi_e\right)$、$\epsilon_r \equiv 1 + \chi_e = \epsilon/\epsilon_0$，並說真空中沒有物質可以極化，所以 $\chi_e = 0$、電容率為 $\epsilon_0$，「這就是為什麼 $\epsilon_0$ 叫做自由空間的電容率」。不過 Griffiths 補一句「我不喜歡這個名稱，因為它暗示真空只是一種特殊的線性介質」——和老師「把真空看成很無聊的介質」的講法剛好是兩種態度。Table 4.2（p. 187）列出常見物質的介電常數；一般物質都 $\epsilon_r > 1$。

### 3.4 其實只有一個；導電介質預告

[▶ 32:41](https://youtu.be/uiArHHHgPh4?t=1961)

$$
\epsilon_r = \frac{\epsilon}{\epsilon_0} = 1 + \chi_e
$$

表面上介紹了三個宏觀參數 $\chi_e$、$\epsilon$、$\epsilon_r$，但 $\epsilon$ 和 $\epsilon_r$ 都可以用 $\chi_e$ 表示，**事實上只有一個**，最重要的是 $\chi_e$。把握住其中一個就行（[▶ 33:13](https://youtu.be/uiArHHHgPh4?t=1993)）。

【口頭】先偷講一句，為了將來電磁學（三）（[▶ 33:44](https://youtu.be/uiArHHHgPh4?t=2024)–[▶ 34:45](https://youtu.be/uiArHHHgPh4?t=2085)）：

- 古典物理的觀念裡，真空啥都沒有，所以不可能導電，必定是絕緣的。
- **絕緣介質的 $\epsilon$ 一定取實數值；導電介質的 $\epsilon$ 會有實部和虛部，虛部和它的導電性成正比。**（一位學生舉手，老師說「你先讓我把話講完」，之後學生說沒事。）
- 聽不懂沒有關係，電磁學（三）會知道為什麼。這門課講到第四章都是絕緣介質，所以這些通通取實數值。

但事情沒有這麼簡單：絕緣介質的電性可以簡單可以複雜——可以是非線性的、空間非均勻的、空間各向異性的。$\chi_e$ 取實數值沒錯，但它的形式不只是一個單純的實數（[▶ 35:15](https://youtu.be/uiArHHHgPh4?t=2115)）。

---

## 4. 介質電性的分類

[▶ 36:54](https://youtu.be/uiArHHHgPh4?t=2214)

### 4.1 線性與非線性

[▶ 36:54](https://youtu.be/uiArHHHgPh4?t=2214)

| | 定義 | $\vec{P}$ 與 $\vec{E}_{\text{total}}$ |
|---|---|---|
| **線性**介質（linear） | $\chi_e$ 與 $\vec{E}_{\text{total}}$ **無關** | $\vec{P} = \epsilon_0\chi_e\vec{E}_{\text{total}}$ |
| **非線性**介質（nonlinear） | $\chi_e$ 與 $\vec{E}_{\text{total}}$ **有關** | $\vec{P} = \epsilon_0\chi_e\left(\vec{E}_{\text{total}}\right)\vec{E}_{\text{total}}$ |

**為什麼這樣叫**（[▶ 37:54](https://youtu.be/uiArHHHgPh4?t=2274)–[▶ 39:24](https://youtu.be/uiArHHHgPh4?t=2364)）：$\epsilon_0$ 是真空的性質，本來就和 $\vec{E}_{\text{total}}$ 無關。如果 $\chi_e$ 也無關，$\vec{P}$ 和 $\vec{E}_{\text{total}}$ 在強度上就是非常單純的**一次方成正比**，在圖像上不就是線性關係嗎？如果 $\chi_e$ 是 $\vec{E}$ 的函數，$\vec{P}$ 已經和 $\vec{E}$ 一次方成正比，$\chi_e$ 又和 $\vec{E}$ 有關，合起來就不再一次方成正比，那就是非線性，「就這麼簡單」。

【課本補充】Griffiths Eq. (4.30)（p. 185）$\vec{P} = \epsilon_0\chi_e\vec{E}$，把遵守這個式子的材料稱為**線性介質**（linear dielectrics），並強調 $\vec{E}$ 是**總電場**——外加電場極化材料，極化又產生自己的場，修正總電場，又改變極化……「要跳出這個無窮迴圈並不總是容易的」（正是第 052 集的「破不了的圓圈」）。footnote 7：現代光學應用中**非線性材料**越來越重要，$\vec{P}$ 的式子裡有第二項，典型是三次方項；一般而言 Eq. (4.30) 可以看成 $\vec{P}$ 對 $\vec{E}$ 泰勒展開的第一個（非零）項。

### 4.2 均勻與非均勻

[▶ 39:24](https://youtu.be/uiArHHHgPh4?t=2364)

講到「均勻」當然是指**空間**均勻，偷懶把「空間」兩字省略。這門課不是講時變場（時變場還要看時間軸上的均勻性），是靜場的情況（[▶ 39:24](https://youtu.be/uiArHHHgPh4?t=2364)、[▶ 39:59](https://youtu.be/uiArHHHgPh4?t=2399)）。

設介質佔據空間區域 $\Omega$（[▶ 40:33](https://youtu.be/uiArHHHgPh4?t=2433)–[▶ 41:40](https://youtu.be/uiArHHHgPh4?t=2500)）：

| | 定義 |
|---|---|
| **空間均勻**（homogeneous） | 在 $\Omega$ 的各個點上 $\chi_e$ 的值都一模一樣：$\chi_e$ 與 $\vec{r}$（或 $x, y, z$）**無關** |
| **空間非均勻** | $\chi_e$ 是 $x, y, z$ 的函數，縮寫成 $\chi_e\left(\vec{r}\right)$ |

### 4.3 各向同性與各向異性

[▶ 42:12](https://youtu.be/uiArHHHgPh4?t=2532)

| | 數學表現 | $\vec{P}$ 與 $\vec{E}$ |
|---|---|---|
| **空間各向同性**（isotropic） | $\chi_e$ 是**純數**（零階張量） | 方向一定**正平行** |
| **空間各向異性**（anisotropic） | $\chi_e$ 是**二階張量** $\overleftrightarrow{\chi}_e$ | 一般不平行；各方向被極化的難易不同 |

（$\chi_e$ 是純數時，它是否和 $x, y, z$、和 $\vec{E}_{\text{total}}$ 有關，那是另外一回事。）（[▶ 43:34](https://youtu.be/uiArHHHgPh4?t=2614)）

**二階張量**（[▶ 44:06](https://youtu.be/uiArHHHgPh4?t=2646)、[▶ 44:37](https://youtu.be/uiArHHHgPh4?t=2677)）：純數是零階張量，向量是一階張量，二階張量有**雙重方向性**。三維空間的二階張量，先選好一組直角座標系，就可以表示成一個 3×3 方陣，這是比較有具體感覺的描述方法。

**各向同性**（[▶ 44:37](https://youtu.be/uiArHHHgPh4?t=2677)–[▶ 46:45](https://youtu.be/uiArHHHgPh4?t=2805)）：$\epsilon_0$ 是有量綱的物理量，數值大於 0；$\chi_e$ 無量綱，數值也大於 0。所以比例常數 $\epsilon_0\chi_e$ 是正實數，$\vec{P}$ 和 $\vec{E}$ 一定**正平行**。施加的電場在哪個方向，被極化出的 $\vec{P}$ 就在哪個方向，而這個方向可以任意。

**各向異性**（[▶ 46:45](https://youtu.be/uiArHHHgPh4?t=2805)–[▶ 47:46](https://youtu.be/uiArHHHgPh4?t=2866)）：$\chi_e$ 是二階張量（上週介紹過的符號，上面兩個箭頭），要取內積：

$$
\vec{P} = \epsilon_0\overleftrightarrow{\chi}_e\cdot\vec{E},\qquad
\begin{pmatrix}P_1\\P_2\\P_3\end{pmatrix} = \epsilon_0\begin{pmatrix}\chi_{11}&\chi_{12}&\chi_{13}\\\chi_{21}&\chi_{22}&\chi_{23}\\\chi_{31}&\chi_{32}&\chi_{33}\end{pmatrix}\begin{pmatrix}E_1\\E_2\\E_3\end{pmatrix}
$$

一般來講，被極化出的 $\vec{P}$ 和 $\vec{E}$ 方向不一致。

**例子**（[▶ 47:46](https://youtu.be/uiArHHHgPh4?t=2866)–[▶ 52:55](https://youtu.be/uiArHHHgPh4?t=3175)）：取對角元素為 1、3、6。（老師一開始說其他六個「我不管」，後來更正：「另外六個元素要都讓它是零，我這個結果才對。」）

$$
\overleftrightarrow{\chi}_e = \begin{pmatrix}1&0&0\\0&3&0\\0&0&6\end{pmatrix}
$$

**現象一：不同方向被極化的難易不同。**
- 電場沿 $x$ 方向、強度 1：$\vec{P} = \epsilon_0\left(1, 0, 0\right)$。方向一致，比例常數 1。
- 電場沿 $y$ 方向：$\vec{P} = \epsilon_0\left(0, 3, 0\right)$。方向一致，比例常數 3。
- 電場沿 $z$ 方向：$\vec{P} = \epsilon_0\left(0, 0, 6\right)$。方向一致，比例常數 6。

雖然 $\vec{P}$ 和 $\vec{E}$ 方向一致，比例常數卻不一樣：**$z$ 方向容易被極化，$x$ 方向不容易被極化**。

**現象二：$\vec{P}$ 和 $\vec{E}$ 方向不一致。** 電場不沿座標軸時，例如 $\vec{E} = \left(1, 1, 1\right)$：$\vec{P} = \epsilon_0\left(1, 3, 6\right)$，第一個方向的係數是 1、第二個是 3、第三個是 6，於是 $\vec{P}$ 的方向和 $\vec{E}$ 不一致。

> 各向異性的介質會有這樣奇怪的現象。【口頭】「這樣子的材料才有意思，才有潛力被我們人類開發，看看能不能做成一些有用的東西替我們人類服務。雖然研究起來複雜，但這樣的材料才有意思。」（[▶ 51:54](https://youtu.be/uiArHHHgPh4?t=3114)、[▶ 52:25](https://youtu.be/uiArHHHgPh4?t=3145)）

（與第 050 集「分子的極化率張量」是同一套數學：對角但元素不相等，$\vec{P}$ 仍可能不平行於 $\vec{E}$；要正比於單位方陣才保證平行。）

> **八種組合**（[▶ 53:26](https://youtu.be/uiArHHHgPh4?t=3206)）：線性／非線性 × 空間均勻／非均勻 × 空間各向同性／各向異性 = $2^3 = 8$ 種可能。其中有一種最複雜（非線性、非均勻、各向異性），有一種最簡單（線性、均勻、各向同性）。

---

## 5. 一頁速查表

| 項目 | 公式 | 關鍵一步 |
|---|---|---|
| $\vec{D}$ 的方程 | $\nabla\cdot\vec{D} = \rho_f$，$\nabla\times\vec{D} = \nabla\times\vec{P}$ | $\nabla\times\vec{E} = \vec{0}$ 只消去一項 |
| Helmholtz 定理 | $\vec{D} = -\nabla\frac{1}{4\pi}\int\frac{\rho_f}{\mathscr{r}} + \nabla\times\frac{1}{4\pi}\int\frac{\nabla'\times\vec{P}}{\mathscr{r}}$ | 第二項由介質決定，不能拿掉 |
| 警告 | $\vec{D}$ 沒有庫侖定律，高斯定律積分形式不能亂套 | 需檢查 $\nabla\times\vec{P}$ 的貢獻是否為零 |
| 電極化率 | $\vec{P} = \epsilon_0\chi_e\vec{E}_{\text{total}}$ | 放 $\epsilon_0$ 讓 $\chi_e$ 無量綱 |
| 電容率 | $\epsilon = \epsilon_0\left(1 + \chi_e\right)$，$\vec{D} = \epsilon\vec{E}$ | 代入 $\vec{D}$ 的定義 |
| 介電常數 | $\epsilon_r = \epsilon/\epsilon_0 = 1 + \chi_e$ | 真空 $\chi_e = 0$，$\epsilon_r = 1$ |
| 線性 | $\chi_e$ 與 $\vec{E}_{\text{total}}$ 無關 | $P \propto E$ 一次方 |
| 均勻 | $\chi_e$ 與 $\vec{r}$ 無關 | — |
| 各向同性 | $\chi_e$ 為純數 | $\epsilon_0\chi_e > 0$ ⇒ $\vec{P}$ 與 $\vec{E}$ 正平行 |
| 各向異性 | $\chi_e$ 為二階張量 | $\mathrm{diag}\left(1, 3, 6\right)$：難易不同、方向不一致 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 最一般的靜電學方程（介質中） | 第 057 集（3-2 最一般的靜電學方程） |
| 高斯定律積分形式求 $\vec{D}$ 的條件 | 第四章後續例題 |
| $\chi_m$ | 第六章（磁介質） |
| 導電介質的複數電容率 | 電磁學（三） |

---

## 附：本集一句話總結

> **$\nabla\cdot\vec{D} = \rho_f$ 看起來像高斯定律，但 $\nabla\times\vec{D} = \nabla\times\vec{P}$ 不一定為零，所以 $\vec{D}$ 不只由自由電荷決定、沒有庫侖定律；介質的電性由一個宏觀參數 $\chi_e$（$\vec{P} = \epsilon_0\chi_e\vec{E}_{\text{total}}$）描述，$\epsilon = \epsilon_0\left(1 + \chi_e\right)$、$\epsilon_r = 1 + \chi_e$ 只是換個寫法；$\chi_e$ 可以依線性、均勻、各向同性與否分成八種情況。**

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（二）」3-1 錄影逐字稿（whisper large-v3-turbo，53:55）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §4.3.2、§4.4.1 整理。*
