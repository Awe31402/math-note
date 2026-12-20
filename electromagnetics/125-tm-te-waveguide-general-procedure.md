---
course: 電磁學（三）（中興大學物理系）
episode: 125
lecture: 電磁學（三）9-1 TM 型與 TE 型行波的一般求解過程
date: 2021-12-04（YouTube 上傳日）
video: https://youtu.be/MmRTtj6idDE
notes: 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1–§9.5.2（pp. 425–429，Eqs. 9.175–9.181，TM／TE 標準求解三部曲、Dirichlet／Neumann 主邊界條件與無源電磁對偶性）（PDF pp. 444–448）
---

# 第 125 集 · 電磁學（三）9-1：TM 型與 TE 型行波的一般求解過程（第 124 集勘誤、只需解縱向場的理由、TM／TE 標準求解三部曲、主邊界條件 $\left.E_z\right|=0$ 與 $\left.\frac{\partial B_z}{\partial n}\right|=0$、TM–TE 對偶性）[▶ 影片](https://youtu.be/MmRTtj6idDE)

← 上一集：[124（波導管內單頻電磁行波的一般式）](124-general-form-of-waveguide-modes.md) ｜ [總目錄](PROGRESS.md) ｜ 下一集：[126（求解 TM 型行波）](126-solving-tm-modes-rectangular-waveguide.md) →

> **課程**：電磁學（三）（Electromagnetism III），國立中興大學物理學系 — 第 125 集
> **講者**：中興大學物理系教授（依第 52 集 `28:20`、第 65 集 `55:00`、第 102 集 `16:06`、第 106 集 `35:25` 與第 112 集 `46:37` 字幕推定為林立教授，待確認，見第 1 集）
> **來源**：YouTube 錄影逐字稿（55:43，whisper large-v3-turbo）＋ 課本 Griffiths *Introduction to Electrodynamics* 4th Ed. §9.5.1（SI 單位制）
> **標記說明**：
> - `【口頭】` 講者口頭補充與對偶性評論
> - `【課堂討論】` 學生當場指正板書筆誤與講者更正（依慣例省略學生姓名）
> - `⚠️ 逐字稿缺字` 字幕聽錯、掉字或靜音板書時段幻覺字幕；正文已依上下文與物理意義修正

> ⚠️ 逐字稿缺字與靜音幻覺字幕（整集通用）：本集數段安靜板書／學生提問空檔出現 whisper 幻覺字幕（`04:17–04:45`、`10:55–11:50`、`16:18–17:00`、`17:32–18:00`、`26:05–26:30`、`28:26–29:50`、`39:59–42:25`、`44:50–48:20`、`51:37–53:35` 出現「谢谢观看／感谢观看」「中文字幕志愿者 李宗盛」「中文字幕——YK」「请不吝点赞 订阅 转发 打赏支持明镜与点点栏目」「睡花了」「比方高」「本次は先生再次送ります」等），正文略過。另 `00:30`、`23:43`、`30:59` 出現指正筆誤之學生與攝影同學姓名，依隱私慣例省略。其餘聽錯：「自洽互洽」→ 自曝恰、「縱向」→ 中向／中上、「TM／TE 型」→ TN／T1型、「管壁」→ 管闭／关闭／完毕、「$\frac{\partial}{\partial n}$」→ partial partial n、「$\vec{D}_T$」→ 大DT、「$\varepsilon$」→ Y、「磁荷」→ 磁荷（正確）。

---

## 本集概要

1. **上集（[第 124 集](124-general-form-of-waveguide-modes.md) `37:00` 至末）勘誤與複習**：補上驗證 $\nabla\cdot\vec{E} = 0$ 時板書漏寫的因子 $\omega$（不影響結論）；強調行波要求 $k_z > 0$ 為正實數（不允許虛部以免管內衰減）；點破為何不必傻解 6 條二維亥姆霍茲方程——**只需解 2 條縱向場（$E_z, B_z$）的亥姆霍茲方程，再由關聯式直接求出 4 個橫向分量**，天然避免 6 條解耦方程各自為政、不滿足麥克斯韋關聯的增根陷阱！
2. **TM 型（$B_z \equiv 0$）標準求解三部曲**：（一）解二維亥姆霍茲方程得 $E_z$；（二）代入簡化公式求 $\vec{E}_T, \vec{B}_T$（切記分母 $k_T^2 = k^2 - k_z^2 \neq 0$）；（三）套用理想導體管壁邊界條件（主邊界條件 $\left.E_z\right|_{\text{管壁}} = 0$，外加 $\left.\vec{E}_{T,\parallel}\right|_{\text{管壁}} = \vec{0}$ 與 $\left.B_{T,\perp}\right|_{\text{管壁}} = 0$）。
3. **TE 型（$E_z \equiv 0$）標準求解三部曲與法向導數記號 $\frac{\partial}{\partial n}$**：（一）解二維亥姆霍茲方程得 $B_z$；（二）代入簡化公式求 $\vec{B}_T, \vec{E}_T$；（三）套用理想導體管壁邊界條件——由 $\left.B_{T,\perp}\right|_{\text{管壁}} = \left.\vec{n}\cdot\vec{B}_T\right|_{\text{管壁}} = 0$ 導出 TE 主邊界條件 $\left.\vec{n}\cdot\nabla_T B_z\right|_{\text{管壁}} = 0$（介紹課本簡記為 $\left.\frac{\partial B_z}{\partial n}\right|_{\text{管壁}} = 0$）。
4. **TM 與 TE 的統一形式與無源電磁對偶性**：將第二部曲分別改以 $\vec{H}_T$（TM）與 $\vec{D}_T$（TE）書寫，呈現 TM 與 TE 在方程上的對偶對稱性（源自無源麥克斯韋方程組的電／磁對稱）；但遺憾的是，**主邊界條件（Dirichlet vs. Neumann）並不具備此對稱性**。

---

## 1. 上集勘誤與「為何只需解縱向場 $E_z, B_z$」

[▶ 00:00](https://youtu.be/MmRTtj6idDE?t=0)

- 【課堂討論】**第 124 集勘誤**：學生指出上週（[第 124 集](124-general-form-of-waveguide-modes.md) `37:00` 起）驗證 $\nabla\cdot\vec{E} = 0$ 時板書漏寫了一個因子 $\omega$；雖該項取散度後為零不影響結果，仍正式補上更正。
- **行波 $k_z$ 條件補充** [▶ 02:02](https://youtu.be/MmRTtj6idDE?t=122)：沿 $+z$ 軸傳播的無衰減行波要求 **$k_z > 0$ 為正實數**（負實數為沿 $-z$ 軸傳播；若有虛部則在管內衰減，非吾人所要）。
- **為何只需解 2 條而非 6 條二維亥姆霍茲方程？** [▶ 06:19](https://youtu.be/MmRTtj6idDE?t=379)
  - 表面上 $\vec{E}, \vec{B}$ 共 6 個分量皆滿足 $\left(\nabla_T^2 + k_T^2\right)\psi\left(\vec{r}_T\right) = 0$（講者於 `11:55` 自行更正板書漏寫下標 $T$ 成 $\nabla^2$ 之筆誤）；
  - 但這 6 條方程彼此完全解耦，若傻傻分別求解，無法保證解出的橫向場與縱向場滿足麥克斯韋關聯式！
  - **正確作法**：只從二維亥姆霍茲方程解出縱向場 $E_z\left(\vec{r}_T\right)$ 與 $B_z\left(\vec{r}_T\right)$，再直接代入橫縱關聯式算出 $\vec{E}_T, \vec{B}_T$，便**自動保證關聯式正確**！（留課後習題：驗證當 $E_z, B_z$ 滿足二維亥姆霍茲方程時，由關聯式產出的 $\vec{E}_T, \vec{B}_T$ 也自動滿足二維亥姆霍茲方程。）

---

## 2. TM 型（$B_z \equiv 0,\; E_z \neq 0$）標準求解三部曲

[▶ 10:25](https://youtu.be/MmRTtj6idDE?t=625)（因麥克斯韋方程組線性，可不失一般性分別求解 TM 與 TE 兩組線性獨立解再疊加）

1. **第一部曲（求解縱向場 $E_z$）**：解單一純量二維亥姆霍茲方程（$B_z \equiv 0$ 平凡滿足）：
   $$\left(\nabla_T^2 + k_T^2\right)E_z\left(\vec{r}_T\right) = 0 \qquad \left(k_T^2 = k^2 - k_z^2 > 0\right)$$
2. **第二部曲（代入簡化式求橫向場，注意分母 $k_T^2 \neq 0$！）** [▶ 14:04](https://youtu.be/MmRTtj6idDE?t=844)：
   $$\vec{E}_T = \frac{i k_z}{k_T^2}\nabla_T E_z, \qquad \vec{B}_T = \frac{i\omega\varepsilon\mu}{k_T^2}\left(\vec{e}_L\times\nabla_T E_z\right)$$
   完整場即 $\vec{E} = \left(\vec{E}_T + E_z\vec{e}_L\right)e^{i\left(k_z z - \omega t\right)}$、$\vec{B} = \vec{B}_T\,e^{i\left(k_z z - \omega t\right)}$。
   （【課堂討論】`18:36` 學生指出板書誤將第二式中的 $E_z$ 寫成 $B_z$，當場更正！）
3. **第三部曲（套用理想導體管壁邊界條件，淘汰增根得唯一之定解）** [▶ 18:02](https://youtu.be/MmRTtj6idDE?t=1082)：
   - **條件 3-1（電場切向分量在管壁為零）**：管壁為二維曲面，有兩個切向方向——
     - 縱向分量：**$\left.E_z\right|_{\text{管壁}} = 0$（TM 型主邊界條件！）**；
     - 橫截面切線分量（隱藏於 $\vec{E}_T$ 中，切勿遺漏！）：$\left.\vec{E}_{T,\parallel}\right|_{\text{管壁}} = \vec{0}$。
   - **條件 3-2（磁場法向分量在管壁為零）**：因 $B_z \equiv 0$，法向分量完全來自 $\vec{B}_T$ 之法向分量：$\left.B_{T,\perp}\right|_{\text{管壁}} = 0$。
     （【課堂討論】`30:28` 學生再度抓包板書將條件 3-2 誤寫成「平行」分量，講者立刻更正為「垂直」分量！）

---

## 3. TE 型（$E_z \equiv 0,\; B_z \neq 0$）標準求解三部曲與 $\frac{\partial}{\partial n}$ 記號

[▶ 25:17](https://youtu.be/MmRTtj6idDE?t=1517)

1. **第一部曲（求解縱向場 $B_z$）**：解單一純量二維亥姆霍茲方程（$E_z \equiv 0$ 平凡滿足）：
   $$\left(\nabla_T^2 + k_T^2\right)B_z\left(\vec{r}_T\right) = 0 \qquad \left(k_T^2 = k^2 - k_z^2 > 0\right)$$
2. **第二部曲（代入簡化式求橫向場）** [▶ 27:35](https://youtu.be/MmRTtj6idDE?t=1655)：
   $$\vec{B}_T = \frac{i k_z}{k_T^2}\nabla_T B_z, \qquad \vec{E}_T = -\frac{i\omega}{k_T^2}\left(\vec{e}_L\times\nabla_T B_z\right)$$
   完整場即 $\vec{E} = \vec{E}_T\,e^{i\left(k_z z - \omega t\right)}$、$\vec{B} = \left(\vec{B}_T + B_z\vec{e}_L\right)e^{i\left(k_z z - \omega t\right)}$。
3. **第三部曲（套用理想導體管壁邊界條件）** [▶ 33:01](https://youtu.be/MmRTtj6idDE?t=1981)：
   - **條件 3-1（電場切向為零）**：$\left.E_z\right|_{\text{管壁}} = 0$ 自動滿足（$0 \equiv 0$），真正非平凡的是橫向電場沿管壁切線的分量 $\left.\vec{E}_{T,\parallel}\right|_{\text{管壁}} = \vec{0}$；
   - **條件 3-2（磁場法向為零 $\implies$ TE 型主邊界條件！）** [▶ 35:06](https://youtu.be/MmRTtj6idDE?t=2106)：
     - 在橫截面邊界上取外法線單位向量 $\vec{n}$，以 $\vec{n}\cdot\vec{B}_T$ 挑出磁場垂直管壁的分量；
     - 代入 $\vec{B}_T = \frac{i k_z}{k_T^2}\nabla_T B_z$ 並消去非零常數 $\frac{i k_z}{k_T^2}$，得 **TE 型主邊界條件**（並介紹多數課本簡記的法向偏微符號 $\frac{\partial}{\partial n} \equiv \vec{n}\cdot\nabla_T$）：
       $$\left.\vec{n}\cdot\nabla_T B_z\right|_{\text{管壁}} = 0 \quad \Longleftrightarrow \quad \left.\frac{\partial B_z}{\partial n}\right|_{\text{管壁}} = 0$$
     - **跨集板書勘誤註（見[第 128 集](128-hollow-circular-waveguide.md) `00:00–02:03`）**：講者於本集 `35:50–36:10` 寫出 $\vec{B}_T$ 之大括號時誤多寫進縱向項 $B_z\vec{e}_z$，經學生下課發問後於第 128 集開場正式更正刪除（上式已為正確版）。

---

## 4. TM 與 TE 之統一表述與無源電磁對偶性

[▶ 42:29](https://youtu.be/MmRTtj6idDE?t=2549)–[▶ 55:08](https://youtu.be/MmRTtj6idDE?t=3308)

以統一純量場 $W\left(\vec{r}_T\right)$ 代表縱向場（TM 取 $W = E_z$，TE 取 $W = B_z$），並在第二部曲將 TM 之磁場改以 $\vec{H}_T = \frac{1}{\mu}\vec{B}_T$、將 TE 之電場改以 $\vec{D}_T = \varepsilon\vec{E}_T$ 書寫，兩者三部曲形成高度工整的對照：

| 步驟 | TM 型（$W = E_z,\; B_z = 0$） | TE 型（$W = B_z,\; E_z = 0$） |
|---|---|---|
| **第一部曲（二維亥姆霍茲）** | $\left(\nabla_T^2 + k_T^2\right)W = 0$ | $\left(\nabla_T^2 + k_T^2\right)W = 0$ |
| **第二部曲（橫向場表達式）** | $\vec{E}_T = \dfrac{i k_z}{k_T^2}\nabla_T W$<br>$\vec{H}_T = \dfrac{i\omega\varepsilon}{k_T^2}\left(\vec{e}_L\times\nabla_T W\right)$ | $\vec{B}_T = \dfrac{i k_z}{k_T^2}\nabla_T W$<br>$\vec{D}_T = -\dfrac{i\omega\varepsilon}{k_T^2}\left(\vec{e}_L\times\nabla_T W\right)$ |
| **第三部曲（主邊界條件）** | $\left.W\right|_{\text{管壁}} = 0$（Dirichlet 型，另含其餘條件） | $\left.\dfrac{\partial W}{\partial n}\right|_{\text{管壁}} = 0$（Neumann 型，另含其餘條件） |

- **TM–TE 對偶性與「邊界條件不對稱」的遺憾** [▶ 53:37](https://youtu.be/MmRTtj6idDE?t=3217)：
  - 由於波導管內部屬無源區（電荷與磁荷皆為零），無源麥克斯韋方程組本身具備電／磁對偶性，從而表現為 TM 與 TE 在第一、二部曲方程上的互換對稱（以下**不是逐字稿逐字唸出的板書內容**，是依上表推論的對偶互換關係：$\vec{E} \leftrightarrow \vec{B}$、$\vec{H} \leftrightarrow -\vec{D}$）；
  - 然而在第三部曲中，理想導體管壁邊界條件並不具備電／磁對偶性（TM 為場值為零、TE 為法向導數為零），因此實際套邊界條件求解時兩者仍須分別計算。

（下兩集第 126、127 集將把此三部曲具體應用於**長方形中空波導管**，依序求解 TM 型與 TE 型行波！）

---

## ⚠️ 待確認清單

（本集無待確認項。講者姓名見第 001 集。）

---

*筆記依據中興大學物理系「電磁學（三）」9-1 錄影逐字稿（whisper large-v3-turbo，55:43）與課本 Griffiths Introduction to Electrodynamics 4th Ed. §9.5.1 整理。*
