---
course: 非線性控制系統（陽明交大機械系，程登湖，106 學年度）
episode: 1
lecture: Lec01（課程介紹）
date: Week 1
video: https://youtu.be/hxggIvsSrHM
notes: 課本 `Khalil` 3rd ed. §1.1（pp. 1–4）；NYCU OCW 課程綱要
---

# 第 1 集 · 課程介紹：非線性控制系統導論、課程架構與評量 [▶ 影片](https://youtu.be/hxggIvsSrHM)

← 上一集：無 ｜ [總目錄](PROGRESS.md) ｜ 下一集：[02](02-linear-review-phase-portraits-and-autonomous-systems.md) →

> **課程**：非線性控制系統（Nonlinear Control Systems），國立陽明交通大學（原交通大學 106 學年度）機械工程學系 — 第 1 集
> **講者**：程登湖教授
> **來源**：YouTube 錄影逐字稿（6:46，whisper large-v3-turbo）＋ 影片投影片／黑板畫面核對 ＋ 課本 `Khalil` 3rd ed. §1.1（pp. 1–4）
> **標記說明**：
> - `【口頭】` 講者口頭補充，課本沒有
> - `【課本補充】` 指定課本 Khalil 3rd ed. 有、課堂未展開細講
> - `⚠️ 逐字稿缺字` 字幕聽錯或掉字；寫出原字幕與修正

> ⚠️ 逐字稿缺字（整集通用）：片頭音樂觸發幻覺字幕「字幕作為李宗盛」（已忽略）；whisper 將「Nonlinear」聽成「Ninia」、「研究所」聽成「營友所」、「ODE」聽成「obd1」、「solution」聽成「手足群」、「第 2 本」聽成「2J 本」、「phase portrait」聽成「face portrait」、「Lyapunov」聽成「Diabonov」。以下正文均已依影片畫面與控制術語還原。

> 這一集為全學期的課程導覽（6 分 46 秒）：說明非線性控制系統的定位與先修數學背景，透過「線性 ODE 可求解析解 vs. 非線性 ODE 往往無解析解」的核心差異，引出本課程**動態系統基礎 → 穩定性分析 → 控制器設計**三大主軸，並介紹指定教科書（Khalil 3rd ed.）、評分方式與全學期將涵蓋的各類非線性控制器。

---

## 目錄

- [0. 這堂課要做什麼](#0-這堂課要做什麼)
- [1. 課程定位與先修要求](#1-課程定位與先修要求)
- [2. 為什麼需要非線性控制？線性 vs. 非線性 ODE](#2-為什麼需要非線性控制線性-vs-非線性-ode)
- [3. 教科書、時數分配與評分標準](#3-教科書時數分配與評分標準)
- [4. 全學期課程進度與控制器鳥瞰](#4-全學期課程進度與控制器鳥瞰)
- [5. 一頁速查表](#5-一頁速查表)
- [6. 與後續集數的連結](#6-與後續集數的連結)

---

## 0. 這堂課要做什麼

| 主題 | 影片 | 對應資料 |
|---|---|---|
| 課程定位、先修課程與數學基礎 | [▶ 00:00](https://youtu.be/hxggIvsSrHM?t=0) | 課堂口頭介紹 |
| 線性 vs. 非線性 ODE 與課程三大主軸 | [▶ 01:28](https://youtu.be/hxggIvsSrHM?t=88) | 黑板板書；`Khalil` §1.1（pp. 1–4） |
| 教科書、時數分配與評分標準 | [▶ 03:55](https://youtu.be/hxggIvsSrHM?t=235) | 課程大綱投影片 |
| 全學期進度與主要控制器方法鳥瞰 | [▶ 04:48](https://youtu.be/hxggIvsSrHM?t=288) | 課程進度表投影片 |

---

## 1. 課程定位與先修要求

[▶ 00:00](https://youtu.be/hxggIvsSrHM?t=0)

【口頭】非線性控制（nonlinear control）相較於傳統線性控制屬於較新的研究與教學領域，台灣開設此門研究所課程的教師相對較少。修習非線性控制的優勢在於**涵蓋範圍更廣**：非線性控制工具不僅能處理非線性系統，也能向下相容應用於線性系統；當線性控制無法解決實際問題時，就必須依靠非線性控制方法。

### 先修課程與必備數學

[▶ 00:40](https://youtu.be/hxggIvsSrHM?t=40)

1. **線性控制系統（Linear Control Systems）**：先修課程。若未曾正式修過但對控制有強烈熱忱仍可選修，課堂上會盡量解釋基本概念。
2. **常微分方程（Ordinary Differential Equation, ODE）**：**必備門檻**（未修過 ODE 則不建議修習本課）。
3. **線性代數（Linear Algebra）**：本課程大量使用**特徵值（eigenvalue）**與**特徵向量（eigenvector）**等觀念。

---

## 2. 為什麼需要非線性控制？線性 vs. 非線性 ODE

[▶ 01:28](https://youtu.be/hxggIvsSrHM?t=88)

本課程聚焦於以**常微分方程（ODE）**描述的**動態系統（dynamic systems）**。在動力學中，依牛頓第二定律 $F = ma$，加速度是位置的二階時間導數，因此物理系統自然會以微分方程呈現；一旦方程式中出現非線性項，該系統即為**非線性動態系統（nonlinear dynamic system）**。

### 核心困難：非線性 ODE 往往無法求出解析解

[▶ 02:20](https://youtu.be/hxggIvsSrHM?t=140) 老師在黑板上並列兩個一階系統做對比：

| 類型 | 微分方程 | 解析解 $x\left(t\right)$ | 行為預測能力 |
|---|---|---|---|
| **線性（Linear）** | $\dot{x} = a x$ | $x\left(t\right) = c e^{at}$ | 直接代值即可知道 $1\text{ s}, 2\text{ s}, 100\text{ s}$ 後 $x\left(t\right)$ 的位置，立刻判斷是否穩定 |
| **非線性（Nonlinear）** | $\dot{x} = x^2 \sin x$ | $x\left(t\right) = \text{?}$（通常無封閉解析解） | 無法寫出 $x\left(t\right)$ 的顯式公式，因此無法靠直接求解來預測系統未來行為或判斷穩定性 |

> **問題本質**：既然多數非線性 ODE **解不出來**，我們如何判斷狀態 $x\left(t\right)$ 隨時間演變究竟穩不穩定、會不會發散到不想要的位置？又該如何在沒有解析解的情況下設計控制器？

這正是本課程架構為**三大主軸**的原因（[▶ 01:28](https://youtu.be/hxggIvsSrHM?t=88)，投影片列於片頭並於 `01:20–03:50` 逐項講解）：

1. **非線性動態系統基礎（The basics of nonlinear dynamic systems）**：如何以非線性 ODE 描述系統並定性分析其行為。
2. **非線性系統穩定性（Stability of nonlinear systems）**：學習一套**不必求出 ODE 解析解**就能判斷系統是否穩定的數學工具（核心為 Lyapunov 理論）。
3. **非線性控制器設計（Controller designs for nonlinear systems）**：具備穩定性分析工具後，進一步針對不同問題設計控制器，驅動系統狀態到達期望目標。

> 【課本補充】`Khalil` §1.1（pp. 1–4）將一般有限維非線性動態系統寫為狀態空間模型 $\dot{x} = f\left(t, x, u\right)$、$y = h\left(t, x, u\right)$（eq. 1.1–1.2），並指出線性系統賴以成立的**疊加原理（superposition principle）**在非線性系統中不再適用，因而會出現多重孤立平衡點、有限時間逃逸（finite escape time）、極限環（limit cycles）與混沌（chaos）等線性系統不存在的現象。本集僅以 $\dot{x} = x^2 \sin x$ 點出「無法求解析解」的動機，其餘現象將於後續章節介紹。

---

## 3. 教科書、時數分配與評分標準

[▶ 03:55](https://youtu.be/hxggIvsSrHM?t=235)

### 教科書（課程大綱投影片）

1. *Applied Nonlinear Control*, J.-J. E. Slotine and W. Li, 1991.
2. ***Nonlinear Systems*, Hassan K. Khalil, 3rd Edition**（【口頭】老師特別推薦此書，稱其為「非線性控制的聖經」，想走控制領域的人幾乎必備，老師自己至今仍常翻閱；本筆記亦以資料夾內此版為主要課本對照）。

### 課程三大單元與時數分配（9 / 9 / 36 小時）

[▶ 04:15](https://youtu.be/hxggIvsSrHM?t=255)

| 單元主題 | 內容綱要 | 講授時數 |
|---|---|---|
| 1. The basics of nonlinear dynamic systems | General properties, phase plots, controllability, observability, etc. | 9 小時 |
| 2. Stability of nonlinear systems | Lyapunov first method, Lyapunov second method, etc. | 9 小時 |
| 3. Controller designs for nonlinear systems | Feedback linearization, sliding mode control, adaptive control, robust control | 36 小時 |

【口頭】課程重心放在第三部分（36 小時），原因是不同非線性系統與不確定性問題需要搭配不同設計工具，控制器種類繁多。

### 評分標準

[▶ 04:35](https://youtu.be/hxggIvsSrHM?t=275)

| 項目 | 佔比 |
|---|---|
| 定期作業（Homeworks） | 20% |
| 第一次期中考（Midterm 1） | 25% |
| 第二次期中考（Midterm 2） | 25% |
| 期末報告（Final Report） | 30% |

（老師提醒四項比重都很關鍵，無法放棄任何一項。）

---

## 4. 全學期課程進度與控制器鳥瞰

[▶ 04:48](https://youtu.be/hxggIvsSrHM?t=288)

投影片列出學期規劃（註：實際錄影進度與初期課綱略有微調，例如實際課程另深入講授 Backstepping、DCAL、Hybrid/Switched Systems，詳見 [PROGRESS.md](PROGRESS.md)）：

- **第 1 週**：線性與非線性系統的差異、**相平面圖（phase portrait / phase plane plots）**與非線性現象（limit cycles, chaos 等）。
- **第 2–3 週**：線性與非線性系統的**可控性（controllability）**與可觀測性（observability）。
- **第 4 週起**：**李雅普諾夫方法（Lyapunov method）**，作為不求解 ODE 即可判斷穩定性的核心工具（課綱另列第 6 週圓判據 Circle criterion）。
- **考試與報告節點（課表投影片）**：第 5 週 Midterm 1、第 10 週 Midterm 2、第 18 週期末口頭報告（oral report）。
- **後半學期——各類非線性控制器設計**：
  1. **回授線性化（Feedback Linearization）**
  2. **滑模控制（Sliding Mode Control, SMC）**：非常經典且廣為人知，但本質上屬於**高頻切換（high-frequency switching）**控制；【口頭】若直接施加在馬達上，高頻切換容易導致**馬達過熱**等實務缺點。
  3. **RISE 控制（Robust Integral of Sign of Error）**：【口頭】針對滑模控制高頻切換缺點的改良方法，因為不再採用高頻切換，施加於馬達時較不易過熱。
  4. **適應控制（Adaptive Control）**：控制器內含**學習（learning）**機制，專門應對**系統參數不確定（uncertain parameters）**的情境——即使未知系統精確參數，也能透過線上學習逐步逼近參數並達成穩定。
  5. **強健控制（Robust Control）**：處理擾動與模型不確定性。
  6. **切換控制（Switched Control）**：非線性控制中較新的分支，適用於同時包含**連續動態（continuous dynamics）**與**離散動態（discrete dynamics）**的混合系統（hybrid systems）。

---

## 5. 一頁速查表

### 課程核心問題與三大主軸

| 主軸 | 核心問題 | 本集提及之代表工具／方法 |
|---|---|---|
| 1. 動態系統基礎（9 hrs） | 如何定性理解無解析解的非線性 ODE？ | 相平面圖（Phase Portrait）、可控性（Controllability）、可觀測性（Observability） |
| 2. 穩定性分析（9 hrs） | 不求 $x\left(t\right)$ 解析解，如何判斷系統是否穩定？ | Lyapunov 第一法、Lyapunov 第二法、圓判據（Circle Criterion） |
| 3. 控制器設計（36 hrs） | 如何針對不同非線性問題設計控制器 $u$？ | Feedback Linearization、Sliding Mode、RISE、Adaptive、Robust、Switched Control |

### 本集預告之控制器定位速查

| 控制器 | 主要針對問題／特色 | 本集提及之實務考量 |
|---|---|---|
| Sliding Mode Control | 經典非線性控制方法 | 高頻切換（high-frequency switching）易造成馬達過熱 |
| RISE Control | 改良 Sliding Mode 的非線性控制 | 非高頻切換，較不易造成致動器（馬達）過熱 |
| Adaptive Control | 系統參數未知或不確定 | 具線上學習機制，可逼近參數或於未知參數下達成穩定 |
| Switched Control | 連續與離散動態並存之系統 | 非線性控制中較新的分支 |

---

## 6. 與後續集數的連結

| 本集觀念 | 後面在哪裡用到 |
|---|---|
| 線性 vs. 非線性 ODE、相平面圖 | 第 02–03 集（第一週）：相平面圖、多重平衡點、自治／非自治系統 |
| 可控性（Controllability）與線性代數特徵值 | 第 03–06 集（第一至三週）：線性化與非線性系統可控性 |
| 不求解 ODE 的穩定性分析（Lyapunov 方法） | 第 06–11 集（第三至六週）：Lyapunov 定理、LaSalle 不變集定理、UUB |
| Feedback Linearization、SMC、Adaptive、Robust | 第 12–17 集（第七至九週）：控制器設計與 Euler-Lagrange 系統追蹤 |
| RISE 控制與切換控制（Switched / Hybrid Systems） | 第 26–27 集（第十六週）：RISE + MNN、Hybrid & Switched Systems |

---

## 附：本集一句話總結

> **因為多數非線性 ODE 無法求出解析解，非線性控制系統課程以「動態定性分析（9 hrs）→ 不求解的 Lyapunov 穩定性理論（9 hrs）→ 針對不同不確定性的多元控制器設計（36 hrs）」為主軸，建立超越線性控制的完整工具箱。**

---

*筆記依據程登湖教授「非線性控制系統」Lec01 課程介紹錄影逐字稿（whisper large-v3-turbo，6:46）、影片投影片／黑板畫面與課本 `Khalil` 3rd ed. §1.1 整理。*
